#!/usr/bin/env python3
"""List the chunks the readers found little in, so an upgrade reads only those.

Usage:
    thin_chunks.py CHUNK_DIR READER_FILE... [--ratio 0.5]

CHUNK_DIR holds the *.chunkNN.txt files from reading_log.py. Each READER_FILE is a
reader's output. A reader's table quotes the old wording; this script finds which
chunk each quote came from (first 40 characters, whitespace and quote marks ignored)
and counts quotes per 10,000 characters of chunk. A chunk is THIN when it has no
matched quote, or its density is under RATIO times the median density. Prints one
line per chunk and a final "THIN:" line. Standard library only.
"""
import re
import sys
from pathlib import Path

KEY = 40


def norm(s):
    return re.sub(r"[\s*_`'\"‘’“”]+", " ", s).strip().lower()


def quotes(reader_text):
    """Cells of table rows that look like quoted old wording (30+ characters)."""
    out = []
    for line in reader_text.splitlines():
        if not line.startswith("|"):
            continue
        for cell in line.strip("|").split("|"):
            c = norm(cell)
            if len(c) >= 30 and not c.startswith("---"):
                out.append(c[:KEY])
    return out


def density(chunk_dir, reader_files):
    chunks = {p.name: norm(p.read_text(encoding="utf-8", errors="replace")) for p in sorted(Path(chunk_dir).glob("*.chunk*.txt"))}
    hits = {n: 0 for n in chunks}
    for rf in reader_files:
        for q in quotes(Path(rf).read_text(encoding="utf-8", errors="replace")):
            for n, t in chunks.items():
                if q in t:
                    hits[n] += 1
                    break
    return {n: (hits[n], len(chunks[n])) for n in chunks}


def thin(stats, ratio=0.5):
    dens = {n: h * 10000.0 / max(c, 1) for n, (h, c) in stats.items()}
    ordered = sorted(dens.values())
    median = ordered[len(ordered) // 2] if ordered else 0.0
    return [n for n, d in dens.items() if stats[n][0] == 0 or d < ratio * median], dens, median


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ratio = 0.5
    if "--ratio" in argv:
        i = argv.index("--ratio")
        ratio = float(argv[i + 1])
        del argv[i:i + 2]
    if len(argv) < 2:
        print(__doc__)
        return 2
    stats = density(argv[0], argv[1:])
    names, dens, median = thin(stats, ratio)
    for n, (h, c) in sorted(stats.items()):
        print("{:<8}{:>4} quotes {:>7} chars  {:.2f} per 10k  {}".format("THIN" if n in names else "ok", h, c, dens[n], n))
    print("Median {:.2f} per 10k. THIN: {}".format(median, ", ".join(names) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
