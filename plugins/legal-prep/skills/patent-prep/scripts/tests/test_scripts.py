import json, os, shutil, socket, subprocess, sys, tempfile, unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL / "scripts"))
from patentprep import cli, docx, filing, interview, record, research, sources  # noqa: E402

EX = SKILL / "samples"


class Tmp(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.t)

    def matter(self, name="greenhouse"):
        shutil.copytree(EX / name, self.t / name)
        return self.t / name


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
        self.assertTrue(rows[1]["reason"])
        self.assertIn("from word", sources.text(m / "b.docx"))


class Records(Tmp):
    def load(self, name="greenhouse"):
        return json.loads((EX / name / "matter.json").read_text())

    def test_both_fixtures_are_valid_and_use_different_terms(self):
        for n in ["greenhouse", "bakery-oven"]:
            self.assertEqual(record.validate(self.load(n), EX / n), [], n)

    def test_documented_row_needs_source_and_locator(self):
        r = self.load(); r["evidence"][0]["locator"] = ""
        self.assertTrue(any("locator" in e for e in record.validate(r, EX / "greenhouse")))

    def test_unknown_status_source_event_and_link_are_flagged(self):
        r = self.load()
        r["evidence"][0]["status"] = "proven"
        r["evidence"][1]["source"] = "S99"
        r["exposure"][0]["event"] = "launched"
        r["questions"][0]["evidence"] = ["E99"]
        errs = " ".join(record.validate(r, EX / "greenhouse"))
        for s in ["proven", "S99", "launched", "E99"]:
            self.assertIn(s, errs)

    def test_conflict_needs_both_sides(self):
        r = self.load()
        c = next(e for e in r["evidence"] if e["status"] == "conflicting")
        c["conflicts_with"] = []
        self.assertTrue(any("both sides" in e for e in record.validate(r, EX / "greenhouse")))

    def test_question_without_evidence_or_gap_is_flagged(self):
        r = self.load(); r["questions"][0]["evidence"] = []; r["questions"][0]["missing"] = ""
        self.assertTrue(record.validate(r, EX / "greenhouse"))

    def test_six_seeded_discrepancies_are_present_in_fixture(self):
        key = json.loads((EX / "greenhouse" / "key.json").read_text())
        ids = {e["id"] for e in self.load()["evidence"]}
        self.assertEqual(len(key["discrepancies"]), 6)
        self.assertTrue(all(d["evidence"] in ids for d in key["discrepancies"]))


class Interview(unittest.TestCase):
    def test_skips_source_backed_and_asks_one_at_a_time(self):
        q = interview.next_question({"interview": {"baseline": {"answer": "x", "source": "S1"}}})
        self.assertEqual(q["key"], "difference")

    def test_unsupported_answer_is_reported(self):
        a = {k: {"answer": "x"} for k in interview.KEYS}
        a["effect"].update(source="S1", locator="item 1")
        rows = interview.summary({"interview": a})
        self.assertEqual({r["key"]: r["status"] for r in rows}["difference"], "reported")
        self.assertEqual({r["key"]: r["status"] for r in rows}["effect"], "documented")
        self.assertIsNone(interview.next_question({"interview": a}))


class Research(unittest.TestCase):
    def go(self, appr, dest="espacenet", query="soil moisture valve control", private=()):
        sent = []
        research.run(dest, query, appr, private, opener=sent.append)
        return sent

    def test_sends_exactly_the_approved_query_and_destination(self):
        a = [research.approval("espacenet", "soil moisture valve control", "op")]
        sent = self.go(a)
        self.assertEqual(sent, ["https://worldwide.espacenet.com/patent/search?q=soil%20moisture%20valve%20control"])

    def test_denied_altered_and_private_requests_send_nothing(self):
        a = [research.approval("espacenet", "soil moisture valve control", "op")]
        cases = [([], {}), (a, {"query": "soil moisture valve controls"}), (a, {"dest": "patentscope"})]
        for q in ["AcmeSprout valve", "notes/design.md valve", "/srv/x/file valve", "see design.docx"]:
            cases.append(([research.approval("espacenet", q, "op")], {"query": q, "private": ["acmesprout"]}))
        for appr, kw in cases:
            sent = []
            with self.assertRaises(research.Denied):
                research.run(kw.get("dest", "espacenet"), kw.get("query", "soil moisture valve control"),
                             appr, kw.get("private", ()), opener=sent.append)
            self.assertEqual(sent, [])

    def test_zero_results_leaves_novelty_unresolved(self):
        self.assertIn("unresolved", research.conclusion({"leads": []}))
        self.assertIn("unresolved", research.conclusion({"leads": [{"verified": True}]}))


