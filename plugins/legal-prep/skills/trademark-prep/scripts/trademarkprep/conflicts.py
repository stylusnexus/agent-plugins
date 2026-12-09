"""Conflict table: similar marks ranked as questions for counsel. It never states a conclusion."""
import re
from . import record, research

BANNED = record.BANNED

LEVEL = {"high": 3, "medium": 2, "low": 1, "unknown": 3}  # unknown ranks as high, so it never lowers a row
GOODS = {"identical": 3, "related": 2, "different": 1, "unknown": 3}


def validate(items, runs):
    hits = {h.get("id") for r in runs for h in r.get("hits", [])}
    errs, ids = [], [c.get("id") for c in items]
    for c in items:
        cid = c.get("id", "?")
        if ids.count(c.get("id")) > 1:
            errs.append(f"{cid}: duplicate ID")
        if c.get("hit") not in hits:
            errs.append(f"{cid}: unknown hit {c.get('hit')}")
        for k in ("sound", "look", "meaning"):
            if c.get(k) not in LEVEL:
                errs.append(f"{cid}: {k} must be high, medium, low or unknown")
        if c.get("goods") not in GOODS:
            errs.append(f"{cid}: goods must be identical, related, different or unknown")
        q = c.get("question", "")
        if not q.strip().endswith("?"):
            errs.append(f"{cid}: write an open question for counsel that ends with ?")
        for v in record.strings(c):
            if BANNED.search(v):
                errs.append(f"{cid}: '{v[:40]}' states a legal conclusion. Ask a question instead")
    return errs


def score(c):
    return sum(LEVEL[c[k]] for k in ("sound", "look", "meaning")) + 2 * GOODS[c["goods"]]


def ranked(items):
    return sorted(items, key=lambda c: (-score(c), c["id"]))


def table(items, runs):
    hits = {h["id"]: h for r in runs for h in r.get("hits", [])}
    head = ["Rank", "Their mark", "Status", "Sound", "Look", "Meaning", "Goods", "Source", "Question for counsel"]
    rows = []
    for n, c in enumerate(ranked(items), 1):
        h = hits[c["hit"]]
        rows.append([n, h["mark"] + (f" ({h['owner']})" if h.get("owner") not in (None, "", "Not found") else ""), h["status"], c["sound"], c["look"],
                     c["meaning"], c["goods"], research.hit_label(h), c["question"]])
    return [head] + rows
