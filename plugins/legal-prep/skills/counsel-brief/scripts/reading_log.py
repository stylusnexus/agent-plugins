#!/usr/bin/env python3
"""Split the source documents into chunks and write the reading log.

    reading_log.py --out DIR [--chars 24000] FILE_OR_DIR...

Every text file is cut into chunks of about --chars characters (about ten pages), cut at
a paragraph break where one is near. Size is counted in characters, not lines, because a
Markdown paragraph is often one very long line. Each chunk is written to DIR as its own file, and
DIR/reading-log.md lists every chunk with an empty "read by" cell. A run is complete
only when every row is filled in. Standard library only.
"""
import argparse
import sys
from pathlib import Path


def chunks(text, size):
    """Yield (start, end) character ranges of about `size`, breaking at a paragraph or line end."""
    start, n = 0, len(text)
    while start < n:
        end = min(start + size, n)
        if end < n:
            cut = text.rfind("\n\n", start + size // 2, end)
            if cut == -1:
                cut = text.rfind("\n", start + size // 2, end)
            if cut == -1:
                cut = text.rfind(" ", start + size // 2, end)
            end = cut + 1 if cut != -1 else end
        yield start, end
        start = end


def unique_stem(f, base, used):
    """Return a file-name stem that no other file in this run has: the path under `base`, flattened.

    Two files called README.md in different folders must not overwrite each other's chunks.
    """
    try:
        rel = f.relative_to(base)
    except ValueError:
        rel = Path(f.name)
    stem = "_".join(rel.with_suffix("").parts).replace(" ", "_")[-70:]
    n = used.get(stem, 0)
    used[stem] = n + 1
    return stem if n == 0 else "{}-{}".format(stem, n + 1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--chars", type=int, default=24000)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, skipped, used = [], [], {}
    for root in a.paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        base = root.parent if root.is_file() else root
        for f in files:
            try:
                text = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                skipped.append(f.name)
                continue
            stem = unique_stem(f, base, used)
            for i, (s, e) in enumerate(chunks(text, a.chars), 1):
                name = "{}.chunk{:02d}.txt".format(stem, i)
                (out / name).write_text(text[s:e], encoding="utf-8")
                rows.append("| {} | {} | {}-{} | {} | | |".format(f.name, name, s + 1, e, e - s))
    log = ["# Reading log", "", "The lead fills in the last two cells from each reader's closing line. A run is complete only when every row is filled.", "",
           "| Source file | Chunk | Characters | Count | Read by | Read in full? |", "|---|---|---|---|---|---|"] + rows
    if skipped:
        log += ["", "Not text, not chunked (read another way or name as unread): " + ", ".join(skipped)]
    (out / "reading-log.md").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("{} chunk(s) from {} row(s); log at {}".format(len(rows), len(rows), out / "reading-log.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
