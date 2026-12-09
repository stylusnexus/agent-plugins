"""Federal filing checklist. Checks what is recorded. Never files, signs, pays or submits."""
import datetime
from urllib.parse import urlparse
from . import record

BASES = {"use-in-commerce": "Use in commerce", "intent-to-use": "Intent to use", "unknown": "Not decided"}
OWNER_FIELDS = ("name", "entity_type", "address")
ASK_COUNSEL_DATES = [
    "the response period after an Office action [VERIFY]",
    "the period to show use after a notice of allowance, if the basis is intent to use [VERIFY]",
    "the maintenance filings after registration [VERIFY]",
]


OFFICIAL = ("uspto.gov",)
FRESH_DAYS = 14


def _sourced(x, now):
    """An official https page, fetched in this run (within two weeks)."""
    url = str(x.get("source_url", ""))
    host = urlparse(url).hostname or ""
    if not (url.startswith("https://") and any(host == h or host.endswith("." + h) for h in OFFICIAL)):
        return False
    if not record.date_ok(x.get("fetched"), now):
        return False
    fetched = datetime.date.fromisoformat(x["fetched"]) if len(x["fetched"]) == 10 else None
    return bool(fetched and (now or record.today()) - fetched <= datetime.timedelta(days=FRESH_DAYS))


def money(fee, now=None):
    """The amount only with an official URL and a fetch date. Otherwise [VERIFY]."""
    if _sourced(fee, now) and fee.get("amount"):
        return f"{fee['amount']} (fetched {fee['fetched']}: {fee['source_url']})"
    return "[VERIFY]"


def when(item, now=None):
    if _sourced(item, now) and item.get("date"):
        return f"{item['date']} (fetched {item['fetched']}: {item['source_url']})"
    return "[VERIFY]"


def check(f, rec, now=None):
    """Return open items. An empty list means the record is complete, not that anything is right."""
    try:
        return _check(f, rec, now)
    except (KeyError, TypeError, AttributeError) as e:
        return [f"filing.json is malformed ({type(e).__name__}: {e})"]


def _check(f, rec, now):
    out, ev = [], rec.get("evidence", [])
    if f.get("matter_id") != rec.get("matter_id"):
        out.append("matter_id does not match matter.json")
    basis = f.get("basis", "unknown")
    if basis not in BASES:
        out.append(f"basis must be use-in-commerce, intent-to-use or unknown (found '{basis}')")
    elif basis == "unknown":
        out.append("federal basis is not decided. Ask counsel: use in commerce or intent to use?")
    live = [r for r in ev if not r.get("gap")]
    if basis == "use-in-commerce":
        if not any(r["kind"] == "first-use-commerce" and r.get("date") not in (None, "unknown") for r in live):
            out.append("use in commerce: no dated first use in commerce")
        spec = next((r for r in live if r["id"] == f.get("specimen")), None)
        if not spec or spec["kind"] != "specimen":
            out.append("use in commerce: name the evidence row that is the specimen")
        elif spec.get("date") in (None, "unknown") or not (spec.get("source") or spec.get("url")):
            out.append(f"{spec['id']}: the specimen needs a date and a source file or URL")
    if basis == "use-in-commerce":
        planned = sorted({c for g in rec.get("goods", []) if not g.get("in_use") for c in g.get("classes", [])}
                         - {c for g in rec.get("goods", []) if g.get("in_use") for c in g.get("classes", [])})
        out += [f"class {c}: no goods or services are in use yet. Ask counsel about the basis for this class" for c in planned]
    if basis == "intent-to-use" and not f.get("intent_note"):
        out.append("intent to use: record, in the owner's words, the plan to use the mark")
    goods_classes = sorted({c for g in rec.get("goods", []) for c in g.get("classes", [])})
    classes = sorted(f.get("classes", []))
    if not classes:
        out.append("classes: none listed")
    out += [f"class {c}: in the goods but not in the filing classes" for c in goods_classes if c not in classes]
    out += [f"class {c}: in the filing classes but no goods or services use it" for c in classes if c not in goods_classes]
    wording = {i.get("class") for i in f.get("identification", []) if i.get("wording")}
    out += [f"class {c}: no identification wording" for c in classes if c not in wording]
    owner, rec_owner = f.get("owner") or {}, (rec.get("mark") or {}).get("owner") or {}
    out += [f"owner: {k} is missing" for k in OWNER_FIELDS if not owner.get(k)]
    if owner.get("name") and owner["name"] != rec_owner.get("name"):
        out.append("owner: name differs from matter.json")
    if f.get("state_registration") in (None, "undecided"):
        out.append("state registration: optional. Ask counsel whether to add it")
    if f.get("watch_service") in (None, "undecided"):
        out.append("watch service: ask counsel whether to set one up")
    if not f.get("fees"):
        out.append("fees: none listed. Ask counsel [VERIFY]")
    out += [f"fee '{x.get('item', '?')}': [VERIFY] (no official URL and fetch date)" for x in f.get("fees", []) if money(x, now) == "[VERIFY]"]
    out += [f"date '{x.get('what', '?')}': [VERIFY] (no official URL and fetch date)" for x in f.get("dates", []) if when(x, now) == "[VERIFY]"]
    return out


def state(f, rec, now=None):
    return "draft" if check(f, rec, now) else "ready for counsel review"


def blocks(f, rec, now=None):
    findings = check(f, rec, now)
    owner = f.get("owner") or {}
    sp = next((r for r in rec.get("evidence", []) if r.get("id") == f.get("specimen")), None)
    cls = {i.get("class"): i for i in f.get("identification", [])}
    out = [("title", f"Filing Checklist: {rec['mark']['text']}"),
           ("p", f"State: {state(f, rec, now)}. Counsel decides every item. Nobody has filed anything."),
           ("h", "Open items")]
    out += [("p", x) for x in findings] or [("p", "No open items.")]
    out += [("h", "What is recorded"),
            ("table", [["Item", "Recorded"],
                       ["Federal basis", BASES.get(f.get("basis", "unknown"), "Not decided")],
                       ["Classes", ", ".join(str(c) for c in sorted(f.get("classes", []))) or "Not found"],
                       ["Specimen", f"{sp['id']}: {sp['statement']} ({sp.get('date', 'unknown')})" if sp else "Not found"],
                       ["Owner", ", ".join(f"{owner[k]}" for k in OWNER_FIELDS if owner.get(k)) or "Not found"],
                       ["State registration (optional)", str(f.get("state_registration") or "undecided")],
                       ["Watch service", str(f.get("watch_service") or "undecided")]]),
            ("h", "Identification wording (a draft for counsel)")]
    out += [("table", [["Class", "Wording", "Label"]] + [[c, cls.get(c, {}).get("wording") or "Not found",
                                                          record.LABELS.get(cls.get(c, {}).get("label"), "AI draft")] for c in sorted(f.get("classes", []))])]
    fees = [[x.get("item", "Not found"), money(x, now)] for x in f.get("fees", [])]
    out += [("h", "Fees"), ("table", [["Fee", "Amount"]] + (fees or [["Not found", "[VERIFY]"]])), ("h", "Dates to diarize")]
    dates = [[x.get("what", "Not found"), when(x, now)] for x in f.get("dates", [])]
    out += [("table", [["Date", "When"]] + (dates or [["Not found", "[VERIFY]"]]))]
    out += [("p", "Ask counsel which dates to diarize, including " + "; ".join(ASK_COUNSEL_DATES) + ".")]
    out += [("p", "The owner or counsel completes the form, signs, pays and submits at https://www.uspto.gov. This skill does none of that.")]
    return out
