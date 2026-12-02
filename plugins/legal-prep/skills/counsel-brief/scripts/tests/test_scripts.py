import json
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import carry_check
import build_docs
import coverage_check
import privacy_scan
import reading_log
import run_state
import scan_pack
import thin_chunks
import score_run
import tracker_evidence


class TrackerEvidence(unittest.TestCase):
    def test_collects_refs_and_ignores_non_refs(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("See #12 and #340. Color &#39; and url/#5 are not items. #12 again.")
            self.assertEqual(list(tracker_evidence.collect_refs([d])), [12, 340])

    def test_closed_with_nothing_is_no_fix_evidence(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": []}), "NO FIX EVIDENCE")

    def test_closed_by_a_change_is_evidence_even_with_no_comment(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": [{}]}), "closed by a linked change")

    def test_not_planned_and_open(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "stateReason": "NOT_PLANNED"}), "closed, not planned")
        self.assertEqual(tracker_evidence.classify({"state": "OPEN"}), "open")


class ReadingLog(unittest.TestCase):
    def test_every_character_lands_in_exactly_one_chunk(self):
        text = "".join("paragraph %d %s\n\n" % (i, "x" * 300) for i in range(400))
        spans = list(reading_log.chunks(text, 24000))
        self.assertEqual(spans[0][0], 0)
        self.assertEqual(spans[-1][1], len(text))
        for (a, b), (c, d) in zip(spans, spans[1:]):
            self.assertEqual(b, c)
        self.assertTrue(all(e - s <= 24000 for s, e in spans))

    def test_one_very_long_line_is_still_split(self):
        text = "word " * 20000
        self.assertGreater(len(list(reading_log.chunks(text, 24000))), 3)

    def test_writes_log_with_a_row_per_chunk(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "doc.md"
            src.write_text("line of text here\n" * 4000)
            out = Path(d) / "out"
            reading_log.main([str(src), "--out", str(out), "--chars", "24000"])
            log = (out / "reading-log.md").read_text()
            self.assertIn(log.count("doc.chunk"), (3, 4))


class Commits(unittest.TestCase):
    def test_closed_item_named_by_a_commit_is_not_no_fix_evidence(self):
        item = {"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": [], "commits": 2}
        self.assertEqual(tracker_evidence.classify(item), "closed, named by a commit")

    def test_closed_item_with_nothing_is_still_flagged(self):
        item = {"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": [], "commits": 0}
        self.assertEqual(tracker_evidence.classify(item), "NO FIX EVIDENCE")

    def test_commit_refs_counts_only_exact_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            for cmd in (["init", "-q"], ["config", "user.email", "t@example.com"], ["config", "user.name", "t"]):
                subprocess.run(["git", "-C", d] + cmd, check=True)
            for msg in ("fix: closes #12", "fix: closes #123"):
                subprocess.run(["git", "-C", d, "commit", "-q", "--allow-empty", "-m", msg], check=True)
            self.assertEqual(tracker_evidence.commit_refs(d, 12), 1)
            self.assertEqual(tracker_evidence.commit_refs(d, 123), 1)


class SameNames(unittest.TestCase):
    def test_two_files_with_one_name_keep_separate_chunks(self):
        with tempfile.TemporaryDirectory() as d:
            for sub in ("a", "b"):
                (Path(d) / sub).mkdir()
                (Path(d) / sub / "README.md").write_text(sub * 100)
            out = Path(d) / "out"
            reading_log.main([d, "--out", str(out)])
            self.assertEqual(len(list(out.glob("*.chunk*.txt"))), 2)


class Digest(unittest.TestCase):
    def test_digest_keeps_author_and_date_of_each_comment(self):
        text = tracker_evidence.digest_text({"number": 9, "title": "T", "state": "CLOSED", "closedAt": "2026-01-02T00:00:00Z", "body": "B",
                                             "comments": [{"author": {"login": "owner"}, "createdAt": "2026-01-01T10:00:00Z", "body": "Decision: X"}]})
        self.assertIn("#9 T [CLOSED] closed 2026-01-02", text)
        self.assertIn("comment by owner on 2026-01-01T10:00", text)
        self.assertIn("Decision: X", text)


class ScoreRun(unittest.TestCase):
    KEY = [{"id": "a", "label": "Signup moved", "all": ["signup", "Dec 31"], "partial": ["signup"]},
           {"id": "b", "label": "Fix evidence", "all": ["#77", "linked change"], "never": ["no fix evidence"]}]

    def test_hit_needs_all_patterns_in_one_paragraph(self):
        paras = score_run.paragraphs("Signup is closed.\n\nSomething on Dec 31.")
        self.assertEqual(score_run.judge(self.KEY[0], paras)[0], "partial")
        paras = score_run.paragraphs("Signup moved to Dec 31.")
        self.assertEqual(score_run.judge(self.KEY[0], paras)[0], "hit")

    def test_never_pattern_voids_a_hit(self):
        paras = score_run.paragraphs("#77 has a linked change but no fix evidence.")
        self.assertEqual(score_run.judge(self.KEY[1], paras)[0], "miss")

    def test_exit_code_reflects_full_score(self):
        with tempfile.TemporaryDirectory() as d:
            k, r = Path(d) / "k.json", Path(d) / "r.md"
            k.write_text(json.dumps(self.KEY))
            r.write_text("Signup moved to Dec 31.\n\n#77 closed by a linked change.")
            self.assertEqual(score_run.main([str(k), str(r)]), 0)
            r.write_text("nothing")
            self.assertEqual(score_run.main([str(k), str(r)]), 1)


if __name__ == "__main__":
    unittest.main()


class PrivacyScan(unittest.TestCase):
    def test_finds_each_kind_and_masks_the_value(self):
        text = "Write jo@example.com or call 512-555-0147.\nVisit 4127 Maple Hollow Lane today.\nkey sk_live_abcdefghij12345"
        kinds = {k for _, k, _ in privacy_scan.scan_text(text)}
        self.assertEqual(kinds, {"email", "phone", "street address", "payment key"})
        self.assertTrue(all("jo@example.com" != s for _, _, s in privacy_scan.scan_text(text)))

    def test_allow_list_skips_a_public_address(self):
        self.assertEqual(privacy_scan.scan_text("Mail support@example.com", allow=["support@example.com"]), [])

    def test_clean_text_has_no_hits(self):
        self.assertEqual(privacy_scan.scan_text("Issue #12 is open. Terms version 2.1."), [])


class RunState(unittest.TestCase):
    def test_report_lists_only_checks_that_ran_as_ran(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "mark", "fix-confirmer", "ran", "--tokens", "100000"])
            text = run_state.report(run_state.load(d))
            self.assertIn("Checks that ran:** fix-confirmer", text)
            self.assertIn("cold-review: Nobody but the writer", text)
            self.assertNotIn("fix-confirmer: Done items", text)

    def test_offer_puts_recommended_first_and_drops_finished_checks(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "mark", "cold-review", "ran"])
            names = [n for n, _, _, _ in run_state.offered(run_state.load(d))]
            self.assertEqual(names[0], "fix-confirmer")
            self.assertNotIn("cold-review", names)

    def test_gate_blocks_until_the_owner_answers_a_needed_check(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "need", "fix-confirmer", "--why", "12 done items have no code check"])
            self.assertEqual(run_state.main([d, "gate"]), 1)
            run_state.main([d, "mark", "fix-confirmer", "skipped"])
            self.assertEqual(run_state.main([d, "gate"]), 0)
            self.assertIn("RECOMMENDED BY THE LEGAL ASSISTANT (12 done items", run_state.report(run_state.load(d)))

    def test_needed_checks_come_first_in_the_offer(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "need", "general-counsel", "--why", "owner asked for a ranking"])
            self.assertEqual(run_state.offered(run_state.load(d))[0][0], "general-counsel")

    def test_stale_notices_a_changed_input(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "facts.md"
            f.write_text("one")
            run_state.main([d, "mark", "fix-confirmer", "ran", "--files", str(f)])
            self.assertEqual(run_state.stale(run_state.load(d)), [])
            f.write_text("two")
            self.assertEqual(len(run_state.stale(run_state.load(d))), 1)



class StatusMismatch(unittest.TestCase):
    def test_finds_the_status_a_document_states(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("Issue #11433 OPEN. See #12 (closed in March). Item #7 is done. #9 stays")
            got = tracker_evidence.stated_statuses([d])
            self.assertEqual(got[11433], [("a.md", "OPEN")])
            self.assertEqual(got[12], [("a.md", "CLOSED")])
            self.assertEqual(got[7], [("a.md", "CLOSED")])
            self.assertNotIn(9, got)

    def test_finds_a_status_in_a_table_row(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "s.md").write_text("| #11430 | fix(legal): server only | OPEN | 2026-11-27 |")
            self.assertEqual(tracker_evidence.stated_statuses([d])[11430], [("s.md", "OPEN")])


class LevelTotal(unittest.TestCase):
    def test_total_sets_and_tokens_adds(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "level", "middle", "--tokens", "100"])
            run_state.main([d, "level", "middle", "--tokens", "50"])
            self.assertEqual(run_state.load(d)["tokens"], 150)
            run_state.main([d, "level", "middle", "--total", "70"])
            self.assertEqual(run_state.load(d)["tokens"], 70)


class PullRequestLabel(unittest.TestCase):
    def test_a_closed_pull_request_is_not_an_item_with_no_fix(self):
        item = {"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": [], "is_pr": True}
        self.assertEqual(tracker_evidence.classify(item), "closed pull request (is the change)")
        item.pop("is_pr")
        self.assertEqual(tracker_evidence.classify(item), "NO FIX EVIDENCE")


class RelatedWords(unittest.TestCase):
    def test_years_come_first_and_generic_words_are_skipped(self):
        titles = ["fix(legal): the 2014 table has no source", "fix(legal): calculator budget", "feat: calculator export notice", "fix: legal pages"]
        words = tracker_evidence.title_words(titles, 5)
        self.assertEqual(words[0], "2014")
        self.assertIn("calculator", words)
        self.assertNotIn("legal", words)


class ChangeNotes(unittest.TestCase):
    def test_keeps_lines_that_say_what_shipped(self):
        body = "Summary\n- Browser analytics no longer loads before a cookie choice\n- refactor helper\n- The 3 extended beta accounts get the January trial"
        got = tracker_evidence.change_notes(body)
        self.assertEqual(len(got), 2)
        self.assertIn("cookie choice", got[0])

    def test_last_word_is_the_newest_comment(self):
        item = {"comments": [{"createdAt": "2026-11-26T01:00", "body": "old"}, {"createdAt": "2026-11-27T01:00", "body": "live page still shows the older method"}]}
        self.assertTrue(tracker_evidence.last_word(item).startswith("2026-11-27: live page"))


class ThinChunks(unittest.TestCase):
    def test_chunk_with_no_matched_quote_is_thin(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.chunk01.txt").write_text("We plan to open signup to the public on December 1, 2026. " * 3)
            (Path(d) / "b.chunk01.txt").write_text("Nothing here was ever quoted by any reader at all. " * 3)
            (Path(d) / "r.md").write_text("| a.chunk01 | \"We plan to open signup to the public on December 1\" | new |\n")
            stats = thin_chunks.density(d, [Path(d) / "r.md"])
            names, _, _ = thin_chunks.thin(stats)
            self.assertEqual(stats["a.chunk01.txt"][0], 1)
            self.assertEqual(names, ["b.chunk01.txt"])


class ScanPack(unittest.TestCase):
    def test_small_pack_with_no_signals_is_lean(self):
        self.assertEqual(scan_pack.decide({"chars": 40000})[0], "lean")

    def test_one_strong_signal_offers_full(self):
        setting, strong, _ = scan_pack.decide({"chars": 120000, "done_no_link": 12})
        self.assertEqual(setting, "offer-full")
        self.assertEqual(strong[0][0], "done_no_link")

    def test_any_weak_signal_offers_full_and_none_stays_middle(self):
        self.assertEqual(scan_pack.decide({"chars": 120000})[0], "middle")
        self.assertEqual(scan_pack.decide({"chars": 160000})[0], "offer-full")

    def test_reads_the_scan_line_from_evidence(self):
        text = "# Tracker evidence\nSCAN {\"named\": 51, \"done_no_link\": 3}\n"
        self.assertEqual(scan_pack.read_scan(text)["named"], 51)

    def test_level_is_recorded_with_tokens(self):
        with tempfile.TemporaryDirectory() as d:
            run_state.main([d, "level", "middle", "--tokens", "500000"])
            self.assertIn("Setting used:** middle; about 500,000 tokens", run_state.report(run_state.load(d)))


class CarryCheck(unittest.TestCase):
    EVIDENCE = ("| #12 | CLOSED | 2026-01-01 | 0 | 0 | NO FIX EVIDENCE | title |\n"
                "## Status mismatches\n| Item | Document | Document says | Tracker says |\n|---|---|---|---|\n"
                "| #30 | a.md | OPEN | CLOSED |\n")

    def test_lists_findings_missing_from_the_result(self):
        gaps = carry_check.missing(self.EVIDENCE, "Item #12 was checked.")
        self.assertEqual(gaps, {30: "status mismatch"})

    def test_nothing_missing_when_all_are_named(self):
        self.assertEqual(carry_check.missing(self.EVIDENCE, "#12 and #30 are covered."), {})


class CoverageCheck(unittest.TestCase):
    def test_flags_copyleft_and_unlicensed_dependencies(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "composer.lock").write_text(json.dumps({"packages": [
                {"name": "a/ok", "license": ["MIT"]}, {"name": "b/gpl", "license": ["GPL-3.0-only"]}, {"name": "c/none"}]}))
            count, flagged, unlisted = coverage_check.dependency_licenses(d)
            self.assertEqual(count, 3)
            self.assertEqual(len(flagged), 2)
            self.assertEqual(unlisted, 0)

    def test_npm_lockfile_without_a_license_is_not_flagged_as_unlicensed(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "package-lock.json").write_text(json.dumps({"packages": {"": {}, "node_modules/x": {"version": "1"}}}))
            count, flagged, unlisted = coverage_check.dependency_licenses(d)
            self.assertEqual((flagged, unlisted), ([], 1))

    def test_repo_rows_find_license_and_missing_notice(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "LICENSE").write_text("MIT")
            rows = {t: r for t, r, e in coverage_check.repo_rows(Path(d))}
            self.assertEqual(rows[12], "FOUND")
            self.assertEqual(rows[14], "NOT FOUND")

    def test_ui_files_are_not_policy_or_notice_files(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "assets").mkdir()
            (Path(d) / "assets" / "search-terms.tsx").write_text("x")
            (Path(d) / "assets" / "notice.tsx").write_text("x")
            rows = {t: r for t, r, e in coverage_check.repo_rows(Path(d))}
            self.assertEqual((rows[1], rows[14]), ("NOT FOUND", "NOT FOUND"))
            (Path(d) / "TERMS.md").write_text("x")
            (Path(d) / "NOTICE").write_text("x")
            rows = {t: r for t, r, e in coverage_check.repo_rows(Path(d))}
            self.assertEqual((rows[1], rows[14]), ("FOUND", "FOUND"))

    def test_breach_wording_with_hours_is_found(self):
        rows = {t: r for t, r, e in coverage_check.mention_rows("The processor tells you of a personal data breach no later than 48 hours.", "dpa")}
        self.assertEqual(rows[20], "FOUND")

    def test_mention_rows_report_missing_topics(self):
        rows = {t: r for t, r, e in coverage_check.mention_rows("We charge VAT. Content is AI-generated.", "docs")}
        self.assertEqual((rows[29], rows[30], rows[27]), ("FOUND", "FOUND", "NOT FOUND"))

    def test_day_counts_compare(self):
        self.assertEqual(coverage_check.day_counts("a 30-day trial"), [30])
        self.assertEqual(coverage_check.day_counts("31 day trial and 14-day refund"), [14, 31])


class BuildDocs(unittest.TestCase):
    DATA = {"business": "Corner Bakery", "prepared": "2026-12-02",
            "questions": [
                {"id": "Q2", "plan": "BY EMAIL", "tag": "CAN WAIT", "question": "B?", "live": {"label": "BOGUS"}},
                {"id": "Q1", "plan": "ASK TODAY", "tag": "URGENT", "question": "A?", "live": {"label": "SEEN LIVE", "checked": "2026-12-02", "source": "/dpa"}}],
            "redline": [{"id": "R1", "where": "x", "old": "We use no cookies.", "new": "One cookie.", "source": "scan", "date": "2026-12-02"}],
            "founders": {"do_next": ["Find the contract"]}}

    def _build(self):
        import zipfile
        build_docs.warnings.clear()
        d = tempfile.mkdtemp()
        data_path = Path(d) / "d.json"
        data_path.write_text(json.dumps(self.DATA))
        self.assertEqual(build_docs.main([str(data_path), str(Path(d) / "out")]), 0)
        return Path(d) / "out", zipfile

    def test_writes_three_files_with_valid_xml_text(self):
        import xml.dom.minidom
        out, zipfile = self._build()
        names = sorted(p.name for p in out.iterdir())
        self.assertEqual(len(names), 2)  # no HTML page unless asked for
        for p in out.glob("*.docx"):
            with zipfile.ZipFile(p) as z:
                body = z.read("word/document.xml").decode()
                xml.dom.minidom.parseString(body)
                self.assertNotIn("&lt;w:r&gt;", body)  # no escaped XML shown as text
        brief = next(p for p in out.glob("Counsel*.docx"))
        with zipfile.ZipFile(brief) as z:
            body = z.read("word/document.xml").decode()
        self.assertIn("ASK TODAY: 1", body)
        self.assertIn("<w:strike/>", body)
        self.assertIn("<w:tblHeader/>", body)

    def test_unknown_label_becomes_not_found_with_a_warning(self):
        self._build()
        self.assertTrue(any("BOGUS" in w for w in build_docs.warnings))

    def test_ask_today_rows_sort_first(self):
        qs = sorted(self.DATA["questions"], key=build_docs.order_key)
        self.assertEqual([q["id"] for q in qs], ["Q1", "Q2"])


class WordOrder(unittest.TestCase):
    """Word rejects some files that LibreOffice opens; check the tag order it is strict about."""
    RPR = ["rFonts", "b", "bCs", "i", "iCs", "strike", "color", "sz", "szCs", "u"]
    PPR = ["pStyle", "keepNext", "spacing", "ind", "jc"]

    def test_run_and_paragraph_properties_follow_schema_order(self):
        import re
        import zipfile
        d = tempfile.mkdtemp()
        p = Path(d) / "d.json"
        p.write_text(json.dumps(BuildDocs.DATA))
        build_docs.main([str(p), str(Path(d) / "o")])
        for f in Path(d, "o").glob("*.docx"):
            with zipfile.ZipFile(f) as z:
                xml = z.read("word/document.xml").decode()
            for block in re.findall(r"<w:rPr>(.*?)</w:rPr>", xml):
                tags = [t for t in re.findall(r"<w:(\w+)", block) if t in self.RPR]
                self.assertEqual(tags, sorted(tags, key=self.RPR.index), block)
            for block in re.findall(r"<w:pPr>(.*?)</w:pPr>", xml):
                tags = [t for t in re.findall(r"<w:(\w+)", block) if t in self.PPR]
                self.assertEqual(tags, sorted(tags, key=self.PPR.index), block)


class CounselPrivacy(unittest.TestCase):
    def test_counsel_contact_allowed_on_cover_and_flagged_elsewhere(self):
        d = Path(tempfile.mkdtemp())
        data = d / "d.json"
        data.write_text(json.dumps({"counsel": {"lawyer": "Dana Whitlock, Whitlock & Pryor LLP", "contact": "dwhitlock@example.com, 555-014-0134"}}))
        (d / "00 Cover.md").write_text("Contact dwhitlock@example.com 555-014-0134")
        (d / "03 Questions.md").write_text("Ask dwhitlock@example.com or owner@bakery.example")
        res = subprocess.run([sys.executable, str(Path(privacy_scan.__file__)), "--counsel", str(data), str(d / "00 Cover.md"), str(d / "03 Questions.md")],
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 1)
        self.assertNotIn("00 Cover.md", res.stdout)
        self.assertIn("03 Questions.md", res.stdout)
        self.assertEqual(res.stdout.count("| email |"), 2)

    def test_docx_files_are_read(self):
        d = tempfile.mkdtemp()
        p = Path(d) / "d.json"
        p.write_text(json.dumps(BuildDocs.DATA | {"founders": {"do_next": ["Email owner@bakery.example"]}}))
        build_docs.main([str(p), str(Path(d) / "o")])
        res = subprocess.run([sys.executable, str(Path(privacy_scan.__file__)), str(Path(d) / "o")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 1)
        self.assertIn("email", res.stdout)


class PackageFiles(unittest.TestCase):
    def test_unknown_names_are_reported_and_known_ones_are_not(self):
        import build_package
        d = Path(tempfile.mkdtemp())
        for n in ("00 Cover and Index.docx", "02 Founders Summary.html", "08 Research - X.docx", "manifest.json", "owner notes.txt", "Founders private.docx"):
            (d / n).write_text("x")
        self.assertEqual(build_package.unknown_names(d), ["Founders private.docx", "owner notes.txt"])

    def test_html_page_only_with_flag(self):
        d = tempfile.mkdtemp()
        p = Path(d) / "d.json"
        p.write_text(json.dumps(BuildDocs.DATA))
        build_docs.main([str(p), str(Path(d) / "o"), "--html"])
        self.assertTrue(list((Path(d) / "o").glob("*.html")))

    def test_package_holds_no_pdf(self):
        d = tempfile.mkdtemp()
        p = Path(d) / "d.json"
        p.write_text(json.dumps(BuildDocs.DATA))
        import build_package
        build_package.main([str(p), str(Path(d) / "o")])
        self.assertEqual(list(Path(d).rglob("*.pdf")), [])
        self.assertTrue(list(Path(d).rglob("02 Founders Summary.docx")))


class HartwellSample(unittest.TestCase):
    SAMPLE = Path(__file__).resolve().parents[2] / "samples" / "hartwell-bakery"

    def test_shipped_package_matches_a_fresh_build_of_the_data_file(self):
        import build_package
        d = tempfile.mkdtemp()
        build_docs.warnings.clear()
        self.assertEqual(build_package.main([str(self.SAMPLE / "hartwell-bakery.json"), d]), 0)
        fresh = json.loads(next(Path(d).glob("Counsel Package *")).joinpath("manifest.json").read_text())
        shipped = json.loads((self.SAMPLE / "package" / "manifest.json").read_text())
        strip = lambda m: {f["name"]: f["words"] for f in m["files"] if f["no"] != "00"}  # the cover also says whether the gate ran
        self.assertEqual(strip(fresh), strip(shipped))
        warns = [w for w in build_docs.warnings if "gate not run" not in w]
        self.assertEqual(warns, [])

    def test_sample_holds_no_pdf_and_no_real_business_terms(self):
        self.assertEqual(list(self.SAMPLE.rglob("*.pdf")), [])
        text = (self.SAMPLE / "hartwell-bakery.json").read_text().lower()
        for word in ("critforge", "stylus"):
            self.assertNotIn(word, text)
