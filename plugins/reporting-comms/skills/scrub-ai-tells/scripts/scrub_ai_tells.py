#!/usr/bin/env python3
"""Report and remove invisible characters, unusual spaces and punctuation tells.

Zero dependencies, stdlib only, so it runs in a Node repo, a Python repo, or a
bare directory of markdown with no install step.

This removes characters only. It does NOT detect or remove any watermark.
Statistical watermarking, such as SynthID text watermarking, works through
which tokens a model picks, so editing characters is not a way to find or
strip it.
"""
from __future__ import annotations

import argparse
import os
import re
import stat
import sys
import tempfile
from pathlib import Path
from typing import List, Tuple

# Invisible characters with no linguistic function anywhere, so deleting them
# cannot change meaning: soft hyphen, combining grapheme joiner, zero-width
# space, word joiner, byte-order mark.
#
# DELIBERATELY EXCLUDED, do not "complete" this set:
#   U+200C ZWNJ and U+200D ZWJ are load-bearing. ZWJ builds emoji sequences, so
#   deleting it splits a family emoji into separate people. ZWNJ is required
#   Persian and Indic orthography. An earlier version of this class spanned
#   U+200B-U+200D and did exactly that damage.
#   Bidi controls are excluded for the same reason: meaningful in
#   mixed-direction text. They are a spoofing vector, but that is a security
#   concern with a different owner, not prose residue.
INVISIBLE = re.compile("[\u00ad\u034f\u200b\u2060\ufeff]")

# Space characters that are not U+0020. Collapsed to a plain space rather than
# deleted, because they ARE holding words apart. Some are intentional, e.g.
# no-break spaces in French punctuation or between a number and its unit.
EXOTIC_SPACE = re.compile("[\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000]")

# Visible, valid punctuation that is still a tell because models overuse it.
# Each is a separate editorial decision, so each gets its own flag.
TELLS = {
    "invisible": INVISIBLE,
    "exotic_space": EXOTIC_SPACE,
    "em_dash": re.compile("\u2014"),
    "en_dash": re.compile("\u2013"),
    "curly_quote": re.compile("[\u2018\u2019\u201c\u201d]"),
    "ellipsis": re.compile("\u2026"),
}
PUNCTUATION = ("em_dash", "en_dash", "curly_quote", "ellipsis")

# A run of em dashes counts as one break. Only HORIZONTAL space is absorbed:
# \s would eat the blank line between two Markdown paragraphs and weld them
# together. Requiring a non-space, non-dash before the run leaves a
# line-initial dash alone, which is an attribution, not a tell.
EM_DASH_RUN = re.compile(
    "(?<=[^\\s\u2014])[^\\S\r\n]*\u2014(?:[^\\S\r\n]*\u2014)*[^\\S\r\n]*"
)

TEXT_SUFFIXES = {".md", ".mdx", ".txt", ".markdown", ".rst", ".html", ".htm"}
MARKDOWN_SUFFIXES = {".md", ".mdx", ".markdown"}

# --straighten-quotes is an allowlist. Anywhere else (code, JSON, HTML, JSX)
# a quote character can be syntax or data.
QUOTE_SUFFIXES = {".md", ".txt", ".rst"}

SKIP_DIRS = {"node_modules", ".git", "dist", ".next"}

FRONT_MATTER = re.compile(
    "\\A\ufeff?---[ \t]*\r?\n(?:.*?\r?\n)??(?:---|\\.\\.\\.)[ \t]*(?=\r?\n|\\Z)",
    re.DOTALL,
)
FENCE = re.compile(
    "\ufeff?(?P<quote>(?:[ \t]{0,3}>)*)"
    "(?P<lead>[ \t]*(?:(?:[-*+]|\\d+[.)])[ \t]+)?)"
    "(?P<fence>`{3,}(?=[^`]*$)|~{3,})(?P<info>.*)$"
)
# Lines that start a new block, so an inline code span cannot reach into them.
BLOCK_START = re.compile("[ \t]*(?:#{1,6}[ \t]|(?:[-*+]|\\d+[.)])[ \t]|\\|)")
QUOTE_PREFIX = re.compile("(?:[ \t]{0,3}>)*")
HTML_TAG = re.compile(
    "<!--.*?-->|</?[A-Za-z](?:\"[^\"]*\"|'[^']*'|[^'\"<>])*>", re.DOTALL
)

Spans = List[Tuple[int, int]]


def inline_code_spans(text: str, start: int, end: int) -> Spans:
    """Backtick spans in one block: a run closes on the next run of equal length."""
    runs = [m.span() for m in re.compile("`+").finditer(text, start, end)]
    spans: Spans = []
    i = 0
    while i < len(runs):
        a, b = runs[i]
        slashes = 0
        while a - slashes > start and text[a - slashes - 1] == "\\":
            slashes += 1
        a += slashes % 2  # an escaped backtick cannot open a span
        for j in range(i + 1, len(runs)):
            if b > a and runs[j][1] - runs[j][0] == b - a:
                spans.append((a, runs[j][1]))
                i = j
                break
        i += 1
    return spans


