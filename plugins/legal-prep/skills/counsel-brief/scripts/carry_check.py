#!/usr/bin/env python3
"""Check that findings the free scripts printed made it into the written result.

Usage:
    carry_check.py EVIDENCE.txt RESULT.md

EVIDENCE.txt is the output of tracker_evidence.py. Every item in its "Status mismatches"
table, and every item it lists as NO FIX EVIDENCE, must be named in RESULT.md. Prints
each missing item and exits 1 when any is missing. A finding found for free and then
dropped in the write-up is the failure this catches. Standard library only.
"""
import re
import sys
from pathlib import Path


def expected(evidence_text):
    """Return {item number: why it must appear} from an evidence file."""
    out = {}
    in_mismatch = False
    for line in evidence_text.splitlines():
        if line.startswith("## "):
            in_mismatch = line.startswith("## Status mismatches")
            continue
        m = re.match(r"\| #(\d+) \|", line)
        if not m:
            continue
        n = int(m.group(1))
        if in_mismatch:
            out[n] = "status mismatch"
        elif "NO FIX EVIDENCE" in line:
            out.setdefault(n, "no fix evidence")
    return out


def missing(evidence_text, result_text):
    named = {int(x) for x in re.findall(r"(?<![\w&/])#(\d{1,6})\b", result_text)}
    return {n: why for n, why in expected(evidence_text).items() if n not in named}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print(__doc__)
        return 2
    gaps = missing(Path(argv[0]).read_text(encoding="utf-8"), Path(argv[1]).read_text(encoding="utf-8"))
    for n, why in sorted(gaps.items()):
        print("#{} ({}) is in the scripts' output but not in the result.".format(n, why))
    if not gaps:
        print("Every scripted finding is in the result.")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
