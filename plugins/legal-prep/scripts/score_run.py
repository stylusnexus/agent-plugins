#!/usr/bin/env python3
"""Score a test run of the counsel-brief skill against an answer key.

    score_run.py KEY.json RESULT.md

KEY.json is a list of facts the run must find:
    [{"id": "signup-date", "label": "Signup moved to Dec 31",
      "all": ["signup", "(Dec(ember)? 31|2026-12-31)"],      # every pattern, same paragraph
      "partial": ["signup"],                                   # optional weaker match
      "never": ["no fix evidence"]}]                           # optional: a hit is void if present
Patterns are case-insensitive regular expressions matched within one paragraph or table
row, so two facts mentioned far apart do not count as one finding. Prints a table with
the line that proves each hit, then the score. Exit code 1 unless every fact is a hit.
Standard library only.
"""
import json
import re
import sys


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n|\n(?=\|)|\n(?=[-*] |\d+\. )", text) if p.strip()]


def judge(fact, paras):
    """Return (verdict, proving paragraph)."""
    def has(p, pats):
        return all(re.search(x, p, re.I) for x in pats)
    for p in paras:
        if has(p, fact["all"]) and not any(re.search(x, p, re.I) for x in fact.get("never", [])):
            return "hit", p
    if fact.get("partial"):
        for p in paras:
            if has(p, fact["partial"]):
                return "partial", p
    return "miss", ""


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print(__doc__)
        return 2
    key = json.load(open(argv[0], encoding="utf-8"))
    paras = paragraphs(open(argv[1], encoding="utf-8").read())
    counts = {"hit": 0, "partial": 0, "miss": 0}
    print("| Fact | Verdict | Proof |")
    print("|---|---|---|")
    for fact in key:
        verdict, proof = judge(fact, paras)
        counts[verdict] += 1
        print("| {} | {} | {} |".format(fact["label"], verdict.upper(), " ".join(proof.split())[:160].replace("|", "/")))
    print("\nScore: {hit} of {n} found, {partial} partial, {miss} missed".format(n=len(key), **counts))
    return 0 if counts["hit"] == len(key) else 1


if __name__ == "__main__":
    sys.exit(main())
