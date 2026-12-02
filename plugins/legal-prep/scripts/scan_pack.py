#!/usr/bin/env python3
"""Size up a pack before any helper runs, and say whether to offer the Full setting.

Usage:
    scan_pack.py --evidence EVIDENCE.txt [--code-files N] FILE_OR_DIR...

EVIDENCE.txt is the output of tracker_evidence.py (its last line starts with SCAN).
Prints each signal, and the setting to start with. Middle is the default. The scan is
free, so run it before starting helpers. Thresholds are first guesses, to be tuned on
measured runs. Standard library only.

Offer Full when any strong signal trips or any two weak ones do.
"""
import argparse
import json
import sys
from pathlib import Path

STRONG = [("done_no_link", 10, "done items with no linked change"),
          ("search_unnamed", 8, "topic-search items the documents never name"),
          ("status_mismatch", 10, "items whose stated status differs from the tracker")]
WEAK = [("chars", 150000, "characters in the old documents"),
        ("named", 40, "tracker items named"),
        ("merged_since", 30, "changes merged since the old documents"),
        ("code_files", 300, "files in the code repository")]


def size_of(paths):
    chars = files = 0
    for root in paths:
        root = Path(root)
        for f in ([root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())):
            try:
                chars += len(f.read_text(encoding="utf-8"))
                files += 1
            except (UnicodeDecodeError, OSError):
                pass
    return chars, files


def read_scan(evidence_text):
    for line in reversed(evidence_text.splitlines()):
        if line.startswith("SCAN "):
            return json.loads(line[5:])
    return {}


def decide(m):
    """Return (setting, strong hits, weak hits) for a dict of measurements."""
    strong = [(k, m.get(k, 0), t, w) for k, t, w in STRONG if m.get(k, 0) >= t]
    weak = [(k, m.get(k, 0), t, w) for k, t, w in WEAK if m.get(k, 0) >= t]
    chars = m.get("chars", 0)
    if chars < 100000 and not strong:
        setting = "lean"
    elif strong or len(weak) >= 2:
        setting = "offer-full"
    else:
        setting = "middle"
    return setting, strong, weak


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--evidence")
    ap.add_argument("--code-files", type=int, default=0)
    a = ap.parse_args(argv)
    chars, files = size_of(a.paths)
    m = read_scan(Path(a.evidence).read_text(encoding="utf-8")) if a.evidence else {}
    m.update({"chars": chars, "files": files, "code_files": a.code_files})
    setting, strong, weak = decide(m)
    print("Old documents: {:,} characters in {} file(s).".format(chars, files))
    for k, v, t, w in strong:
        print("STRONG: {} {} (limit {}): {}".format(v, w, t, k))
    for k, v, t, w in weak:
        print("weak: {} {} (limit {}): {}".format(v, w, t, k))
    print({"lean": "Start with LEAN: the lead reads the documents; no reader helpers.",
           "middle": "Start with MIDDLE: about 3 readers split by whole document, one facts helper. No signal asks for more.",
           "offer-full": "Start with MIDDLE and ASK THE OWNER ONCE whether to run FULL instead: signals above."}[setting])
    return 0


if __name__ == "__main__":
    sys.exit(main())
