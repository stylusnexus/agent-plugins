"""Tests for scrub_ai_tells.py. Run: python3 -m unittest discover (from this folder)."""

from __future__ import annotations

import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scrub_ai_tells.py"

ZWSP = chr(0x200B)
LDQ, RDQ, RSQ = chr(0x201C), chr(0x201D), chr(0x2019)
ELLIPSIS = chr(0x2026)
EM, EN = chr(0x2014), chr(0x2013)
NBSP, NNBSP = chr(0x00A0), chr(0x202F)
ZWNJ, ZWJ = chr(0x200C), chr(0x200D)


def run(*args: str, stdin: bytes = b"") -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), *args], input=stdin, capture_output=True
    )


class WriteTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        path = self.dir / name
        path.write_bytes(text.encode("utf-8"))
        return path

    def scrubbed(self, name: str, text: str, *flags: str) -> str:
        path = self.write(name, text)
        run(str(path), "--write", "--no-backup", *flags)
        return path.read_bytes().decode("utf-8")

    def test_zero_width_joiner_and_non_joiner_kept(self) -> None:
        text = f"a{ZWJ}b{ZWNJ}c\n"
        self.assertEqual(self.scrubbed("a.md", text + ZWSP), text)

    def test_em_dash_replaced(self) -> None:
        got = self.scrubbed("a.txt", f"one {EM} two{EM}three{EM}\n", "--em-dash", " - ")
        self.assertEqual(got, "one - two - three -\n")

    def test_consecutive_em_dashes_replaced_once(self) -> None:
        got = self.scrubbed(
            "a.txt", f"a{EM}{EM}b c {EM} {EM}{EM} d\n{EM}{EM} Name\n", "--em-dash", " - "
        )
        self.assertEqual(got, f"a - b c - d\n{EM}{EM} Name\n")

    def test_paragraphs_stay_separate(self) -> None:
        got = self.scrubbed("a.md", f"one {EM}\n\n{EM} two\n", "--em-dash", " - ")
        self.assertEqual(got, f"one -\n\n{EM} two\n")

    def test_exotic_spaces_collapse_to_plain_space(self) -> None:
        got = self.scrubbed("a.txt", f"10{NNBSP}km{NBSP}now{chr(0x3000)}ok\n")
        self.assertEqual(got, "10 km now ok\n")

    def test_repeat_backups_keep_every_current_content(self) -> None:
        path = self.write("a.md", f"one{ZWSP}\n")
        run(str(path), "--write")
        path.write_bytes(f"two{ZWSP}\n".encode("utf-8"))
        run(str(path), "--write")
        path.write_bytes(f"three{ZWSP}\n".encode("utf-8"))
        run(str(path), "--write")
        for name, word in (("a.md.bak", "one"), ("a.md.bak.1", "two"), ("a.md.bak.2", "three")):
            self.assertEqual(
                (self.dir / name).read_text(encoding="utf-8"), f"{word}{ZWSP}\n"
            )

    def test_permissions_kept_and_no_temp_left(self) -> None:
        path = self.write("a.md", f"x{ZWSP}y\n")
        path.chmod(0o640)
        run(str(path), "--write")
        for f in (path, self.dir / "a.md.bak"):
            self.assertEqual(stat.S_IMODE(f.stat().st_mode), 0o640)
        self.assertEqual(sorted(os.listdir(self.dir)), ["a.md", "a.md.bak"])

    def test_write_replaces_file_rather_than_editing_in_place(self) -> None:
        path = self.write("a.md", f"x{ZWSP}y\n")
        other = self.dir / "hardlink"
        os.link(path, other)
        run(str(path), "--write", "--no-backup")
        self.assertEqual(path.read_text(encoding="utf-8"), "xy\n")
        self.assertEqual(other.read_text(encoding="utf-8"), f"x{ZWSP}y\n")

    def test_symlink_never_written_through(self) -> None:
        real = self.write("real.dat", f"x{ZWSP}y\n")
        link = self.dir / "link.md"
        link.symlink_to(real)
        proc = run(str(link), "--write")
        self.assertIn(b"symlink", proc.stderr)
        self.assertTrue(link.is_symlink())
        self.assertEqual(real.read_text(encoding="utf-8"), f"x{ZWSP}y\n")
        self.assertFalse((self.dir / "link.md.bak").exists())

    def test_dangling_backup_symlink_not_written_through(self) -> None:
        path = self.write("a.md", f"x{ZWSP}y\n")
        (self.dir / "a.md.bak").symlink_to(self.dir / "elsewhere")
        run(str(path), "--write")
        self.assertFalse((self.dir / "elsewhere").exists())
        self.assertTrue((self.dir / "a.md.bak.1").is_file())

    def test_symlinked_directories_not_followed(self) -> None:
        outside = self.dir / "outside"
        tree = self.dir / "tree"
        outside.mkdir()
        tree.mkdir()
        target = outside / "a.md"
        target.write_bytes(f"x{ZWSP}y\n".encode("utf-8"))
        (tree / "sub").symlink_to(outside, target_is_directory=True)
        for arg in (tree, tree / "sub"):
            run(str(arg), "--write")
            self.assertEqual(target.read_text(encoding="utf-8"), f"x{ZWSP}y\n")

    def test_markdown_code_untouched(self) -> None:
        dirty = f"{ZWSP}{NBSP}{EM}{EN}{LDQ}q{RDQ}{ELLIPSIS}"
        code = (
            f"```python\nx = 'a {dirty}'\n```\n\n"
            f"~~~~\n~~~\nb {dirty}\n~~~~\n\n"
            f"> ```\n> c {dirty}\n> ```\n\n"
            f"Inline `d {dirty}` and ``e ` {dirty}`` and `f\n{dirty}`.\n\n"
            f"```\nunclosed {dirty}\n"
        )
        flags = ("--em-dash", " - ", "--en-dash", "-", "--ellipsis", "--straighten-quotes")
        for name in ("a.md", "a.mdx"):
            self.assertEqual(self.scrubbed(name, code, *flags), code)
            path = self.write(name, code)
            proc = run(str(path))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn(b"left alone", proc.stderr)
            self.assertIn(b"0 tell(s) total", proc.stderr)

    def test_prose_around_code_still_rewritten(self) -> None:
        got = self.scrubbed(
            "a.md",
            f"- stray ` tick\n- `x{EM}y` {EM} z{ZWSP}\n\n\\` a{EM}b `\n",
            "--em-dash", " - ",
        )
        self.assertEqual(got, f"- stray ` tick\n- `x{EM}y` - z\n\n\\` a - b `\n")

    def test_bom_before_fence_still_protects_code(self) -> None:
        bom = chr(0xFEFF)
        got = self.scrubbed("a.md", f"{bom}```\na{ZWSP}b\n```\n")
        self.assertEqual(got, f"```\na{ZWSP}b\n```\n")

    def test_front_matter_punctuation_untouched(self) -> None:
        front = f"---\ntitle: {LDQ}A{RDQ} {EM} B{ELLIPSIS} 1{EN}2\n---\n"
        flags = ("--em-dash", " - ", "--en-dash", "-", "--ellipsis", "--straighten-quotes")
        got = self.scrubbed("a.md", front.replace("B", f"B{ZWSP}") + f"\nc {EM} d\n", *flags)
        self.assertEqual(got, front + "\nc - d\n")
        path = self.write("a.md", front)
        self.assertEqual(run(str(path)).returncode, 0)

    def test_straighten_quotes_only_for_prose_suffixes(self) -> None:
        text = f"{LDQ}hi{RDQ}\n"
        for name in ("a.md", "a.txt", "a.rst", "A.MD"):
            self.assertEqual(self.scrubbed(name, text, "--straighten-quotes"), '"hi"\n', name)
        for name in ("a.py", "a.json", "a.js", "a.mdx", "a.markdown", "a.htm", "noext"):
            self.assertEqual(self.scrubbed(name, text, "--straighten-quotes"), text, name)

    def test_straighten_quotes_applies_to_stdin(self) -> None:
        proc = run("--write", "--straighten-quotes", stdin=f"{LDQ}hi{RDQ}".encode("utf-8"))
        self.assertEqual(proc.stdout, b'"hi"')

    def test_markdown_html_tags_keep_quotes(self) -> None:
        tag = f'<a title="say {LDQ}hi{RDQ} > now"\n   alt={RSQ}x{RSQ}>'
        got = self.scrubbed("a.md", f"{tag}it{RSQ}s</a>\n", "--straighten-quotes")
        self.assertEqual(got, f"{tag}it's</a>\n")

    def test_non_utf8_stdin_clear_error(self) -> None:
        for args in ((), ("--write",)):
            proc = run(*args, stdin=b"\xff\xfe\x00bad")
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(b"not valid UTF-8", proc.stderr)
            self.assertNotIn(b"Traceback", proc.stderr)
            self.assertEqual(proc.stdout, b"")

    def test_htm_scanned_in_folders(self) -> None:
        self.write("a.htm", f"x{ZWSP}y\n")
        self.assertEqual(run(str(self.dir)).returncode, 1)

    def test_invisible_only_gate(self) -> None:
        path = self.write("a.md", f"a {EM} b{NBSP}{LDQ}c{RDQ}\n")
        self.assertEqual(run(str(path), "--invisible-only").returncode, 0)
        path = self.write("a.md", f"a {EM} b{ZWSP}\n")
        proc = run(str(path), "--invisible-only")
        self.assertEqual(proc.returncode, 1)
        self.assertIn(b"1 tell(s) total", proc.stderr)
        self.assertNotIn(b"em_dash", proc.stderr)

    def test_invisible_only_write_keeps_exotic_spaces(self) -> None:
        got = self.scrubbed("a.md", f"a{NBSP}:{ZWSP}\n", "--invisible-only")
        self.assertEqual(got, f"a{NBSP}:\n")

    def test_invisible_only_rejects_punctuation_flags(self) -> None:
        path = self.write("a.md", f"a {EM} b\n")
        proc = run(str(path), "--invisible-only", "--em-dash", " - ")
        self.assertEqual(proc.returncode, 2)

    def test_crlf_preserved(self) -> None:
        path = self.write("a.md", f"one{ZWSP} line\r\ntwo\r\n")
        run(str(path), "--write")
        self.assertEqual(path.read_bytes(), "one line\r\ntwo\r\n".encode("utf-8"))

    def test_quotes_and_ellipsis_untouched_by_default(self) -> None:
        text = f"She said {LDQ}hi{RDQ} and it{RSQ}s fine{ELLIPSIS}{ZWSP}\n"
        path = self.write("a.md", text)
        run(str(path), "--write")
        self.assertEqual(path.read_text(encoding="utf-8"), text.replace(f"{ZWSP}", ""))

    def test_flags_rewrite_quotes_and_ellipsis(self) -> None:
        path = self.write("a.md", f"{LDQ}hi{RDQ} it{RSQ}s{ELLIPSIS}\n")
        run(str(path), "--write", "--straighten-quotes", "--ellipsis")
        self.assertEqual(path.read_text(encoding="utf-8"), '"hi" it\'s...\n')

    def test_backup_created(self) -> None:
        original = f"x{ZWSP}y\n"
        path = self.write("a.md", original)
        run(str(path), "--write")
        backup = self.dir / "a.md.bak"
        self.assertTrue(backup.is_file())
        self.assertEqual(backup.read_text(encoding="utf-8"), original)

    def test_no_backup_flag(self) -> None:
        path = self.write("a.md", f"x{ZWSP}y\n")
        run(str(path), "--write", "--no-backup")
        self.assertFalse((self.dir / "a.md.bak").exists())

    def test_html_quotes_never_straightened(self) -> None:
        text = f'<p title="say {LDQ}hi{RDQ}">ok</p>\n'
        path = self.write("a.html", text)
        run(str(path), "--write", "--straighten-quotes")
        self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_stdin_crlf_preserved(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-I", str(SCRIPT), "--write"],
            input=f"a{ZWSP}b\r\nc\r\n".encode("utf-8"),
            capture_output=True,
        )
        self.assertEqual(proc.stdout, b"ab\r\nc\r\n")

    def test_report_exits_1_on_tells(self) -> None:
        path = self.write("a.md", f"x{ZWSP}y\n")
        self.assertEqual(run(str(path)).returncode, 1)
        self.assertEqual(path.read_text(encoding="utf-8"), f"x{ZWSP}y\n")


if __name__ == "__main__":
    unittest.main()
