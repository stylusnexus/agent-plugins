"""Clearance search gate. The owner approves each query. This module never sends one and never reads the matter folder."""
import datetime, hashlib, re, unicodedata
from . import record

DESTINATIONS = {
    "uspto": "https://tmsearch.uspto.gov/",
    "state-registry": "the Secretary of State trademark and business-name search for the state you name",
    "web": "a general web search for common-law use",
    "domains": "a domain registrar or WHOIS lookup",
    "app-stores": "the Apple App Store and Google Play search pages",
    "github": "https://github.com/search",
    "marketplaces": "the search page of each marketplace you name",
}
PATHLIKE = re.compile(r"[\\/]|~|\w\.(?:md|markdown|txt|docx?|pdf|json|csv|xlsx?|odt|rtf|sql|py|tsx?|js|pages|key|png|jpe?g)\b", re.I)
HIT_STATUS = {"registered", "pending", "abandoned or cancelled", "common-law use", "available", "unknown"}


class Denied(ValueError):
    pass


def digest(dest, query):
    return hashlib.sha256(f"{dest}\0{query}".encode()).hexdigest()


def approval(dest, query, operator, now=None):
    return {"destination": dest, "query": query, "operator": operator,
            "date": (now or datetime.date.today()).isoformat(), "sha256": digest(dest, query)}


def screen(query, private):
    if PATHLIKE.search(query):
        raise Denied("query looks like it carries a file or path")

    def squash(s):
        return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())
    for term in private:
        if squash(term) and squash(term) in squash(query):
            raise Denied("query contains a private term")


def confirm(dest, query, ask):
    """A person must type 'yes' after seeing exactly what would be searched."""
    if dest not in DESTINATIONS:
        raise Denied(f"unknown destination {dest}")
    if ask(f"Destination: {dest} ({DESTINATIONS[dest]})\nQuery: {query}\nThe agent may fetch public pages for this query only.\nType yes to approve: ").strip() != "yes":
        raise Denied("not approved")


def terminal(prompt):
    """Read from the controlling terminal, so piped or agent input cannot approve."""
    try:
        with open("/dev/tty", "r+") as tty:
            tty.write(prompt)
            tty.flush()
            return tty.readline()
    except OSError:
        raise Denied("no terminal: the owner must run this command in their own terminal")


def is_approved(dest, query, approvals):
    return any(a.get("sha256") == digest(dest, query) for a in approvals)


def check_runs(runs, approvals, now=None):
    """Problems in a runs file. Every run needs an approval and every hit needs a source or an UNVERIFIED label."""
    errs, seen = [], []
    for run in runs:
        where = f"{run.get('destination')} / {run.get('query')}"
        if run.get("destination") not in DESTINATIONS:
            errs.append(f"{where}: unknown destination")
        elif not is_approved(run["destination"], run.get("query", ""), approvals):
            errs.append(f"{where}: this exact query and destination are not approved")
        if not record.date_ok(run.get("date"), now):
            errs.append(f"{where}: run needs a valid date")
        if run.get("no_hits") and run.get("hits"):
            errs.append(f"{where}: no_hits is set but hits are listed")
        if not run.get("no_hits") and not run.get("hits"):
            errs.append(f"{where}: record the hits, or set no_hits with the URL and the date")
        if run.get("no_hits") and not (str(run.get("url", "")).startswith("https://") and record.date_ok(run.get("fetched"), now)):
            errs.append(f"{where}: a no-hits result needs the URL that was fetched and the date")
        for h in run.get("hits", []):
            hid = h.get("id") or "?"
            if hid == "?":
                errs.append(f"{where}: every hit needs an id")
            seen.append(hid)
            if not h.get("mark"):
                errs.append(f"{hid}: hit needs the mark as written")
            if h.get("status") not in HIT_STATUS:
                errs.append(f"{hid}: status must be one of {', '.join(sorted(HIT_STATUS))}")
            if h.get("origin") == "fetched":
                if not (str(h.get("url", "")).startswith("https://") and record.date_ok(h.get("fetched"), now)):
                    errs.append(f"{hid}: a fetched hit needs an https URL and the date fetched")
            elif h.get("origin") == "memory":
                if h.get("url") or h.get("fetched"):
                    errs.append(f"{hid}: a hit from memory has no URL or fetch date. Fetch it, or leave it UNVERIFIED")
            else:
                errs.append(f"{hid}: origin must be fetched or memory")
    errs += [f"{i}: duplicate hit ID" for i in sorted({i for i in seen if seen.count(i) > 1})]
    return errs


def operator_for(run, approvals):
    """The name on the approval, not the name the agent wrote in the run."""
    d = digest(run.get("destination"), run.get("query"))
    return next((a.get("operator") or "Not found" for a in approvals if a.get("sha256") == d), "Not found")


def hit_label(h):
    return f"Fetched {h['fetched']}: {h['url']}" if h.get("origin") == "fetched" else "UNVERIFIED (from memory, not fetched)"
