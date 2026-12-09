import copy, datetime, json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL / "scripts"))
from trademarkprep import cli, conflicts, docx, filing, interview, record, research, sources  # noqa: E402

EX = SKILL / "samples" / "larkspur"
NOW = datetime.date(2026, 12, 9)
CLI = str(SKILL / "scripts" / "trademark_prep.py")


class Tmp(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.t)

    def matter(self):
        shutil.copytree(EX, self.t / "m", ignore=shutil.ignore_patterns("drafts"))
        return self.t / "m"

    def load(self, name="matter.json"):
        return json.loads((EX / name).read_text())


class Sources(Tmp):
    def test_rejects_traversal_symlink_and_absolute_escape(self):
        m = self.t / "m"; m.mkdir()
        (self.t / "secret.txt").write_text("x")
        os.symlink(self.t / "secret.txt", m / "link.txt")
        for bad in ["../secret.txt", "link.txt", str(self.t / "secret.txt")]:
            with self.assertRaises(sources.Escape):
                sources.inventory(m, [bad])

    def test_hashes_reads_and_records_skips(self):
        m = self.t / "m"; m.mkdir()
        (m / "a.md").write_text("hello")
        (m / "scan.png").write_bytes(b"\x89PNG")
        docx.write(m / "b.docx", [("p", "from word")])
        rows = sources.inventory(m, ["a.md", "scan.png", "b.docx", "gone.md"])
        self.assertEqual([r["status"] for r in rows], ["read", "skipped", "read", "missing"])
        self.assertEqual(rows[0]["sha256"], "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824")
        self.assertIn("from word", sources.text(m / "b.docx"))


class Records(Tmp):
    def errs(self, r):
        return " | ".join(record.validate(r, EX, NOW))

    def test_sample_is_valid(self):
        self.assertEqual(record.validate(self.load(), EX, NOW), [])

    def test_fact_needs_source_and_locator(self):
        r = self.load(); r["evidence"][0]["locator"] = ""
        self.assertIn("E1: fact row needs a source and a locator", self.errs(r))

    def test_label_must_be_one_of_four(self):
        r = self.load(); r["evidence"][3]["label"] = "proven"
        self.assertIn("label must be fact, owner, ai-research or ai-draft", self.errs(r))

    def test_ai_research_needs_url_and_fetch_date(self):
        r = self.load(); r["evidence"][3].update(label="ai-research")
        self.assertIn("E4: AI research row needs an https URL", self.errs(r))
        r["evidence"][3].update(url="https://example.invalid/x", fetched="2026-12-01")
        self.assertNotIn("E4", self.errs(r))

    def test_dates_need_a_source_a_real_date_and_the_right_order(self):
        r = self.load(); r["evidence"][0].update(date="2027-01-01")
        self.assertIn("E1: date must be", self.errs(r))
        r = self.load(); r["evidence"][1]["date"] = "2025-01-01"
        self.assertIn("first use in commerce is dated before first use anywhere", self.errs(r))
        r = self.load(); r["evidence"][6].update(date="2025-04")
        self.assertIn("E7: a date needs a source", self.errs(r))

    def test_every_evidence_kind_needs_a_row_or_a_gap(self):
        r = self.load(); r["evidence"] = [e for e in r["evidence"] if e["kind"] != "domain"]
        r["questions"][0]["evidence"] = ["E1"]
        self.assertIn("no row for 'domain'", self.errs(r))

    def test_goods_need_classes_and_use_flag(self):
        r = self.load(); r["goods"][0]["classes"] = [46]; del r["goods"][1]["in_use"]
        e = self.errs(r)
        self.assertIn("G1: classes must be Nice class numbers 1 to 45", e)
        self.assertIn("G2: say whether", e)

    def test_changed_source_and_unknown_links_are_flagged(self):
        r = self.load(); r["sources"][1]["sha256"] = "0" * 64; r["questions"][0]["evidence"] = ["E99"]
        e = self.errs(r)
        self.assertIn("S2: source is missing or changed", e)
        self.assertIn("E99", e)

    def test_review_findings(self):
        r = self.load(); r["evidence"][1]["date"] = "2025-04"
        self.assertEqual(record.validate(r, EX, NOW), [])  # partial date, same month as first use anywhere
        r = self.load(); r["questions"][0]["decision"] = "The mark is likely to cause confusion with BRINDLE WICK."
        self.assertIn("ends with ?", self.errs(r))
        r["questions"][0]["decision"] = "Is it likely that counsel sees a likelihood of confusion?"
        self.assertIn("conclusion is not allowed", self.errs(r))
        r = self.load(); r["decision"] = "BRINDLEWICK is clear and safe to use."
        self.assertIn("ends with ?", self.errs(r))
        r = self.load(); r["evidence"][5].update(date="2019-01-01", url="http://x")
        self.assertIn("a gap row has no date", self.errs(r))

    def test_malformed_input_gives_errors_not_tracebacks(self):
        self.assertTrue(record.validate({"goods": [{"id": "G1"}], "evidence": 5, "sources": [{}]}, EX, NOW))
        self.assertTrue(record.validate({"sources": [{"id": "S1", "path": "../x", "status": "read"}]}, EX, NOW))


