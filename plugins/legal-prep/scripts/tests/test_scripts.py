import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import reading_log
import score_run
import tracker_evidence


class TrackerEvidence(unittest.TestCase):
    def test_collects_refs_and_ignores_non_refs(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("See #12 and #340. Colour &#39; and url/#5 are not items. #12 again.")
            self.assertEqual(list(tracker_evidence.collect_refs([d])), [12, 340])

    def test_closed_with_nothing_is_no_fix_evidence(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": []}), "NO FIX EVIDENCE")

    def test_closed_by_a_change_is_evidence_even_with_no_comment(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "comments": [], "closedByPullRequestsReferences": [{}]}), "closed by a linked change")

    def test_not_planned_and_open(self):
        self.assertEqual(tracker_evidence.classify({"state": "CLOSED", "stateReason": "NOT_PLANNED"}), "closed, not planned")
        self.assertEqual(tracker_evidence.classify({"state": "OPEN"}), "open")


class ReadingLog(unittest.TestCase):
    def test_every_line_lands_in_exactly_one_chunk(self):
        lines = ["line %d\n" % i if i % 7 else "\n" for i in range(1000)]
        spans = list(reading_log.chunks(lines, 350))
        self.assertEqual(spans[0][0], 0)
        self.assertEqual(spans[-1][1], 1000)
        for (a, b), (c, d) in zip(spans, spans[1:]):
            self.assertEqual(b, c)

    def test_writes_log_with_a_row_per_chunk(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "doc.md"
            src.write_text("x\n" * 800)
            out = Path(d) / "out"
            reading_log.main([str(src), "--out", str(out), "--lines", "350"])
            log = (out / "reading-log.md").read_text()
            self.assertEqual(log.count("doc.chunk"), 3)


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