class Filing(Tmp):
    def setUp(self):
        super().setUp()
        self.m = self.matter()
        self.f = json.loads((self.m / "filing.json").read_text())
        filing.approve(self.f, self.m)

    def check(self):
        return " ".join(filing.check(self.f, self.m))

    def test_clean_package_has_no_findings(self):
        self.assertEqual(filing.check(self.f, self.m), [])
        self.assertEqual(filing.state(self.f, self.m), "ready for filer review")

    def test_missing_changed_figure_title_inventor(self):
        (self.m / self.f["files"][0]["path"]).unlink()
        docx.write(self.m / self.f["files"][0]["path"], [("p", "Zoned irrigation controller FIG. 1 and FIG. 3")])
        self.f["files"][1]["title"] = "Other"
        self.f["files"][1]["inventors"] = ["B"]
        out = self.check()
        for s in ["changed since approval", "FIG. 3", "title", "inventor"]:
            self.assertIn(s, out)
        self.assertEqual(filing.state(self.f, self.m), "draft")
        (self.m / self.f["files"][1]["path"]).unlink()
        self.assertIn("missing", self.check())

    def test_coverage_gap_flagged(self):
        self.f["coverage"][0]["figure"] = ""
        self.assertIn("coverage", self.check())

    def test_payment_only_or_wrong_matter_stays_pending(self):
        self.f["submitted"] = {"payment": "PAY-1"}
        self.assertEqual(filing.state(self.f, self.m), "receipt pending")
        self.f["submitted"] = {"receipt": {"matter_id": "OTHER", "application_number": "1", "filing_date": "2027-01-02", "source": "r.pdf"}}
        self.assertEqual(filing.state(self.f, self.m), "receipt pending")
        self.assertIsNone(filing.follow_on(self.f, self.m))

    def test_verified_receipt_keeps_date_verbatim_and_flags_missing_attachment(self):
        (self.m / "receipt.pdf").write_text("r")
        self.f["submitted"] = {"acknowledged": [m["path"] for m in self.f["manifest"]],
                               "receipt": {"matter_id": self.f["matter_id"], "application_number": "63/000,000",
                                           "filing_date": "Jan 02, 2027", "source": "receipt.pdf"}}
        self.assertEqual(filing.state(self.f, self.m), "filed with verified evidence")
        n = filing.follow_on(self.f, self.m)
        self.assertEqual(n["filing_date"], "Jan 02, 2027")
        self.assertEqual(n["deadline_confirmed_by_counsel"], "Not found")


class Output(Tmp):
    def test_writes_numbered_drafts_without_overwriting_and_offline(self):
        m = self.matter(); out = self.t / "out"
        real = socket.socket
        socket.socket = lambda *a, **k: self.fail("network used")
        try:
            first = cli.render(m, out)
            before = first[0].read_bytes()
            second = cli.render(m, out)
        finally:
            socket.socket = real
        self.assertEqual([p.name for p in first], ["01 Counsel Update.docx", "02 Evidence Table.docx"])
        self.assertEqual([p.name for p in second], ["03 Counsel Update.docx", "04 Evidence Table.docx"])
        self.assertEqual(first[0].read_bytes(), before)
        note, table = sources.text(first[0]), sources.text(first[1])
        for q in json.loads((m / "matter.json").read_text())["questions"]:
            for e in q["evidence"]:
                self.assertIn(e, note); self.assertIn(e, table)

    def test_invalid_record_writes_nothing(self):
        m = self.matter(); r = json.loads((m / "matter.json").read_text())
        r["evidence"][0]["locator"] = ""; (m / "matter.json").write_text(json.dumps(r))
        with self.assertRaises(SystemExit):
            cli.render(m, self.t / "out")
        self.assertFalse((self.t / "out").exists() and list((self.t / "out").iterdir()))

    @unittest.skipUnless(shutil.which("soffice") and shutil.which("pdfinfo"), "needs soffice")
    def test_counsel_update_is_one_page(self):
        for name in ["greenhouse", "bakery-oven"]:
            note = cli.render(self.matter(name), self.t / ("o" + name))[0]
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(note.parent), str(note)], check=True, capture_output=True)
            info = subprocess.run(["pdfinfo", str(note.with_suffix(".pdf"))], capture_output=True, text=True).stdout
            self.assertRegex(info, r"Pages:\s+1\b")


