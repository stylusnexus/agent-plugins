#!/usr/bin/env python3
"""Build the counsel brief and the founders summary from one JSON file.

Usage:
    build_docs.py DATA.json OUTDIR [--html]

Writes, into OUTDIR:
    Counsel Brief - Issue Register <date>.docx   landscape Word file, five-column rows
    Founders Summary <date>.docx                 one portrait page
    Founders Summary <date>.html                 only with --html: the same page as self-contained HTML

Both documents come from the same data, so a number or a label never differs between them.
Page-1 counts, the order of rows and the plain-words labels are computed here, not typed.
Standard library only: the .docx files are written directly as zipped XML, so nothing needs
installing. DATA.json fields are described in the skill's "Output" section; a field left out
is written as "None." or "Not found.", never left blank. Prints one warning per field filled in.
"""
import json
import sys
import zipfile
from datetime import date
from html import escape as hesc
from pathlib import Path
from xml.sax.saxutils import escape as xesc

LABELS = ("SEEN LIVE", "DEPLOYED, NOT EXERCISED", "CODE SHOWS", "REPORTED", "NOT LIVE", "NOT FOUND")
PLANS = ("ASK TODAY", "IF TIME", "BY EMAIL")
TAGS = ("URGENT", "SOON", "CAN WAIT")
PLAIN_PLAN = {"ASK TODAY": "Ask on the call", "IF TIME": "If time allows", "BY EMAIL": "Send by email"}
PLAIN_LIVE = {"SEEN LIVE": ("Seen live", "someone looked at the real product and saw it, on the date given"),
              "DEPLOYED, NOT EXERCISED": ("Released, not tried", "a release record includes it, but nobody ran it"),
              "CODE SHOWS": ("In the code, not seen live", "the code does it; that says nothing about the live product"),
              "REPORTED": ("Someone says so", "a person told us; we did not test it"),
              "NOT LIVE": ("Not live yet", "we checked and it is not there, or it was closed before release"),
              "NOT FOUND": ("Not found", "we looked and could not find it")}
# fill colors are a tint; every marker also carries a word, so black-and-white prints still read
FILL = {"URGENT": "F4D6D2", "SOON": "FBEBC8", "CAN WAIT": "DDEBDD"}
HEAD_FILL = "1F2A44"
PROV = ("FACT", "OWNER SAYS", "AI RESEARCH", "AI DRAFT")
PROV_FILL = {"FACT": "DCE6F1", "OWNER SAYS": "FFF2CC", "AI RESEARCH": "E4DFEC", "AI DRAFT": "FCE4D6"}
LIVE_TO_PROV = {"SEEN LIVE": "FACT", "DEPLOYED, NOT EXERCISED": "FACT", "CODE SHOWS": "FACT", "NOT LIVE": "FACT", "REPORTED": "OWNER SAYS"}
NOT_ADVICE = "Preparation, not legal advice. Every legal reading is a question for counsel."

warnings = []


def prov_of(item, where, fallback=None):
    """Return one of the four provenance words for a row, or None. Warns when a row has none."""
    s = (item.get("source_type") or "").upper().strip()
    if s in PROV:
        return s
    if s:
        warnings.append("{}: source_type {!r} is not one of {}; left unlabeled".format(where, s, ", ".join(PROV)))
        return None
    if fallback in LIVE_TO_PROV:
        return LIVE_TO_PROV[fallback]
    warnings.append("{}: no source_type (use one of {})".format(where, ", ".join(PROV)))
    return None


def need(d, key, default, where):
    v = d.get(key)
    if v in (None, "", []):
        warnings.append("{}: '{}' missing, wrote {!r}".format(where, key, default))
        return default
    return v


# ---------------------------------------------------------------- XML helpers
def run(text, bold=False, italic=False, strike=False, underline=False, color=None, size=None):
    pr = ""
    if bold:
        pr += "<w:b/>"
    if italic:
        pr += "<w:i/>"
    if strike:
        pr += "<w:strike/>"
    if color:
        pr += '<w:color w:val="{}"/>'.format(color)
    if size:
        pr += '<w:sz w:val="{0}"/><w:szCs w:val="{0}"/>'.format(int(size * 2))
    if underline:
        pr += '<w:u w:val="single"/>'
    return '<w:r>{}<w:t xml:space="preserve">{}</w:t></w:r>'.format("<w:rPr>%s</w:rPr>" % pr if pr else "", xesc(text))