def code_spans(text: str, start: int = 0) -> Spans:
    """Fenced code blocks and inline code spans in Markdown."""
    spans: Spans = []
    fence = None  # (start offset, marker, quote depth, column)
    block_start = start

    def flush(upto: int) -> None:
        spans.extend(inline_code_spans(text, block_start, upto))

    for line in re.compile("[^\n]*\n?").finditer(text, start):
        body = line.group().rstrip("\r\n")
        quote = QUOTE_PREFIX.match(body).group()
        m = FENCE.match(body)
        if fence:
            opened, marker, depth, column = fence
            if quote.count(">") >= depth:
                if (
                    m
                    and m["fence"].startswith(marker)
                    and not m["info"].strip()
                    and m["quote"].count(">") == depth
                    and len(m["lead"]) <= column + 3
                ):
                    spans.append((opened, line.end()))
                    fence = None
                    block_start = line.end()
                continue
            # The block quote ended, which also ends the fence inside it.
            spans.append((opened, line.start()))
            fence = None
            block_start = line.start()
        if m:
            flush(line.start())
            opened = line.start() + body.startswith("\ufeff")  # a BOM is not code
            fence = (opened, m["fence"], m["quote"].count(">"), len(m["lead"]))
            continue
        rest = body[len(quote):]
        if not rest.strip() or BLOCK_START.match(rest):
            flush(line.start())
            block_start = line.start() if rest.strip() else line.end()
    if fence:
        spans.append((fence[0], len(text)))  # unclosed: runs to the end
    else:
        flush(len(text))
    return spans


def protected(text: str, markdown: bool) -> dict[str, Spans]:
    """For each kind of tell, the ranges that rewrites must not touch."""
    code: Spans = []
    front: Spans = []
    tags: Spans = []
    if markdown:
        m = FRONT_MATTER.match(text)
        if m:
            front = [m.span()]
        code = code_spans(text, m.end() if m else 0)
        masked = list(text)
        for a, b in front + code:
            masked[a:b] = " " * (b - a)
        tags = [t.span() for t in HTML_TAG.finditer("".join(masked))]
    blocked = {name: code + (front if name in PUNCTUATION else []) for name in TELLS}
    blocked["curly_quote"] = blocked["curly_quote"] + tags
    return blocked


def overlaps(m: "re.Match[str]", spans: Spans) -> bool:
    return any(m.start() < b and a < m.end() for a, b in spans)


def report(text: str, markdown: bool = False) -> tuple[dict[str, int], int]:
    """Count tells without changing anything. Returns the counts a rewrite can
    reach, plus how many more sit in protected ranges."""
    blocked = protected(text, markdown)
    counts: dict[str, int] = {}
    left_alone: dict[str, int] = {}
    for name, pattern in TELLS.items():
        hits = list(pattern.finditer(text))
        counts[name] = sum(not overlaps(m, blocked[name]) for m in hits)
        left_alone[name] = len(hits) - counts[name]
    return counts, left_alone


def scrub(
    text: str,
    em_dash: str | None = None,
    en_dash: str | None = None,
    ellipsis: str | None = None,
    curly_quotes: bool = False,
    markdown: bool = False,
    invisible_only: bool = False,
) -> str:
    """Delete invisibles always; collapse unusual spaces unless invisible_only;
    rewrite visible punctuation only where a replacement was given. `None` means
    leave that character alone."""

    def apply(out: str, kind: str, pattern: "re.Pattern[str]", repl) -> str:
        spans = protected(out, markdown)[kind]
        return pattern.sub(
            lambda m: m.group() if overlaps(m, spans) else repl(m), out
        )

    out = apply(text, "invisible", INVISIBLE, lambda m: "")
    if invisible_only:
        return out
    out = apply(out, "exotic_space", EXOTIC_SPACE, lambda m: " ")
    if em_dash is not None:
        def _swap(m: "re.Match[str]") -> str:
            rest = m.string[m.end():]
            ends_line = rest == "" or rest[0] in "\r\n"
            return em_dash.rstrip() if ends_line else em_dash

        out = apply(out, "em_dash", EM_DASH_RUN, _swap)
    if en_dash is not None:
        out = apply(out, "en_dash", TELLS["en_dash"], lambda m: en_dash)
    if ellipsis is not None:
        out = apply(out, "ellipsis", TELLS["ellipsis"], lambda m: ellipsis)
    if curly_quotes:
        out = apply(
            out, "curly_quote", TELLS["curly_quote"],
            lambda m: "'" if m.group() in "\u2018\u2019" else '"',
        )
    return out


