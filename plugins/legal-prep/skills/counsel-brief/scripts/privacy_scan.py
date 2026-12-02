#!/usr/bin/env python3
"""Scan documents for personal details and secrets before anything is shared.

Usage:
    privacy_scan.py [--allow FILE] FILE_OR_DIR...

Finds email addresses, phone numbers, street addresses and common key or token formats.
Prints one row per hit: file, line, kind and a masked snippet (never the full value).
--allow names a text file with one string per line (for example the business's public
support email); a hit containing an allowed string is skipped.
--counsel names the package data file: the contact details in its "counsel" block (lawyer,
contact, conflict, meeting) are allowed in files named "00 ..." (cover) and "01 ..." (brief page 1)
and flagged everywhere else, so owner or counsel details do not leak into the other files.
Word (.docx) files are read as text. Exit code 1 when anything is found. Standard library only. A person still reads the hits:
the script cannot judge names or context.
"""
import argparse
import re
import sys
from pathlib import Path

PATTERNS = [
    ("email", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("phone", re.compile(r"(?<![\w.])(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\w])")),
    ("street address", re.compile(r"\b\d{1,5}\s+(?:[A-Z][a-z]+\s+){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Lane|Ln|Drive|Dr|Court|Ct|Boulevard|Blvd|Way|Place|Pl)\b\.?")),
    ("payment key", re.compile(r"\b(?:sk|pk|rk)_(?:live|test)_[A-Za-z0-9]{10,}")),
    ("code host token", re.compile(r"\b(?:ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}")),
    ("cloud key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("chat token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("web token", re.compile(r"\beyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}")),
]


def mask(s):
    return s[:3] + "..." + s[-2:] if len(s) > 8 else s[:2] + "..."


def docx_text(path):
    import zipfile
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    return "\n".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml))


def counsel_strings(path):
    """Contact strings from the data file's counsel block: each email, phone and the lawyer's name."""
    import json
    co = json.loads(Path(path).read_text(encoding="utf-8")).get("counsel") or {}
    out = []
    for key in ("lawyer", "contact", "conflict", "meeting"):
        v = co.get(key)
        v = v if isinstance(v, list) else [v] if v else []
        for s in v:
            out.append(str(s))
            for kind, rx in PATTERNS[:3]:
                out += [m.group(0) for m in rx.finditer(str(s))]
    return out


def scan_text(text, allow=()):
    """Return [(line number, kind, masked snippet)] for every hit in `text`."""
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for kind, rx in PATTERNS:
            for m in rx.finditer(line):
                if any(a and a in m.group(0) for a in allow):
                    continue
                hits.append((n, kind, mask(m.group(0))))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--allow")
    ap.add_argument("--counsel")
    a = ap.parse_args(argv)
    allow = [l.strip() for l in Path(a.allow).read_text(encoding="utf-8").splitlines()] if a.allow else []
    cstr = counsel_strings(a.counsel) if a.counsel else []
    rows = []
    for root in a.paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for f in files:
            try:
                text = docx_text(f) if f.suffix == ".docx" else f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError, KeyError, ValueError):
                continue
            allowed = allow + (cstr if f.name[:3] in ("00 ", "01 ") else [])
            for n, kind, snip in scan_text(text, allowed):
                rows.append("| {} | {} | {} | {} |".format(f.name, n, kind, snip))
    if rows:
        print("| File | Line | Kind | Masked |\n|---|---|---|---|")
        print("\n".join(rows))
        print("\n{} hit(s). A person must read each one.".format(len(rows)))
        return 1
    print("No hits. Names and context still need a person.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
