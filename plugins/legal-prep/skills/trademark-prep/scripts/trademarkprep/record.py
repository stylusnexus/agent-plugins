"""Validate matter.json before anything is written from it."""
import datetime, re
from . import sources

LABELS = {"fact": "Fact", "owner": "Owner's word", "ai-research": "AI research", "ai-draft": "AI draft"}
KINDS = {"first-use-anywhere": "First use anywhere", "first-use-commerce": "First use in commerce",
         "specimen": "Specimen", "domain": "Domain", "handle": "Social handle", "state-filing": "Assumed-name or state filing"}
BANNED = re.compile(r"likel(?:y|ihood)\b[^.?;]{0,30}\b(?:confus|deceiv|mislead)|\bconfus\w*\b[^.?;]{0,15}\blikely|confusing\w*[\s-]+similar|"
                    r"will (?:be )?(?:confus|infring|refused|approved|register)|\binfringes\b|"
                    r"no (?:risk|conflict|problem|likelihood|chance)|\b(?:is|are) (?:clear|safe|available|free)\b|(?:safe|free) to (?:use|file)", re.I)
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


def today():
    return datetime.date.today()


def date_ok(value, now=None):
    """Valid partial ISO date, not in the future."""
    if not isinstance(value, str) or not DATE.match(value):
        return False
    try:
        year, month, day = (int(x) for x in (value.split("-") + ["1", "1"])[:3])
        return datetime.date(year, month, day) <= (now or today())
    except ValueError:
        return False


def strings(value):
    """Every string inside nested JSON, so a conclusion cannot hide in a sub-field."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def validate(rec, matter, now=None):
    """Return a list of problems. Malformed input is a problem, not a crash."""
    try:
        return _validate(rec, matter, now)
    except sources.Escape as e:
        return [f"record: {e}"]
    except (KeyError, TypeError, AttributeError, ValueError) as e:
        return [f"record: malformed ({type(e).__name__}: {e})"]


def _validate(rec, matter, now):
    errs = []
    for key in ("matter_id", "title", "decision", "sources", "goods", "evidence", "questions"):
        if not rec.get(key):
            errs.append(f"record: '{key}' is required (use \"unknown\" if not known)")
    mark = rec.get("mark") or {}
    if not mark.get("text"):
        errs.append("record: mark.text is required")
    if not (mark.get("owner") or {}).get("name"):
        errs.append("record: mark.owner.name is required")
    if not str(rec.get("decision", "")).strip().endswith("?"):
        errs.append("record: 'decision' must be a question for counsel that ends with ?")
    errs += [f"record: a conclusion is not allowed here: '{t[:60]}'. Ask a question instead"
             for t in strings({k: rec.get(k) for k in ("decision", "questions", "evidence", "goods")}) if BANNED.search(t)]
    src = {s["id"] for s in rec.get("sources", [])}
    read = {s["id"] for s in rec.get("sources", []) if s.get("status") == "read"}
    for s in rec.get("sources", []):
        path = sources.resolve(matter, s["path"])
        if s.get("status") == "read" and (not path.is_file() or sources.sha256(path) != s.get("sha256")):
            errs.append(f"{s['id']}: source is missing or changed since inventory")
    rows = rec.get("goods", []) + rec.get("evidence", [])
    ids = [r.get("id") for r in rows]
    if not all(ids):
        return errs + ["record: every row needs an id"]
    errs += [f"{i}: duplicate ID" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for g in rec.get("goods", []):
        classes = g.get("classes")
        if not isinstance(g.get("in_use"), bool):
            errs.append(f"{g['id']}: say whether the goods or services are in use today (in_use true or false)")
        if not g.get("description"):
            errs.append(f"{g['id']}: describe the goods or services in plain words")
        if not isinstance(classes, list) or not classes or not all(isinstance(c, int) and 1 <= c <= 45 for c in classes):
            errs.append(f"{g['id']}: classes must be Nice class numbers 1 to 45")
    for r in rows:
        rid = r["id"]
        if r.get("gap"):
            if any(r.get(k) for k in ("date", "url", "source", "statement", "label")):
                errs.append(f"{rid}: a gap row has no date, URL, source, statement or label")
            continue
        if r.get("label") not in LABELS:
            errs.append(f"{rid}: label must be fact, owner, ai-research or ai-draft (found '{r.get('label')}')")
        if r.get("source") and r["source"] not in src:
            errs.append(f"{rid}: unknown source {r['source']}")
        if r.get("label") == "fact":
            if not (r.get("source") and r.get("locator")):
                errs.append(f"{rid}: fact row needs a source and a locator")
            elif r["source"] not in read:
                errs.append(f"{rid}: source {r['source']} was not read")
        if r.get("label") == "ai-research" and not (str(r.get("url", "")).startswith("https://") and date_ok(r.get("fetched"), now)):
            errs.append(f"{rid}: AI research row needs an https URL and the date it was fetched")
    first = {}
    for r in rec.get("evidence", []):
        rid = r["id"]
        if r.get("gap"):
            if r.get("kind") not in KINDS:
                errs.append(f"{rid}: unknown kind '{r.get('kind')}'")
            continue
        if r.get("kind") not in KINDS:
            errs.append(f"{rid}: unknown kind '{r.get('kind')}'")
        if r.get("kind") in ("first-use-anywhere", "first-use-commerce", "specimen") and r.get("date") != "unknown":
            if not date_ok(r.get("date"), now):
                errs.append(f"{rid}: date must be YYYY, YYYY-MM or YYYY-MM-DD and not in the future, or 'unknown'")
            elif not (r.get("source") or r.get("label") in ("owner", "ai-research")):
                errs.append(f"{rid}: a date needs a source, or the owner's word")
            else:
                first.setdefault(r["kind"], []).append(r["date"])
        if r.get("kind") == "specimen" and not (r.get("source") or r.get("url")):
            errs.append(f"{rid}: a specimen needs a source file or a URL")
    a, c = min(first.get("first-use-anywhere", ["9999"])), min(first.get("first-use-commerce", ["9999"]))
    n = min(len(a), len(c))  # compare a partial date only as far as both dates go
    if a != "9999" and c != "9999" and c[:n] < a[:n]:
        errs.append("record: first use in commerce is dated before first use anywhere")
    for kind in KINDS:
        if not any(r.get("kind") == kind for r in rec.get("evidence", [])):
            errs.append(f"record: no row for '{kind}' (add a row, or a gap row with \"gap\": true)")
    for key, ans in rec.get("interview", {}).items():
        if ans.get("source") and (ans["source"] not in read or not ans.get("locator")):
            errs.append(f"interview {key}: source {ans['source']} needs to be a read source with a locator")
    for q in rec.get("questions", []):
        qid = q.get("id", "?")
        errs += [f"{qid}: unknown evidence row {e}" for e in q.get("evidence", []) if e not in ids]
        if not q.get("evidence"):
            errs.append(f"{qid}: link at least one evidence row (add a gap row for a gap)")
        if not str(q.get("decision", "")).strip().endswith("?"):
            errs.append(f"{qid}: write the question for counsel so that it ends with ?")
    return errs
