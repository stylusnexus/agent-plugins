"""Minimal offline Word writer (standard library only)."""
import io, re, zipfile
from xml.sax.saxutils import escape

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
TYPES = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         '<Default Extension="xml" ContentType="application/xml"/>'
         '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
RELS = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')


def _p(value, size=20, bold=False):
    clean = re.sub("[^\t\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", "", str(value))
    b = "<w:b/>" if bold else ""
    return (f'<w:p><w:pPr><w:spacing w:after="80"/></w:pPr><w:r><w:rPr>{b}<w:sz w:val="{size}"/></w:rPr>'
            f'<w:t xml:space="preserve">{escape(clean)}</w:t></w:r></w:p>')


def _table(rows):
    border = "".join(f'<w:{s} w:val="single" w:sz="4"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
    width = 10080 // len(rows[0])
    body = "".join("<w:tr>" + "".join(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/></w:tcPr>{_p(c, 16, i == 0)}</w:tc>' for c in r) + "</w:tr>"
                   for i, r in enumerate(rows))
    grid = f'<w:gridCol w:w="{width}"/>' * len(rows[0])
    return f'<w:tbl><w:tblPr><w:tblW w:w="10080" w:type="dxa"/><w:tblBorders>{border}</w:tblBorders></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{body}</w:tbl>' + _p("")


def write(path, blocks):
    """blocks: ('title'|'h'|'p', text) or ('table', rows). Fails if path exists."""
    style = {"title": (32, True), "h": (24, True), "p": (20, False)}
    body = "".join(_table(v) if k == "table" else _p(v, *style[k]) for k, v in blocks)
    page = '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/></w:sectPr>'
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", f'<?xml version="1.0" encoding="UTF-8"?><w:document {NS}><w:body>{body}{page}</w:body></w:document>')
    with open(path, "xb") as out:
        out.write(data.getvalue())
