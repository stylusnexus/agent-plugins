"""Validate matter.json before anything is written from it."""
from . import sources

STATUSES = {"documented", "reported", "inferred", "conflicting", "missing"}
EVENTS = {"design", "merge", "deploy start", "go-live", "public mention", "observed access"}


def validate(rec, matter):
    """Return a list of problems. Malformed input is a problem, not a crash."""
    try:
        return _validate(rec, matter)
    except sources.Escape as e:
        return [f"record: {e}"]
    except (KeyError, TypeError, AttributeError, ValueError) as e:
        return [f"record: malformed ({type(e).__name__}: {e})"]


def _validate(rec, matter):
    errs = []
    for key in ("matter_id", "title", "decision", "sources", "evidence", "questions"):
        if not rec.get(key):
            errs.append(f"record: '{key}' is required (use \"unknown\" if not known)")
    src = {s["id"] for s in rec.get("sources", [])}
    read = {s["id"] for s in rec.get("sources", []) if s.get("status") == "read"}
    for s in rec.get("sources", []):
        path = sources.resolve(matter, s["path"])
        if s.get("status") == "read" and (not path.is_file() or sources.sha256(path) != s.get("sha256")):
            errs.append(f"{s['id']}: source is missing or changed since inventory")
    rows = rec.get("evidence", []) + rec.get("exposure", []) + rec.get("contributions", []) + rec.get("differences", [])
    ids = [r.get("id") for r in rows]
    if not all(ids):
        return errs + ["record: every row needs an id"]
    errs += [f"{i}: duplicate ID" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for r in rows:
        rid, status = r.get("id", "?"), r.get("status")
        if status not in STATUSES:
            errs.append(f"{rid}: unknown evidence status '{status}'")
        if r.get("source") and r["source"] not in src:
            errs.append(f"{rid}: unknown source {r['source']}")
        if status in ("documented", "conflicting") and not (r.get("source") and r.get("locator")):
            errs.append(f"{rid}: {status} row needs a source and a locator")
        elif status in ("documented", "conflicting") and r["source"] not in read:
            errs.append(f"{rid}: source {r['source']} was not read")
        if status == "conflicting":
            other = r.get("conflicts_with") or []
            if not other or any(o not in ids for o in other):
                errs.append(f"{rid}: keep both sides of a conflict in conflicts_with")
    for r in rec.get("exposure", []):
        if r.get("event") not in EVENTS:
            errs.append(f"{r.get('id', '?')}: unknown event type '{r.get('event')}'")
    for r in rec.get("contributions", []):
        if r.get("kind") not in ("conception", "implementation", "ai-assistance"):
            errs.append(f"{r['id']}: kind must be conception, implementation or ai-assistance")
    for key, a in rec.get("interview", {}).items():
        if a.get("source") and (a["source"] not in read or not a.get("locator")):
            errs.append(f"interview {key}: source {a['source']} needs to be a read source with a locator")
    for q in rec.get("questions", []):
        qid = q.get("id", "?")
        errs += [f"{qid}: unknown evidence row {e}" for e in q.get("evidence", []) if e not in ids]
        if not q.get("evidence"):
            errs.append(f"{qid}: link at least one evidence row (add a 'missing' row for a gap)")
        if not q.get("decision"):
            errs.append(f"{qid}: state the decision needed")
    return errs