class ReviewFixes(Tmp):
    def rec(self, m):
        return json.loads((m / "matter.json").read_text())

    def filed(self):
        m = self.matter()
        f = json.loads((m / "filing.json").read_text())
        filing.approve(f, m)
        (m / "receipt.txt").write_text("receipt")
        f["submitted"] = {"receipt": {"matter_id": "FX-001", "application_number": "63/1",
                                      "filing_date": "2027-01-02", "source": "receipt.txt"},
                          "acknowledged": [x["path"] for x in f["manifest"]]}
        return m, f

    def test_filed_needs_real_evidence(self):
        m, f = self.filed()
        self.assertEqual(filing.state(f, m), "filed with verified evidence")
        for change in [{"source": "nothing.pdf"}, {"filing_date": "not a date"}, {"matter_id": "FX-999"}]:
            m2, f2 = m, json.loads(json.dumps(f))
            f2["submitted"]["receipt"].update(change)
            self.assertEqual(filing.state(f2, m2), "receipt pending", change)
        both = json.loads(json.dumps(f)); both["matter_id"] = "FX-999"; both["submitted"]["receipt"]["matter_id"] = "FX-999"
        none = json.loads(json.dumps(f)); del none["matter_id"], none["submitted"]["receipt"]["matter_id"]
        empty = dict(f, files=[], manifest=[])
        short = json.loads(json.dumps(f)); short["submitted"]["acknowledged"] = []
        for bad in (both, none, empty, short):
            self.assertEqual(filing.state(bad, m), "receipt pending")
            self.assertIsNone(filing.follow_on(bad, m))

    def test_counsel_confirmation_can_replace_receipt(self):
        m, f = self.filed()
        f["submitted"] = {"counsel_confirmation": f["submitted"]["receipt"]}
        self.assertEqual(filing.state(f, m), "filed with verified evidence")

    def test_not_ready_for_duplicate_role_bad_figure_missing_fields_format_pages(self):
        m = self.matter()
        base = json.loads((m / "filing.json").read_text())
        (m / "x.txt").write_text("FIG. 1")

        def findings(change):
            f = json.loads(json.dumps(base)); change(f); filing.approve(f, m)
            self.assertEqual(filing.state(f, m), "draft")
            return " ".join(filing.check(f, m))

        self.assertIn("two roles", findings(lambda f: f["files"][1].update(path=f["files"][0]["path"])))
        self.assertIn("FIG. 9", findings(lambda f: f["coverage"][0].update(figure="FIG. 9")))
        self.assertIn("title", findings(lambda f: f["files"][0].pop("title")))
        self.assertIn("inventor", findings(lambda f: f["files"][0].pop("inventors")))
        self.assertIn("title", findings(lambda f: (f.update(title="Other"), f["files"][0].update(title="Other"))))
        self.assertIn("PDF or DOCX", findings(lambda f: f["files"][1].update(path="x.txt")))
        self.assertIn("pages", findings(lambda f: f["files"][0].update(pages=7)))

    def test_screen_blocks_files_and_non_latin_private_terms(self):
        for q in ["design.markdown", "notes.odt", "Inventions.xlsx", "spec.rtf", "Specification.pages", "engineering.md"]:
            with self.assertRaises(research.Denied, msg=q):
                research.screen(q, [])
        with self.assertRaises(research.Denied):
            research.screen("水やり valve", ["水やり"])
        research.screen("soil moisture 2.5 litre valve", ["AcmeSprout"])

    def test_approval_needs_a_person_typing_yes(self):
        for reply in ["", "y", "no"]:
            with self.assertRaises(research.Denied):
                research.confirm("espacenet", "valve", lambda prompt: reply)
        research.confirm("espacenet", "valve", lambda prompt: "yes")
        a = self.t / "a.json"
        p = subprocess.run([sys.executable, str(SKILL / "scripts" / "patent_prep.py"), "approve-query", str(a),
                            "espacenet", "valve", "--operator", "x", "--private", "none"],
                           input="yes\n", capture_output=True, text=True, start_new_session=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertFalse(a.exists())

    def test_search_records_run_and_leads_rejects_unapproved(self):
        a, runs = self.t / "a.json", self.t / "runs.json"
        a.write_text(json.dumps([research.approval("espacenet", "valve", "op")]))
        research.record_run(runs, "espacenet", "valve", json.loads(a.read_text()))
        row = json.loads(runs.read_text())[0]
        self.assertEqual((row["operator"], row["status"]), ("op", "opened"))
        self.assertIn("coverage", row)
        runs.write_text(json.dumps([dict(row, query="other")]))
        with self.assertRaises(SystemExit):
            cli.main(["leads", str(runs), str(a), str(self.t / "out")])

    def test_documented_needs_read_source_and_interview_is_checked(self):
        m = self.matter("bakery-oven")
        for status in ["skipped", "missing"]:
            r = self.rec(m); r["sources"][1]["status"] = status
            self.assertTrue(record.validate(r, m), status)
        for answer in [{"answer": "a", "source": "S99", "locator": "x"}, {"answer": "a", "source": "S1"}]:
            r = self.rec(m); r["interview"] = {"baseline": answer}
            self.assertTrue(record.validate(r, m), answer)

    def test_contribution_rows_say_what_they_are_evidence_of(self):
        m = self.matter(); r = self.rec(m)
        r["contributions"] = [{"id": "C1", "status": "reported", "element": "median", "human": "x"}]
        self.assertIn("conception", " ".join(record.validate(r, m)))

    def test_malformed_input_gives_errors_not_tracebacks(self):
        m = self.matter()
        for change in [lambda r: r["evidence"][0].pop("id"), lambda r: r["sources"][0].pop("id"),
                       lambda r: r["sources"][0].update(path="../x"), lambda r: r.update(evidence="yes")]:
            r = self.rec(m); change(r)
            self.assertTrue(record.validate(r, m))
        f = json.loads((m / "filing.json").read_text()); f["submitted"] = "yes"
        self.assertTrue(filing.check(f, m))
        self.assertEqual(filing.state(f, m), "receipt pending")

    def test_odd_characters_still_make_a_readable_draft(self):
        p = self.t / "x.docx"
        docx.write(p, [("p", "a￾\ud800b")])
        self.assertEqual(sources.text(p), "ab")

    def test_record_symlink_out_of_matter_is_refused(self):
        m = self.matter()
        shutil.move(m / "matter.json", self.t / "outside.json")
        os.symlink(self.t / "outside.json", m / "matter.json")
        with self.assertRaises(sources.Escape):
            cli.render(m, self.t / "out")

    def test_filing_runs_offline_and_unreadable_source_is_a_gap(self):
        m = self.matter()
        real = socket.socket
        socket.socket = lambda *a, **k: self.fail("network used")
        try:
            cli.main(["filing", str(m), "--out", str(self.t / "out")])
        finally:
            socket.socket = real
        statuses = {s["path"]: s["status"] for s in self.rec(m)["sources"]}
        self.assertEqual(statuses["whiteboard.png"], "skipped")
        self.assertEqual(statuses["interview-transcript.txt"], "missing")

    def test_samples_include_leads_and_word_drafts(self):
        for name in ["runs.json", "approvals.json", "drafts/01 Counsel Update.docx", "drafts/02 Evidence Table.docx"]:
            self.assertTrue((EX / "greenhouse" / name).is_file(), name)

class SecondReview(Tmp):
    def test_search_asks_a_person_even_with_an_approvals_file(self):
        a, runs = self.t / "a.json", self.t / "runs.json"
        a.write_text(json.dumps([research.approval("espacenet", "valve", "op")]))
        p = subprocess.run([sys.executable, str(SKILL / "scripts" / "patent_prep.py"), "search", str(a), "espacenet", "valve",
                            "--private", "none", "--runs", str(runs)], input="yes\n", capture_output=True, text=True,
                           start_new_session=True, env=dict(os.environ, BROWSER="true"))
        self.assertIn("no terminal", p.stderr)
        self.assertFalse(runs.exists())

    def test_filed_needs_acknowledgement_and_a_real_receipt(self):
        m = self.matter()
        f = json.loads((m / "filing.json").read_text())
        filing.approve(f, m)
        (m / "receipt.txt").write_text("r")
        r = {"matter_id": "FX-001", "application_number": "63/1", "filing_date": "Jan 02, 2027", "source": "receipt.txt"}
        names = [x["path"] for x in f["manifest"]]
        state = lambda sub: filing.state(dict(f, submitted=sub), m)
        self.assertEqual(state({"receipt": r, "acknowledged": names}), "filed with verified evidence")
        self.assertEqual(state({"receipt": r}), "receipt pending")
        for change in [{"source": "disclosure.md"}, {"source": "drawings.docx"}, {"filing_date": "2027"}]:
            self.assertEqual(state({"receipt": dict(r, **change), "acknowledged": names}), "receipt pending", change)
            self.assertEqual(state({"counsel_confirmation": dict(r, **change)}), "receipt pending", change)

    def test_screen_allows_technical_words(self):
        for q in ["PDF rendering engine", "SQL query planner", "JSON schema validation", "doc retrieval ranking", "TS packet", "e.g. valve"]:
            research.screen(q, [])

    def test_figure_without_number_is_flagged(self):
        m = self.matter()
        f = json.loads((m / "filing.json").read_text())
        f["coverage"][0]["figure"] = "the second figure"
        filing.approve(f, m)
        self.assertIn("FIG.", " ".join(filing.check(f, m)))

    def test_bad_run_record_and_escaping_file_do_not_traceback(self):
        a, runs = self.t / "a.json", self.t / "runs.json"
        a.write_text(json.dumps([research.approval("espacenet", "valve", "op")]))
        runs.write_text(json.dumps([{"destination": "espacenet", "query": "valve"}]))
        cli.main(["leads", str(runs), str(a), str(self.t / "out")])
        m = self.matter()
        f = json.loads((m / "filing.json").read_text())
        f["files"][0]["path"] = "../x.docx"
        (m / "filing.json").write_text(json.dumps(f))
        with self.assertRaises(SystemExit):
            cli.main(["approve-files", str(m)])


if __name__ == "__main__":
    unittest.main()