def para(runs, style=None, keep_next=False, space_after=None):
    pr = ""
    if style:
        pr += '<w:pStyle w:val="{}"/>'.format(style)
    if keep_next:
        pr += "<w:keepNext/>"
    if space_after is not None:
        pr += '<w:spacing w:after="{}"/>'.format(space_after)
    return "<w:p>{}{}</w:p>".format("<w:pPr>%s</w:pPr>" % pr if pr else "", runs)


def bullet(text):
    return para(run("• ") + run(text), "ListLine")


def cell(content, width, fill=None, header=False):
    """content: str or list of strings (one paragraph each) or raw runs wrapped in a list of ('raw', xml)."""
    if isinstance(content, (str, tuple)):
        content = [content]
    ps = ""
    for c in content:
        if isinstance(c, tuple):
            ps += para(c[1], "TableText")
        else:
            ps += para(run(c, bold=header, color="FFFFFF" if header else None), "TableText")
    tcpr = '<w:tcW w:w="{}" w:type="dxa"/>'.format(width)
    if fill:
        tcpr += '<w:shd w:val="clear" w:color="auto" w:fill="{}"/>'.format(fill)
    return "<w:tc><w:tcPr>{}</w:tcPr>{}</w:tc>".format(tcpr, ps)


def table(headers, rows, widths, fills=None):
    """rows: list of rows; each cell is str, list of str, or ('raw', runs). fills: optional {(row, col): hex}."""
    fills = fills or {}
    grid = "".join('<w:gridCol w:w="{}"/>'.format(w) for w in widths)
    x = ('<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{}" w:type="dxa"/>'
         '<w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0" w:firstRow="1"/></w:tblPr><w:tblGrid>{}</w:tblGrid>').format(sum(widths), grid)
    x += '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{}</w:tr>'.format(
        "".join(cell(h, w, HEAD_FILL, header=True) for h, w in zip(headers, widths)))
    for i, r in enumerate(rows):
        x += '<w:tr><w:trPr><w:cantSplit/></w:trPr>{}</w:tr>'.format(
            "".join(cell(c, w, fills.get((i, j))) for j, (c, w) in enumerate(zip(r, widths))))
    return x + "</w:tbl>" + para('<w:r><w:rPr><w:sz w:val="8"/><w:szCs w:val="8"/></w:rPr></w:r>', space_after=0)


STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="80" w:line="252" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:spacing w:after="80"/></w:pPr><w:rPr><w:b/><w:color w:val="1F2A44"/><w:sz w:val="44"/><w:szCs w:val="44"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="240" w:after="100"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:color w:val="1F2A44"/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="200" w:after="80"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:color w:val="1F2A44"/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="60"/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:sz w:val="23"/><w:szCs w:val="23"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="TableText"><w:name w:val="Table Text"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="ListLine"><w:name w:val="List Line"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="40"/><w:ind w:left="284" w:hanging="284"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Notice"><w:name w:val="Notice"/><w:basedOn w:val="Normal"/><w:pPr><w:pBdr><w:top w:val="single" w:sz="6" w:space="4" w:color="1F2A44"/><w:left w:val="single" w:sz="6" w:space="4" w:color="1F2A44"/><w:bottom w:val="single" w:sz="6" w:space="4" w:color="1F2A44"/><w:right w:val="single" w:sz="6" w:space="4" w:color="1F2A44"/></w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="EEF1F7"/></w:pPr></w:style>
<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>
<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4" w:space="0" w:color="7F8794"/><w:left w:val="single" w:sz="4" w:space="0" w:color="7F8794"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="7F8794"/><w:right w:val="single" w:sz="4" w:space="0" w:color="7F8794"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="7F8794"/><w:insideV w:val="single" w:sz="4" w:space="0" w:color="7F8794"/></w:tblBorders><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="80" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>
</w:styles>"""


def write_docx(path, body_xml, title, footer, landscape):
    w, h = (15840, 12240) if landscape else (12240, 15840)
    sect = ('<w:sectPr><w:footerReference w:type="default" r:id="rId2"/><w:pgSz w:w="{}" w:h="{}"{}/>'
            '<w:pgMar w:top="720" w:right="720" w:bottom="720" w:left="720" w:header="360" w:footer="360" w:gutter="0"/></w:sectPr>'
            ).format(w, h, ' w:orient="landscape"' if landscape else "")
    ns = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
    doc = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {}><w:body>{}{}</w:body></w:document>'.format(ns, body_xml, sect)
    foot = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {}><w:p><w:pPr><w:jc w:val="center"/></w:pPr>{}'
            '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:t xml:space="preserve">  ·  Page </w:t></w:r>'
            '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
            '<w:r><w:rPr><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>').format(ns, run(footer, size=8))
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{}</dc:title><dc:language>en-US</dc:language></cp:coreProperties>').format(xesc(title))
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
          '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
          '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
    drels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
             '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", doc)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/_rels/document.xml.rels", drels)
        z.writestr("word/footer1.xml", foot)
        z.writestr("docProps/core.xml", core)


# ---------------------------------------------------------------- data
def order_key(q):
    plan = PLANS.index(q.get("plan")) if q.get("plan") in PLANS else len(PLANS)
    tag = TAGS.index(q.get("tag")) if q.get("tag") in TAGS else len(TAGS)
    return plan, tag


def lines(v, default):
    if isinstance(v, str):
        v = [v]
    return [str(x) for x in v] if v else [default]


def counts(data):
    qs = data.get("questions", [])
    return {p: sum(1 for q in qs if q.get("plan") == p) for p in PLANS}


def live_cell(q):
    live = q.get("live") or {}
    label = live.get("label")
    if label not in LABELS:
        warnings.append("{}: live label {!r} is not one of the six; wrote NOT FOUND".format(q.get("id", "?"), label))
        label = "NOT FOUND"
    bits = [live.get("checked") or "no check date", live.get("source") or "no source"]
    out = [("raw", run(label, bold=True)), " | ".join(bits)]
    if live.get("text"):
        out.append(live["text"])
    return out


def issues_cell(q):
    iss = q.get("issues") or []
    if not iss:
        return "None."
    out = []
    for i in iss:
        if isinstance(i, dict):
            s = "#{} {}".format(i.get("n", "?"), i.get("state", "?"))
            if i.get("note"):
                s += " (" + i["note"] + ")"
            out.append(s)
        else:
            out.append(str(i))
    return out


def question_cell(q):
    pv = prov_of(q, q.get("id", "?"), (q.get("live") or {}).get("label"))
    head = " | ".join(x for x in (q.get("id", "Q?"), q.get("tag"), q.get("plan"), "[{}]".format(pv) if pv else None) if x)
    return [("raw", run(head, bold=True)), ("raw", run(need(q, "question", "Not found.", q.get("id", "?")), bold=True))]


# ---------------------------------------------------------------- counsel brief
def build_brief(data, out):
    d = data.get("prepared") or date.today().isoformat()
    biz = need(data, "business", "Not found.", "data")
    qs = sorted(data.get("questions", []), key=order_key)
    c = counts(data)
    top = [q for q in qs if q.get("plan") == "ASK TODAY"]
    nv = data.get("not_verified") or {}
    b = para(run("COUNSEL BRIEF - Issue Register"), "Title")
    co = data.get("counsel") or {}
    consult = data.get("consult") or co.get("meeting") or "date not given"
    b += para(run("{}   Consult: {}   Prepared: {}".format(biz, consult, d), bold=True))
    b += para(run("CONFIDENTIAL. For the lawyer and the founders only. " + NOT_ADVICE, italic=True))
    b += para(run("Sells into: {}.".format(data.get("jurisdictions") or "jurisdiction not given")))
    if co:
        for label, key in (("Lawyer", "lawyer"), ("Meeting", "meeting"), ("Matter", "matter"), ("Owners want", "outcome")):
            v = co.get(key) or "Not found."
            b += para(run(label + ": ", bold=True) + run("; ".join(v) if isinstance(v, list) else str(v)), space_after=20)
    b += para(run("Read first"), "Heading2")
    b += para(run("1. Top questions (ASK TODAY: {})".format(len(top))), "Heading3")
    for q in top[:7]:
        b += bullet("{}  {}".format(q.get("id", "Q?"), q.get("question", "Not found.")))
    if len(top) > 7:
        b += bullet("{} more ASK TODAY rows are in the register.".format(len(top) - 7))
    if not top:
        b += bullet("None marked ASK TODAY.")
    ch = data.get("changed") or []
    b += para(run("2. Changed since the old documents ({}; see Stale statements)".format(len(ch))), "Heading3")
    for x in ch[:6]:
        b += bullet("{}  {}".format(x.get("id", "R?"), x.get("text", "")))
    if not ch:
        b += bullet("None.")
    b += para(run("3. Could not verify"), "Heading3")
    b += bullet("NOT FOUND: {} cell(s)".format(nv.get("not_found", 0)))
    b += bullet("REPORTED only (not tested by us): {} cell(s)".format(nv.get("reported", 0)))
    b += bullet("Checks not run: {}. See the next section.".format(nv.get("checks_not_run", "see block")))
    b += para(run("Consult agenda: ASK TODAY {} | IF TIME {} | BY EMAIL {}. Priority tags are the assistant's sorting, not legal advice; change them freely.".format(c["ASK TODAY"], c["IF TIME"], c["BY EMAIL"]), bold=True))
    b += para(run("Checks that ran and did not run"), "Heading2")
    for ln in lines(data.get("checks_block"), "Not found."):
        b += para(run(ln))
    b += para(run("Register by topic"), "Heading2")
    topics = []
    for q in qs:
        t = q.get("topic") or "Other"
        if t not in topics:
            topics.append(t)
    heads = ["Question", "Open sub-questions", "Decisions we made (who, when)", "Live or not live", "Issues and status"]
    widths = [2400, 2800, 2800, 2800, 2800]
    for t in topics:
        rows, fills = [], {}
        for q in (x for x in qs if (x.get("topic") or "Other") == t):
            if q.get("tag") in FILL:
                fills[(len(rows), 0)] = FILL[q["tag"]]
            pv = prov_of(q, q.get("id", "?"), (q.get("live") or {}).get("label"))
            if pv:
                fills[(len(rows), 3)] = PROV_FILL[pv]
            rows.append([question_cell(q), lines(q.get("sub_questions"), "None."), lines(q.get("decisions"), "None recorded."),
                         live_cell(q), issues_cell(q)])
        b += para(run(t), "Heading3") + table(heads, rows, widths, fills)
    cov = data.get("coverage") or {}
    b += para(run("Coverage of the standard topics"), "Heading2")
    b += table(["State", "Topics"], [
        ["Raised in your documents", ", ".join(cov.get("raised", [])) or "None."],
        ["Checked free (a script result)", ", ".join(cov.get("checked", [])) or "None."],
        ["Not raised in your documents (new rows for counsel)", ", ".join(cov.get("not_raised", [])) or "None."]], [4200, 10200])
    rl = data.get("redline") or []
    b += para(run("Stale statements (redline)"), "Heading2")
    b += para(run("Old wording is struck through, new wording is underlined. Counsel marks Accept or Reject in the last column."))
    rows = []
    for r in rl:
        rows.append([r.get("id", "R?"), r.get("where", "Not found."),
                     ("raw", run("OLD: ", bold=True) + run(r.get("old", ""), strike=True, color="8A1C14")),
                     ("raw", run("NEW: ", bold=True) + run(r.get("new", ""), underline=True, color="0B5D2A")),
                     "{}{} ({})".format("[{}] ".format(rp) if (rp := prov_of(r, r.get("id", "R?"))) else "", r.get("source", "no source"), r.get("date", "no date")), "Accept / Reject"])
    if rows:
        b += table(["ID", "Where", "Old wording", "New wording", "Source and date", "Counsel"], rows, [700, 2000, 4300, 4300, 2300, 1100])
    else:
        b += para(run("None found."))
    snap = data.get("snapshot") or []
    if snap:
        b += para(run("Live snapshot"), "Heading2")
        b += table(["Item", "Live today?", "Detail"], [[s.get("item", ""), s.get("live", "NOT FOUND"), s.get("detail", "")] for s in snap], [3200, 2600, 8600])
    b += para(run("Not found or not verified"), "Heading2")
    for ln in lines(data.get("not_found_list"), "None."):
        b += bullet(ln)
    safe = "Counsel Brief - Issue Register {}.docx".format(d)
    write_docx(Path(out) / safe, b, "Counsel Brief - " + biz, "{} counsel brief, {}. AI-assisted preparation, not legal advice.".format(biz, d), True)
    return safe


# ---------------------------------------------------------------- founders summary
def founders_parts(data):
    f = data.get("founders") or {}
    nxt = f.get("do_next") or []
    dec = f.get("decisions") or []
    off = f.get("looks_off") or []
    return nxt[:5], dec[:5], off[:5]


def item_text(x):
    if isinstance(x, dict):
        t = x.get("text", "")
        who = " ({}{})".format(x.get("who", ""), ", by " + x["by"] if x.get("by") else "") if x.get("who") or x.get("by") else ""
        return t + who
    return str(x)


def build_founders(data, out, html_page=False):
    d = data.get("prepared") or date.today().isoformat()
    biz = need(data, "business", "Not found.", "data")
    nxt, dec, off = founders_parts(data)
    c = counts(data)
    consult = data.get("consult") or (data.get("counsel") or {}).get("meeting") or "date not given"
    b = para(run("FOUNDERS SUMMARY - {}".format(biz)), "Title")
    b += para(run("Prepared {}. Private, for the owners only. This helps you get ready for your lawyer. It is not legal advice.".format(d), italic=True))
    b += para(run("What this is"), "Heading2")
    b += para(run("The same facts your lawyer gets, in plain words. Meeting: {}. To ask on the call: {}. If time allows: {}. To send by email: {}.".format(
        consult, c["ASK TODAY"], c["IF TIME"], c["BY EMAIL"])))
    bring = (data.get("counsel") or {}).get("bring") or []
    for title, items in (("Do this next", nxt), ("Decisions only you can make", dec), ("What looks off", off), ("Bring to the meeting", bring)):
        b += para(run(title), "Heading2")
        if items:
            for i, x in enumerate(items, 1):
                b += para(run("{}. ".format(i) if title == "Do this next" else "• ") + run(item_text(x)), "ListLine")
        else:
            b += para(run("None."))
    b += para(run("Words used here"), "Heading2")
    for k in PLANS:
        b += bullet("{} = {}".format(PLAIN_PLAN[k], {"ASK TODAY": "the lawyer should see it first", "IF TIME": "after the first group", "BY EMAIL": "can wait for a written answer"}[k]))
    for k, (v, m) in PLAIN_LIVE.items():
        b += bullet("{} = {}".format(v, m))
    docx = "Founders Summary {}.docx".format(d)
    write_docx(Path(out) / docx, b, "Founders Summary - " + biz, "{} founders summary, {}. Not legal advice.".format(biz, d), False)
    if not html_page:
        return docx, None
    html = ["<!DOCTYPE html><html lang=\"en-US\"><head><meta charset=\"utf-8\"><title>Founders Summary - {}</title>".format(hesc(biz)),
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><style>",
            "@page{size:letter;margin:0.5in}body{font:12pt/1.4 Calibri,Arial,sans-serif;color:#1a1a1a;max-width:7.5in;margin:0 auto;padding:12px}",
            "h1{font-size:20pt;color:#1F2A44;margin:0 0 4px}h2{font-size:13pt;color:#1F2A44;margin:14px 0 4px;border-bottom:1px solid #7F8794}",
            "p,li{margin:2px 0}.note{background:#EEF1F7;border:1px solid #1F2A44;padding:6px 8px}ol,ul{padding-left:20px;margin:2px 0}",
            "@media print{body{padding:0}}</style></head><body>",
            "<h1>Founders Summary - {}</h1>".format(hesc(biz)),
            "<p class=\"note\">Prepared {}. Private, for the owners only. This helps you get ready for your lawyer. It is not legal advice.</p>".format(hesc(d)),
            "<h2>What this is</h2><p>The same facts your lawyer gets, in plain words. Meeting: {}. To ask on the call: {}. If time allows: {}. To send by email: {}.</p>".format(
                hesc(str(consult)), c["ASK TODAY"], c["IF TIME"], c["BY EMAIL"])]
    bring = (data.get("counsel") or {}).get("bring") or []
    for title, items, tag in (("Do this next", nxt, "ol"), ("Decisions only you can make", dec, "ul"), ("What looks off", off, "ul"), ("Bring to the meeting", bring, "ul")):
        html.append("<h2>{}</h2>".format(title))
        html.append("<{0}>{1}</{0}>".format(tag, "".join("<li>{}</li>".format(hesc(item_text(x))) for x in items)) if items else "<p>None.</p>")
    html.append("<h2>Words used here</h2><ul>" + "".join("<li><b>{}</b> = {}</li>".format(hesc(PLAIN_PLAN[k]), hesc(m)) for k, m in (
        ("ASK TODAY", "the lawyer should see it first"), ("IF TIME", "after the first group"), ("BY EMAIL", "can wait for a written answer"))) +
        "".join("<li><b>{}</b> = {}</li>".format(hesc(v), hesc(m)) for v, m in PLAIN_LIVE.values()) + "</ul></body></html>")
    hname = "Founders Summary {}.html".format(d)
    (Path(out) / hname).write_text("\n".join(html), encoding="utf-8")
    return docx, hname


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    html_page = "--html" in argv
    argv = [a for a in argv if a != "--html"]
    if len(argv) != 2:
        print(__doc__)
        return 2
    data = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    out = Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    made = [build_brief(data, out)] + [m for m in build_founders(data, out, html_page) if m]
    for m in made:
        print("wrote", out / m)
    for w in dict.fromkeys(warnings):
        print("WARNING:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
