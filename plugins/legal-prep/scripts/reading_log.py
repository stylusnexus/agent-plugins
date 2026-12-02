#!/usr/bin/env python3
"""Split the source documents into chunks and write the reading log.

    reading_log.py --out DIR [--lines 350] FILE_OR_DIR...

Every text file is cut into chunks of about --lines lines (about ten pages), cut at a
blank line where one is near. Each chunk is written to DIR as its own file, and
DIR/reading-log.md lists every chunk with an empty "read by" cell. A run is complete
only when every row is filled in. Standard library only.
"""
import argparse
import sys
from pathlib import Path


def chunks(lines, size):
    """Yield (start, end) line ranges of about `size`, breaking at a blank line."""
    start, n = 0, len(lines)
    while start < n:
        end = min(start + size, n)
        if end < n:
            for back in range(end, max(start + size // 2, start + 1), -1):
                if not lines[back - 1].strip():
                    end = back
                    break
        yield start, end
        start = end


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--lines", type=int, default=350)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, skipped = [], []
    for root in a.paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for f in files:
            try:
                lines = f.read_text(encoding="utf-8").splitlines(keepends=True)
            except (UnicodeDecodeError, OSError):
                skipped.append(f.name)
                continue
            for i, (s, e) in enumerate(chunks(lines, a.lines), 1):
                name = "{}.chunk{:02d}.txt".format(f.stem.replace(" ", "_")[:60], i)
                (out / name).write_text("".join(lines[s:e]), encoding="utf-8")
                rows.append("| {} | {} | {}-{} | {} | | |".format(f.name, name, s + 1, e, e - s))
    log = ["# Reading log", "", "A run is complete only when every row has a reader and a result.", "",
           "| Source file | Chunk | Lines | Count | Read by | Read in full? |", "|---|---|---|---|---|---|"] + rows
    if skipped:
        log += ["", "Not text, not chunked (read another way or name as unread): " + ", ".join(skipped)]
    (out / "reading-log.md").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("{} chunk(s) from {} row(s); log at {}".format(len(rows), len(rows), out / "reading-log.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
