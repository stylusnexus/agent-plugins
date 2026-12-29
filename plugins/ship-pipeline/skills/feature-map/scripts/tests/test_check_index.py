import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_index  # noqa: E402


def readme(command, covers):
    return (f"# Feature map\n\n## All features\n\n```sh feature-list\n{command}\n```\n\n"
            f"| Feature | Covers | Detail |\n|---|---|---|\n| Things | {covers} | none |\n\n## Other\n")


def run(text):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp, "README.md")
        path.write_text(text, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_index.main(["check_index.py", str(path)])
    return code, out.getvalue()


class CheckIndexTest(unittest.TestCase):
    def test_matching_index_has_no_warning(self):
        code, out = run(readme("printf '/a\\n/b\\n'", "`/a` `/b`"))
        self.assertEqual(code, 0)
        self.assertNotIn("::warning::", out)

    def test_names_added_and_removed_features_and_never_fails(self):
        code, out = run(readme("printf '/a\\n/new\\n'", "`/a` `/old`"))
        self.assertEqual(code, 0)
        self.assertIn("not in the feature index: /new", out)
        self.assertIn("not in the product: /old", out)

    def test_star_covers_a_group_and_brackets_are_literal(self):
        _, out = run(readme("printf '/gen/x\\n/gen/y\\n/maps/[id]\\n'", "`/gen/*` `/maps/[id]`"))
        self.assertNotIn("::warning::", out)

    def test_failing_or_empty_command_is_not_reported_as_matching(self):
        for command in ("false", "true"):
            code, out = run(readme(command, "`/a`"))
            self.assertEqual(code, 0)
            self.assertIn("feature map not checked", out)

    def test_missing_block_is_reported(self):
        _, out = run("# Feature map\n")
        self.assertIn("feature map not checked", out)


if __name__ == "__main__":
    unittest.main()
