#!/usr/bin/env python3
"""Keep a record of which checks ran in a counsel-brief run, and print the block for the documents.

Usage:
    run_state.py FOLDER mark NAME ran|skipped [--tokens N] [--files F ...]
    run_state.py FOLDER level lean|middle|full [--tokens N | --total N]   # setting used; --total N sets the running total; --tokens N ADDS N to the running total (call it once per helper)
    run_state.py FOLDER need NAME --why "reason"   # the lead thinks this check is needed
    run_state.py FOLDER gate       # exit 1 while a needed check has no answer from the owner
    run_state.py FOLDER offer      # checks still to offer, needed ones first, with cost
    run_state.py FOLDER report     # the "Checks that ran / did not run" block for both documents
    run_state.py FOLDER stale      # inputs that changed since a check ran

The record is FOLDER/manifest.json. `report` is generated from it, so the documents cannot
claim a check that did not run. Standard library only.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

COST = 100000  # tokens a helper costs before it reads anything (measured, December 2026)

# name: (what it does, what stays unchecked if it is skipped, recommended)
CHECKS = {
    "fix-confirmer": ("Reads the code to see whether each done item does what was promised",
                      "Done items stay labeled 'reported', not 'code shows'", True),
    "cold-review": ("An independent read of the finished documents for gaps and over-claiming",
                    "Nobody but the writer has read the documents", True),
    "specialists": ("Contract, license, IP and patent readers, for folders that hold that material",
                    "Contracts, licenses and IP are summarized by the lead only", False),
    "general-counsel": ("A business-level ranking of risks and the order to ask outside counsel",
                        "Risks are listed but not ranked for the founders", False),
}


def load(folder):
    p = Path(folder) / "manifest.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"checks": {}}


def save(folder, data):
    Path(folder).mkdir(parents=True, exist_ok=True)
    (Path(folder) / "manifest.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def offered(data):
    """Checks that have not run, as [(name, what, unchecked, recommended)], recommended first."""
    rows = [(n, w, u, r) for n, (w, u, r) in CHECKS.items() if data["checks"].get(n, {}).get("status") != "ran"]
    return sorted(rows, key=lambda r: (not data["checks"].get(r[0], {}).get("needed"), not r[3]))


def unanswered(data):
    """Needed checks the owner has not yet answered (neither ran nor skipped)."""
    return [n for n, c in data["checks"].items() if c.get("needed") and c.get("status") not in ("ran", "skipped")]


def report(data):
    ran = [n for n in CHECKS if data["checks"].get(n, {}).get("status") == "ran"]
    lines = []
    if data.get("level"):
        lines.append("**Setting used:** {}; about {:,} tokens.".format(data["level"], data.get("tokens", 0)))
    lines += ["**Checks that ran:** " + (", ".join(ran) if ran else "none beyond the lead's own reading") + "."]
    left = offered(data)
    if left:
        lines.append("**Checks that did not run, and what that leaves unchecked:**")
        for n, _, u, _ in left:
            c = data["checks"].get(n, {})
            tag = " RECOMMENDED BY THE LEGAL ASSISTANT ({})".format(c.get("why", "no reason recorded")) if c.get("needed") else ""
            lines.append("- {}{}: {}.".format(n, tag, u))
    return "\n".join(lines)


def stale(data):
    out = []
    for name, c in data["checks"].items():
        for f, h in (c.get("files") or {}).items():
            if not Path(f).exists() or sha(f) != h:
                out.append((name, f))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder")
    ap.add_argument("action", choices=["mark", "level", "need", "gate", "offer", "report", "stale"])
    ap.add_argument("name", nargs="?")
    ap.add_argument("status", nargs="?", choices=["ran", "skipped"])
    ap.add_argument("--tokens", type=int, default=0)
    ap.add_argument("--total", type=int, default=None, help="set the running token total instead of adding to it")
    ap.add_argument("--why", default="")
    ap.add_argument("--files", nargs="*", default=[])
    a = ap.parse_args(argv)
    data = load(a.folder)
    if a.action == "mark":
        if a.name not in CHECKS or not a.status:
            ap.error("mark needs a NAME from {} and ran|skipped".format(", ".join(CHECKS)))
        c = data["checks"].setdefault(a.name, {})
        c.update({"status": a.status, "tokens": a.tokens, "files": {f: sha(f) for f in a.files}})
        save(a.folder, data)
        print("{}: {}".format(a.name, a.status))
    elif a.action == "level":
        if a.name not in ("lean", "middle", "full"):
            ap.error("level takes lean, middle or full")
        data["level"] = a.name
        data["tokens"] = a.total if a.total is not None else data.get("tokens", 0) + a.tokens
        save(a.folder, data)
        print("level {} ({:,} tokens so far)".format(a.name, data["tokens"]))
    elif a.action == "need":
        if a.name not in CHECKS or not a.why:
            ap.error("need takes a NAME from {} and --why \"reason\"".format(", ".join(CHECKS)))
        data["checks"].setdefault(a.name, {}).update({"needed": True, "why": a.why})
        save(a.folder, data)
        print("{}: needed ({})".format(a.name, a.why))
    elif a.action == "gate":
        left = unanswered(data)
        for n in left:
            print("{}: the legal assistant thinks this is needed and the owner has not answered. Ask now.".format(n))
        if not left:
            print("Every needed check has an answer.")
        return 1 if left else 0
    elif a.action == "offer":
        for n, w, u, r in offered(data):
            c = data["checks"].get(n, {})
            tag = " NEEDED, per the legal assistant: " + c.get("why", "") if c.get("needed") else (" (recommended)" if r else "")
            print("- {}{}: {}. About {:,} tokens. If skipped: {}.".format(n, tag, w, COST, u))
    elif a.action == "report":
        print(report(data))
    else:
        s = stale(data)
        for name, f in s:
            print("{}: input changed or missing: {}".format(name, f))
        if not s:
            print("No input has changed.")
        return 1 if s else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