class Interview(unittest.TestCase):
    def test_asks_one_at_a_time_and_skips_answered(self):
        self.assertEqual(interview.next_question({})["key"], "mark")
        self.assertEqual(interview.next_question({"interview": {"mark": {"answer": "x"}}})["key"], "goods")

    def test_unsourced_answer_is_the_owners_word(self):
        a = {k: {"answer": "x"} for k in interview.KEYS}
        a["mark"].update(source="S1", locator="line 1")
        rows = {r["key"]: r["status"] for r in interview.summary({"interview": a})}
        self.assertEqual((rows["mark"], rows["goods"]), ("fact", "owner"))
        self.assertIsNone(interview.next_question({"interview": a}))


class Research(Tmp):
    def test_screen_blocks_files_paths_and_private_terms(self):
        for q in ["notes/mark.md", "see brief.docx", "/srv/x"]:
            with self.assertRaises(research.Denied):
                research.screen(q, [])
        with self.assertRaises(research.Denied):
            research.screen("AcmeSprout mugs", ["acmesprout"])
        research.screen("BRINDLEWICK mugs", ["AcmeSprout"])

    def test_approval_needs_a_person_typing_yes(self):
        for reply in ["", "y", "no"]:
            with self.assertRaises(research.Denied):
                research.confirm("uspto", "BRINDLEWICK", lambda prompt: reply)
        with self.assertRaises(research.Denied):
            research.confirm("elsewhere", "x", lambda prompt: "yes")
        research.confirm("uspto", "BRINDLEWICK", lambda prompt: "yes")
        a = self.t / "a.json"
        p = subprocess.run([sys.executable, CLI, "approve-query", str(a), "uspto", "BRINDLEWICK", "--operator", "x", "--private", "none"],
                           input="yes\n", capture_output=True, text=True, start_new_session=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("no terminal", p.stderr)
        self.assertFalse(a.exists())

    def test_is_approved_matches_the_exact_query_and_destination(self):
        a = self.t / "a.json"
        a.write_text(json.dumps([research.approval("uspto", "BRINDLEWICK", "op")]))
        run = lambda *x: subprocess.run([sys.executable, CLI, "is-approved", str(a), *x], capture_output=True, text=True).returncode
        self.assertEqual(run("uspto", "BRINDLEWICK"), 0)
        self.assertEqual(run("uspto", "BRINDLEWICKS"), 1)
        self.assertEqual(run("web", "BRINDLEWICK"), 1)

    def test_sample_runs_pass(self):
        self.assertEqual(research.check_runs(self.load("runs.json"), self.load("approvals.json"), NOW), [])

    def test_unapproved_run_is_flagged(self):
        runs = self.load("runs.json"); runs[0]["query"] = "OTHER"
        self.assertIn("not approved", " ".join(research.check_runs(runs, self.load("approvals.json"), NOW)))

    def test_fetched_hit_needs_url_and_date_and_memory_hit_has_neither(self):
        runs, ap = self.load("runs.json"), self.load("approvals.json")
        runs[0]["hits"][0]["url"] = ""
        runs[1]["hits"][0].update(url="https://example.invalid/x", fetched="2026-11-18")
        e = " ".join(research.check_runs(runs, ap, NOW))
        self.assertIn("H1: a fetched hit needs an https URL", e)
        self.assertIn("H3: a hit from memory has no URL", e)

    def test_future_fetch_date_origin_status_and_empty_result_are_flagged(self):
        runs, ap = self.load("runs.json"), self.load("approvals.json")
        runs[0]["hits"][0]["fetched"] = "2027-01-01"
        runs[0]["hits"][1].update(origin="guess", status="clear")
        del runs[2]["url"]
        e = " ".join(research.check_runs(runs, ap, NOW))
        for s in ["H1: a fetched hit", "H2: origin must be", "H2: status must be", "no-hits result needs"]:
            self.assertIn(s, e)

    def test_run_needs_hits_or_a_no_hits_result_and_operator_comes_from_the_approval(self):
        runs, ap = self.load("runs.json"), self.load("approvals.json")
        runs[1]["hits"] = []
        self.assertIn("record the hits, or set no_hits", " ".join(research.check_runs(runs, ap, NOW)))
        runs = self.load("runs.json"); runs[2]["hits"] = runs[0]["hits"][:1]
        self.assertIn("no_hits is set but hits are listed", " ".join(research.check_runs(runs, ap, NOW)))
        runs = self.load("runs.json"); runs[0]["operator"] = "forged"
        self.assertEqual(research.operator_for(runs[0], ap), "XX")

    def test_memory_hit_is_labelled_unverified(self):
        h = {"origin": "memory"}
        self.assertEqual(research.hit_label(h), "UNVERIFIED (from memory, not fetched)")
        self.assertIn("https://x", research.hit_label({"origin": "fetched", "url": "https://x", "fetched": "2026-01-01"}))


class Conflicts(Tmp):
    def test_sample_is_valid_and_ranked(self):
        items, runs = self.load("conflicts.json"), self.load("runs.json")
        self.assertEqual(conflicts.validate(items, runs), [])
        self.assertEqual([c["id"] for c in conflicts.ranked(items)], ["C1", "C2", "C3"])

    def test_conclusions_are_refused(self):
        runs = self.load("runs.json")
        for phrase in ["This is likely to cause confusion.", "Confusingly similar.", "No risk here?", "The mark is clear?", "Safe to use?", "This will infringe?"]:
            item = dict(self.load("conflicts.json")[0], question=phrase)
            self.assertTrue(any("conclusion" in e for e in conflicts.validate([item], runs)), phrase)

    def test_each_row_needs_a_question_a_hit_and_known_levels(self):
        runs = self.load("runs.json")
        bad = dict(self.load("conflicts.json")[0], question="Counsel should decide.", hit="H99", sound="strong", goods="same")
        e = " ".join(conflicts.validate([bad], runs))
        for s in ["ends with ?", "unknown hit H99", "sound must be", "goods must be"]:
            self.assertIn(s, e)

    def test_review_findings(self):
        runs = self.load("runs.json")
        for phrase in ["There is a likelihood of confusion here, agreed?", "Confusion is likely; should we rebrand?", "The mark is free to use, right?",
                       "The marks are confusingly-similar?", "No likelihood of confusion exists, correct?"]:
            self.assertTrue(conflicts.validate([dict(self.load("conflicts.json")[0], question=phrase)], runs), phrase)
        nested = dict(self.load("conflicts.json")[0], why={"sound": "likely to cause confusion"})
        self.assertTrue(conflicts.validate([nested], runs))
        fair = dict(self.load("conflicts.json")[0], question="Does counsel see an infringement risk from the older mark?")
        self.assertEqual(conflicts.validate([fair], runs), [])
        runs[0]["hits"][0].pop("id")
        self.assertIn("every hit needs an id", " ".join(research.check_runs(runs, self.load("approvals.json"), NOW)))
        self.assertTrue(conflicts.validate([], runs) is not None)

    def test_unknown_levels_do_not_lower_the_rank(self):
        low = dict(sound="low", look="low", meaning="low", goods="different")
        unk = dict(sound="unknown", look="unknown", meaning="unknown", goods="unknown")
        self.assertGreater(conflicts.score(unk), conflicts.score(low))


class Filing(Tmp):
    def go(self, f=None, rec=None):
        return filing.check(f or self.load("filing.json"), rec or self.load(), NOW)

    def test_sample_lists_its_open_items(self):
        e = " | ".join(self.go())
        for s in ["class 9: no goods or services are in use yet", "state registration", "watch service", "[VERIFY]"]:
            self.assertIn(s, e)
        self.assertEqual(filing.state(self.load("filing.json"), self.load(), NOW), "draft")

    def test_use_basis_needs_dated_commerce_use_and_a_specimen(self):
        f, r = self.load("filing.json"), self.load()
        r["evidence"][1] = {"id": "E2", "kind": "first-use-commerce", "gap": True}
        r["questions"][0]["evidence"] = ["E3"]
        f["specimen"] = "E1"
        e = " | ".join(self.go(f, r))
        self.assertIn("no dated first use in commerce", e)
        self.assertIn("name the evidence row that is the specimen", e)

    def test_intent_basis_needs_the_owners_plan(self):
        f = dict(self.load("filing.json"), basis="intent-to-use")
        self.assertIn("record, in the owner's words", " | ".join(self.go(f)))
        self.assertNotIn("record, in the owner's words", " | ".join(self.go(dict(f, intent_note="We plan an app."))))

    def test_undecided_basis_is_a_question_for_counsel(self):
        f = dict(self.load("filing.json"), basis="unknown")
        self.assertIn("Ask counsel", " | ".join(self.go(f)))

    def test_classes_and_identification_must_match_the_goods(self):
        f = dict(self.load("filing.json"), classes=[21, 25], identification=[])
        e = " | ".join(self.go(f))
        for s in ["class 9: in the goods but not", "class 25: in the filing classes but no goods", "class 21: no identification wording"]:
            self.assertIn(s, e)

    def test_owner_must_match_and_be_complete(self):
        f = self.load("filing.json"); f["owner"] = {"name": "Other LLC"}
        e = " | ".join(self.go(f))
        self.assertIn("owner: entity_type is missing", e)
        self.assertIn("name differs", e)

    def test_fee_and_date_are_verify_unless_fetched_from_an_official_page(self):
        self.assertEqual(filing.money({"item": "x", "amount": "$1"}, NOW), "[VERIFY]")
        self.assertEqual(filing.money({"amount": "$1", "source_url": "http://x", "fetched": "2026-12-01"}, NOW), "[VERIFY]")
        self.assertEqual(filing.money({"amount": "$1", "source_url": "https://www.uspto.gov/fees", "fetched": "2026-12-01"}, NOW),
                         "$1 (fetched 2026-12-01: https://www.uspto.gov/fees)")
        self.assertEqual(filing.money({"amount": "$1", "source_url": "https://random-blog.example.com/", "fetched": "2026-12-01"}, NOW), "[VERIFY]")
        self.assertEqual(filing.money({"amount": "$1", "source_url": "https://www.uspto.gov/fees", "fetched": "2015-01-01"}, NOW), "[VERIFY]")
        self.assertEqual(filing.when({"date": "2027-01-01", "source_url": "https://x", "fetched": "2027-01-01"}, NOW), "[VERIFY]")

    def test_complete_record_is_ready_for_counsel_review_not_filed(self):
        f, r = self.load("filing.json"), self.load()
        r["goods"][1]["in_use"] = True
        f.update(state_registration="no", watch_service="yes",
                 fees=[{"item": "Application", "amount": "$1", "source_url": "https://www.uspto.gov/fees", "fetched": "2026-12-01"}])
        self.assertEqual(self.go(f, r), [])
        self.assertEqual(filing.state(f, r, NOW), "ready for counsel review")
        text = " ".join(str(v) for k, v in filing.blocks(f, r, NOW))
        self.assertNotIn("filed with", text)
        self.assertIn("Nobody has filed anything", text)

    def test_malformed_filing_is_a_finding(self):
        self.assertIn("malformed", " ".join(filing.check({"classes": 5, "owner": 3}, self.load(), NOW)))


class Output(Tmp):
    def test_renders_numbered_drafts_without_overwriting(self):
        m = self.matter(); out = self.t / "out"
        first = cli.render(m, out)
        self.assertEqual([p.name for p in first], ["01 Counsel Update.docx", "02 Evidence Table.docx", "03 Conflict Table.docx"])
        self.assertEqual([p.name for p in cli.render(m, out)][0], "04 Counsel Update.docx")
        self.assertIn("BRINDLEWICK", sources.text(first[0]))

    def test_invalid_record_writes_nothing(self):
        m = self.matter(); r = json.loads((m / "matter.json").read_text()); r["evidence"][0]["label"] = "proven"
        (m / "matter.json").write_text(json.dumps(r))
        with self.assertRaises(SystemExit):
            cli.render(m, self.t / "out")
        self.assertFalse((self.t / "out").exists())

    def test_unapproved_search_or_conclusion_blocks_the_whole_render(self):
        m = self.matter()
        (m / "approvals.json").write_text("[]")
        with self.assertRaises(SystemExit):
            cli.render(m, self.t / "out")
        self.assertFalse((self.t / "out").exists())

    def test_no_output_states_a_conclusion_about_confusion(self):
        m = self.matter(); out = self.t / "out"
        paths = cli.render(m, out) + [cli._emit(out, "Search Report", cli.report(self.load("runs.json"), self.load("approvals.json"))),
                                      cli._emit(out, "Filing Checklist", filing.blocks(self.load("filing.json"), self.load(), NOW))]
        for p in paths:
            self.assertNotRegex(sources.text(p), r"(?i)likely to (cause )?confus|confusingly similar|will (be )?confus")
        self.assertIn("cannot show that", sources.text(paths[-2]))

    def test_counsel_update_is_one_page(self):
        paths = cli.render(self.matter(), self.t / "out")
        fits = cli.one_page(paths[0])
        if fits is None:
            self.skipTest("LibreOffice or pdfinfo not installed")
        self.assertTrue(fits)

    def test_odd_characters_still_make_a_readable_draft(self):
        docx.write(self.t / "x.docx", [("p", "café \x00 \x0b mark"), ("table", [["a"], ["<&>"]])])
        self.assertIn("caf", sources.text(self.t / "x.docx"))

    def test_cli_commands_run_offline_on_the_sample(self):
        m = self.matter()
        env = dict(os.environ, HTTP_PROXY="http://127.0.0.1:9", HTTPS_PROXY="http://127.0.0.1:9")
        for args in (["validate", str(m)], ["next-question", str(m)], ["hits", str(m), str(self.t / "o")],
                     ["filing", str(m), "--out", str(self.t / "o")], ["render", str(m), str(self.t / "o")]):
            p = subprocess.run([sys.executable, CLI, *args], capture_output=True, text=True, env=env)
            self.assertEqual(p.returncode, 0, p.stderr + p.stdout)

    def test_samples_include_word_drafts(self):
        names = {p.name for p in (EX / "drafts").glob("*.docx")}
        self.assertEqual(names, {"01 Counsel Update.docx", "02 Evidence Table.docx", "03 Conflict Table.docx",
                                 "04 Search Report.docx", "05 Filing Checklist.docx"})


if __name__ == "__main__":
    unittest.main()