def targets(paths: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if not p.is_dir():
            found.append(p)
            continue
        if p.is_symlink():
            print(f"skipped {p}: symlinked directory", file=sys.stderr)
            continue
        tree: list[Path] = []
        # followlinks=False: a symlink inside the tree must not lead outside it.
        for root, dirs, files in os.walk(p, followlinks=False):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                f = Path(root, name)
                if (
                    f.is_file()
                    and f.suffix.lower() in TEXT_SUFFIXES
                    and not SKIP_DIRS.intersection(f.parts)
                ):
                    tree.append(f)
        found += sorted(tree)
    return found


def make_backup(path: Path, data: bytes, mode: int) -> Path:
    """Save data to the first free name of FILE.bak, FILE.bak.1, ..."""
    n = 0
    while True:
        backup = path.with_name(f"{path.name}.bak.{n}" if n else f"{path.name}.bak")
        try:
            # O_EXCL never overwrites, and refuses a symlink, even a broken one.
            fd = os.open(backup, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            n += 1
            continue
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(backup, mode)
        return backup


def write_atomic(path: Path, data: bytes, mode: int) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Report or remove invisible characters and punctuation tells.",
        epilog="Default is report-only. Exits 1 when tells are found. "
               "Add --invisible-only to use it as a CI gate.",
    )
    ap.add_argument("paths", nargs="*", help="Files or directories. Omit to read stdin.")
    ap.add_argument("--write", action="store_true",
                    help="Rewrite in place (or to stdout for stdin). "
                         "Saves FILE.bak, FILE.bak.1, ... first.")
    ap.add_argument("--no-backup", action="store_true", help="With --write, do not save a backup.")
    ap.add_argument("--invisible-only", action="store_true",
                    help="Count, fail on and remove only invisible characters. "
                         "Unusual spaces and punctuation are ignored.")
    ap.add_argument("--em-dash", default=None, metavar="STR",
                    help="Replacement for em dashes, e.g. ', ' or '; ' or ' - '. Omit to leave them.")
    ap.add_argument("--en-dash", default=None, metavar="STR",
                    help="Replacement for en dashes. Omit to leave them (number ranges are legitimate).")
    ap.add_argument("--ellipsis", action="store_true",
                    help="Replace the ellipsis glyph with three periods. Off by default.")
    ap.add_argument("--straighten-quotes", action="store_true",
                    help="Replace curly quotes with straight ones. Off by default; applies "
                         "only to .md, .txt and .rst files and stdin.")
    args = ap.parse_args()

    if args.invisible_only and (
        args.em_dash is not None or args.en_dash is not None
        or args.ellipsis or args.straighten_quotes
    ):
        ap.error("--invisible-only cannot be combined with punctuation flags")

    opts = dict(
        em_dash=args.em_dash,
        en_dash=args.en_dash,
        ellipsis="..." if args.ellipsis else None,
        curly_quotes=args.straighten_quotes,
        invisible_only=args.invisible_only,
    )

    def count(text: str, markdown: bool) -> tuple[dict[str, int], int]:
        counts, left_alone = report(text, markdown)
        if args.invisible_only:
            return {"invisible": counts["invisible"]}, left_alone["invisible"]
        return counts, sum(left_alone.values())

    if not args.paths:
        # Bytes in and out, so CRLF line endings survive unchanged.
        try:
            text = sys.stdin.buffer.read().decode("utf-8")
        except UnicodeDecodeError as exc:
            print(f"error: stdin is not valid UTF-8 ({exc})", file=sys.stderr)
            return 2
        if args.write:
            sys.stdout.buffer.write(scrub(text, **opts).encode("utf-8"))
            return 0
        counts, left_alone = count(text, False)
        show("stdin", counts, left_alone)
        return 1 if sum(counts.values()) else 0

    total = 0
    for path in targets(args.paths):
        if args.write and path.is_symlink():
            print(f"skipped {path}: symlink, not written through", file=sys.stderr)
            continue
        try:
            raw = path.read_bytes()
            text = raw.decode("utf-8")
        except (UnicodeDecodeError, OSError) as exc:
            print(f"skipped {path}: {exc}", file=sys.stderr)
            continue
        suffix = path.suffix.lower()
        markdown = suffix in MARKDOWN_SUFFIXES
        counts, left_alone = count(text, markdown)
        n = sum(counts.values())
        total += n
        if args.write:
            file_opts = dict(opts, markdown=markdown)
            if suffix not in QUOTE_SUFFIXES:
                file_opts["curly_quotes"] = False
            new = scrub(text, **file_opts)
            if new != text:
                mode = stat.S_IMODE(path.stat().st_mode)
                if not args.no_backup:
                    print(f"backup {make_backup(path, raw, mode)}", file=sys.stderr)
                # Bytes, not text mode, which could change CRLF line endings.
                write_atomic(path, new.encode("utf-8"), mode)
                print(f"scrubbed {path} ({n} tells found)", file=sys.stderr)
        elif n or left_alone:
            show(str(path), counts, left_alone)

    if not args.write:
        print(f"\n{total} tell(s) total", file=sys.stderr)
    return 1 if total and not args.write else 0


def show(label: str, counts: dict[str, int], left_alone: int = 0) -> None:
    hits = {k: v for k, v in counts.items() if v}
    print(f"{label}:" if hits else f"clean: {label}", file=sys.stderr)
    for kind, n in hits.items():
        print(f"  {kind:<13} {n}", file=sys.stderr)
    if left_alone:
        print(f"  ({left_alone} more in code, front matter or HTML tags, left alone)",
              file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
