#!/usr/bin/env python3
"""Render and check resumes and cover letters. Python 3.11+, standard library only.

    python3 resume_tool.py render SOURCE.toml [--out FILE.docx] [--pdf]
    python3 resume_tool.py check FILE [--source SOURCE.toml] [--inventory INVENTORY.toml]
                                      [--requirements REQUIREMENTS.toml]
                                      [--kind resume|letter] [--pages N] [--locale en-US] [--json]
    python3 resume_tool.py text FILE

render  Writes a single-column DOCX from a resume or letter source, and a PDF
        through LibreOffice with --pdf.
check   Reports PASS/WARN/FAIL/SKIP per check; exits 1 on any FAIL. FILE is a
        .docx, .pdf, .txt, .md, or a source .toml. With --source and a rendered
        file it runs the round trip; with an inventory, the claims checks; with
        requirements, the coverage report.
text    Prints the text a parser extracts from FILE: what an ATS stores.

PDF extraction uses pdftotext (poppler-utils) or PyMuPDF when present. A check
whose tool is missing reports SKIP; nothing missing passes silently.
File formats: ../references/formats.md.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import tomllib
import unicodedata
import zipfile
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as _xml_escape

LEVELS = ("FAIL", "WARN", "SKIP", "PASS")
FACT_STATUSES = {"confirmed", "approximate", "unverified"}
REQ_STATUSES = {"supported", "adjacent", "gap"}
REQ_KINDS = {"must", "nice"}
MAX_BYTES = 2_500_000


@dataclass
class Finding:
    level: str
    check: str
    message: str


@dataclass
class Block:
    kind: str  # name contact heading entry bullet line text date recipient salutation paragraph closing signature
    text: str
    where: str
    facts: list[str] = field(default_factory=list)
    entry: dict | None = None
    section: str = ""


# ---------------------------------------------------------------- text helpers


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", text).strip().casefold()


TOKEN_RE = re.compile(r"[0-9a-z]+[+#]*")


def tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(norm(text))


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’+#.%$-]*", text)


def quote(text: str, limit: int = 70) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return f'"{text[: limit - 1]}…"' if len(text) > limit else f'"{text}"'


def plural(n: int, word: str) -> str:
    if n == 1:
        return f"{n} {word}"
    return f"{n} {word}es" if word.endswith(("s", "x", "sh", "ch")) else f"{n} {word}s"


# ---------------------------------------------------------------- dates

MON = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|"
    r"Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?"
)
DATE = rf"(?:{MON}\s+(?:19|20)\d{{2}}|(?:0?[1-9]|1[0-2])/(?:19|20)\d{{2}}|(?:19|20)\d{{2}})"
RANGE_RE = re.compile(
    rf"(?P<start>{DATE})\s*(?:–|—|-|to)\s*(?P<end>{DATE}|Present|Current|Now|Ongoing)", re.I
)
SINGLE_DATE_RE = re.compile(DATE, re.I)
SEASON_RE = re.compile(r"\b(?:Spring|Summer|Fall|Autumn|Winter)\s+(?:19|20)\d{2}\b", re.I)
SHORT_YEAR_RE = re.compile(r"(?<![\w'’])['’]\d{2}\b")
MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def parse_date(text: str) -> tuple[int, int | None] | None:
    """(year, month or None) from 'Jun 2022', 'June 2022', '06/2022', '2022', or '2022-06'."""
    text = text.strip().rstrip(".")
    if m := re.fullmatch(r"((?:19|20)\d{2})(?:-(\d{1,2}))?", text):
        return int(m[1]), int(m[2]) if m[2] else None
    if m := re.fullmatch(r"(\d{1,2})/((?:19|20)\d{2})", text):
        return int(m[2]), int(m[1])
    if m := re.fullmatch(r"([A-Za-z]+)\.?\s+((?:19|20)\d{2})", text):
        month = MONTHS.get(m[1][:3].casefold())
        return (int(m[2]), month) if month else None
    return None


FULL_MONTHS = {
    "january", "february", "march", "april", "june", "july",
    "august", "september", "october", "november", "december",
}


def date_format(text: str) -> str | None:
    """The style a date is written in; None for 'May YYYY', which fits both month styles."""
    text = text.strip()
    if re.fullmatch(r"(?:19|20)\d{2}", text):
        return "YYYY"
    if "/" in text:
        return "MM/YYYY"
    name = text.split()[0].rstrip(".").casefold()
    if name == "may":
        return None
    return "Month YYYY" if name in FULL_MONTHS else "Mon YYYY"


def is_present(text: str) -> bool:
    return text.strip().casefold() in {"present", "current", "now", "ongoing"}


# ---------------------------------------------------------------- TOML sources


def load_toml(path: Path) -> dict:
    try:
        with open(path, "rb") as fh:
            return tomllib.load(fh)
    except FileNotFoundError:
        raise SystemExit(f"{path}: not found")
    except tomllib.TOMLDecodeError as exc:
        raise SystemExit(f"{path}: invalid TOML: {exc}")


def _item(value, where: str) -> tuple[str, list[str]]:
    if isinstance(value, str):
        return value, []
    if isinstance(value, dict) and isinstance(value.get("text"), str):
        return value["text"], [str(f) for f in value.get("facts", [])]
    raise SystemExit(f"{where}: expected a string or {{ text = \"...\", facts = [...] }}, got {value!r}")


def entry_label(entry: dict, index: int) -> str:
    return str(entry.get("org") or entry.get("title") or f"entry {index}")


def source_blocks(src: dict) -> list[Block]:
    """Every piece of text in a source, in render order."""
    kind = src.get("meta", {}).get("kind", "resume")
    inline = inline_dates(src.get("meta", {}))
    blocks: list[Block] = []
    contact = src.get("contact", {})
    if contact.get("name"):
        blocks.append(Block("name", str(contact["name"]), "contact › name"))
    if contact.get("items"):
        blocks.append(Block("contact", " | ".join(map(str, contact["items"])), "contact › items"))
    if kind == "letter":
        letter = src.get("letter", {})
        if letter.get("date"):
            blocks.append(Block("date", str(letter["date"]), "letter › date"))
        for i, line in enumerate(letter.get("recipient", []), 1):
            blocks.append(Block("recipient", str(line), f"letter › recipient {i}"))
        if letter.get("salutation"):
            blocks.append(Block("salutation", str(letter["salutation"]), "letter › salutation"))
        for i, para in enumerate(letter.get("paragraphs", []), 1):
            text, facts = _item(para, f"letter › paragraph {i}")
            blocks.append(Block("paragraph", text, f"letter › paragraph {i}", facts))
        if letter.get("closing"):
            blocks.append(Block("closing", str(letter["closing"]), "letter › closing"))
        if contact.get("name"):
            blocks.append(Block("signature", str(contact["name"]), "letter › signature"))
        return blocks
    for section in src.get("sections", []):
        heading = str(section.get("heading", ""))
        blocks.append(Block("heading", heading, heading, section=heading))
        if section.get("text"):
            blocks.append(
                Block("text", str(section["text"]), f"{heading} › text", [str(f) for f in section.get("facts", [])], section=heading)
            )
        for e_index, entry in enumerate(section.get("entries", []), 1):
            label = entry_label(entry, e_index)
            header = " ".join(line_text(left, right, inline) for left, right in entry_lines(entry, inline))
            blocks.append(Block("entry", header, f"{heading} › {label}", entry=entry, section=heading))
            for b_index, bullet in enumerate(entry.get("bullets", []), 1):
                where = f"{heading} › {label} › bullet {b_index}"
                text, facts = _item(bullet, where)
                blocks.append(Block("bullet", text, where, facts, entry=entry, section=heading))
        for l_index, line in enumerate(section.get("lines", []), 1):
            where = f"{heading} › line {l_index}"
            text, facts = _item(line, where)
            blocks.append(Block("line", text, where, facts, section=heading))
    return blocks


INLINE_SEP = "  |  "


def inline_dates(meta: dict) -> bool:
    """meta.dates: 'inline' (default) puts dates after the title; 'right' right-aligns them with a tab.

    Inline is the default because poppler's reading order moves right-aligned text that
    sits above short lines (an Education entry above Skills) to the end of the page.
    """
    mode = str(meta.get("dates", "inline")).casefold()
    if mode not in {"inline", "right"}:
        raise SystemExit(f"meta.dates must be 'inline' or 'right', got {mode!r}")
    return mode == "inline"


def entry_lines(entry: dict, inline: bool = True) -> list[tuple[str, str]]:
    """The one or two (left, right) header lines an entry renders as; right is dates or location."""
    org, title = str(entry.get("org", "")), str(entry.get("title", ""))
    location, dates = str(entry.get("location", "")), str(entry.get("dates", ""))
    at = f", {location}" if location else ""
    if org and title:
        return [(org + at, ""), (title, dates)] if inline else [(org, location), (title, dates)]
    return [((org or title) + at, dates)]


def line_text(left: str, right: str, inline: bool) -> str:
    if not right:
        return left
    return f"{left}{INLINE_SEP}{right}" if inline else f"{left}\t{right}"


def source_text(blocks: list[Block], inline: bool = True) -> str:
    lines = []
    for b in blocks:
        if b.kind == "bullet":
            lines.append("• " + b.text)
        elif b.kind == "entry" and b.entry is not None:
            lines.extend(line_text(left, right, inline) for left, right in entry_lines(b.entry, inline))
        else:
            lines.append(b.text)
    return "\n".join(lines)


# ---------------------------------------------------------------- DOCX writer

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
PAPER = {"letter": (12240, 15840), "a4": (11906, 16838)}  # twips
_BAD_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def esc(text: str) -> str:
    return _xml_escape(_BAD_XML.sub("", text), {'"': "&quot;"})


class Docx:
    def __init__(self, meta: dict, title: str, author: str):
        self.font = str(meta.get("font", "Arial"))
        self.size = float(meta.get("font_size", 10.5))
        self.lang = str(meta.get("locale", "en-US"))
        paper = str(meta.get("paper", "letter")).casefold()
        if paper not in PAPER:
            raise SystemExit(f"meta.paper must be 'letter' or 'a4', got {paper!r}")
        self.page_w, self.page_h = PAPER[paper]
        self.margin = round(float(meta.get("margins_in", 0.75)) * 1440)
        self.text_width = self.page_w - 2 * self.margin
        self.title, self.author = title, author
        self.body: list[str] = []
        self.links: list[str] = []

    def run(self, text: str, bold=False, italic=False, size: float | None = None, link=False) -> str:
        props = '<w:rStyle w:val="Hyperlink"/>' if link else ""
        props += ("<w:b/><w:bCs/>" if bold else "") + ("<w:i/><w:iCs/>" if italic else "")
        if size:
            half = round(size * 2)
            props += f'<w:sz w:val="{half}"/><w:szCs w:val="{half}"/>'
        rpr = f"<w:rPr>{props}</w:rPr>" if props else ""
        return f'<w:r>{rpr}<w:t xml:space="preserve">{esc(text)}</w:t></w:r>'

    @staticmethod
    def tab() -> str:
        return "<w:r><w:tab/></w:r>"

    def hyperlink(self, text: str, url: str) -> str:
        self.links.append(url)
        return f'<w:hyperlink r:id="rIdL{len(self.links)}">{self.run(text, link=True)}</w:hyperlink>'

    def para(self, content: str, *, style=None, bullet=False, align=None, right_tab=False, before=0, after=0, keep_next=False):
        ppr = f'<w:pStyle w:val="{style}"/>' if style else ""
        ppr += "<w:keepNext/>" if keep_next else ""
        ppr += '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' if bullet else ""
        ppr += f'<w:tabs><w:tab w:val="right" w:pos="{self.text_width}"/></w:tabs>' if right_tab else ""
        ppr += f'<w:spacing w:before="{before}" w:after="{after}"/>'
        ppr += '<w:ind w:left="360" w:hanging="216"/>' if bullet else ""
        ppr += f'<w:jc w:val="{align}"/>' if align else ""
        self.body.append(f"<w:p><w:pPr>{ppr}</w:pPr>{content}</w:p>")

    def contact_run(self, item: str) -> str:
        item = str(item)
        if re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", item):
            return self.hyperlink(item, f"mailto:{item}")
        if re.match(r"(?:https?://|www\.)", item) or re.fullmatch(
            r"[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|io|dev|me|app|ai|co|edu|page|site|xyz)(?:/\S*)?", item, re.I
        ):
            url = item if item.startswith("http") else f"https://{item}"
            return self.hyperlink(item, url)
        return self.run(item)

    def header(self, contact: dict):
        name = str(contact.get("name", ""))
        if name:
            self.para(self.run(name, bold=True, size=self.size + 7), align="center", after=40)
        items = [str(i) for i in contact.get("items", [])]
        if items:
            sep = self.run("  |  ")
            self.para(sep.join(self.contact_run(i) for i in items), align="center", after=120)

    def styles_xml(self) -> str:
        half = round(self.size * 2)
        head = round((self.size + 1.5) * 2)
        f = esc(self.font)
        return (
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:styles xmlns:w="{W_NS}">'
            f'<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:eastAsia="{f}" w:cs="{f}"/>'
            f'<w:sz w:val="{half}"/><w:szCs w:val="{half}"/><w:lang w:val="{esc(self.lang)}"/></w:rPr></w:rPrDefault>'
            '<w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
            '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>'
            '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/>'
            '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/></w:pBdr>'
            '<w:spacing w:before="180" w:after="60"/><w:outlineLvl w:val="0"/></w:pPr>'
            f'<w:rPr><w:b/><w:bCs/><w:sz w:val="{head}"/><w:szCs w:val="{head}"/></w:rPr></w:style>'
            '<w:style w:type="paragraph" w:styleId="ListBullet"><w:name w:val="List Bullet"/><w:basedOn w:val="Normal"/></w:style>'
            '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
            '<w:rPr><w:color w:val="000000"/></w:rPr></w:style></w:styles>'
        )

    def numbering_xml(self) -> str:
        f = esc(self.font)
        return (
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:numbering xmlns:w="{W_NS}">'
            '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/>'
            '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
            '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="216"/></w:pPr>'
            f'<w:rPr><w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:hint="default"/></w:rPr></w:lvl></w:abstractNum>'
            '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'
        )

    def save(self, path: Path):
        m = self.margin
        document = (
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>{"".join(self.body)}'
            f'<w:sectPr><w:pgSz w:w="{self.page_w}" w:h="{self.page_h}"/>'
            f'<w:pgMar w:top="{m}" w:right="{m}" w:bottom="{m}" w:left="{m}" w:header="720" w:footer="720" w:gutter="0"/>'
            "</w:sectPr></w:body></w:document>"
        )
        link_rels = "".join(
            f'<Relationship Id="rIdL{i}" Type="{R_NS}/hyperlink" Target="{esc(url)}" TargetMode="External"/>'
            for i, url in enumerate(self.links, 1)
        )
        parts = {
            "[Content_Types].xml": (
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                '<Default Extension="xml" ContentType="application/xml"/>'
                '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
                '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                "</Types>"
            ),
            "_rels/.rels": (
                f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="{REL_NS}">'
                f'<Relationship Id="rId1" Type="{R_NS}/officeDocument" Target="word/document.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                "</Relationships>"
            ),
            "docProps/core.xml": (
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/">'
                f"<dc:title>{esc(self.title)}</dc:title><dc:creator>{esc(self.author)}</dc:creator></cp:coreProperties>"
            ),
            "word/_rels/document.xml.rels": (
                f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="{REL_NS}">'
                f'<Relationship Id="rId1" Type="{R_NS}/styles" Target="styles.xml"/>'
                f'<Relationship Id="rId2" Type="{R_NS}/numbering" Target="numbering.xml"/>{link_rels}</Relationships>'
            ),
            "word/document.xml": document,
            "word/styles.xml": self.styles_xml(),
            "word/numbering.xml": self.numbering_xml(),
        }
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
            for name, data in parts.items():
                info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, data.encode("utf-8"))


def render_resume(src: dict, doc: Docx):
    inline = inline_dates(src.get("meta", {}))
    doc.header(src.get("contact", {}))
    for s_index, section in enumerate(src.get("sections", []), 1):
        heading = str(section.get("heading", "")).strip()
        if not heading:
            raise SystemExit(f"section {s_index} has no heading")
        doc.para(doc.run(heading.upper()), style="Heading1", keep_next=True, before=180, after=60)
        if section.get("text"):
            doc.para(doc.run(str(section["text"])), after=40)
        for e_index, entry in enumerate(section.get("entries", []), 1):
            lines = entry_lines(entry, inline)
            for i, (left, right) in enumerate(lines):
                first, last = i == 0, i == len(lines) - 1
                content = doc.run(left, bold=first, italic=not first)
                if right:
                    content += doc.run(INLINE_SEP + right) if inline else doc.tab() + doc.run(right)
                doc.para(
                    content,
                    right_tab=bool(right) and not inline,
                    keep_next=True,
                    before=100 if first and e_index > 1 else (40 if first else 0),
                    after=20 if last else 0,
                )
            for b_index, bullet in enumerate(entry.get("bullets", []), 1):
                text, _ = _item(bullet, f"{heading} › {entry_label(entry, e_index)} › bullet {b_index}")
                doc.para(doc.run(text), style="ListBullet", bullet=True, after=20)
        for l_index, line in enumerate(section.get("lines", []), 1):
            text, _ = _item(line, f"{heading} › line {l_index}")
            label, sep, rest = text.partition(":")
            if sep and 0 < len(label) <= 40:
                doc.para(doc.run(label + ":", bold=True) + doc.run(rest), after=20)
            else:
                doc.para(doc.run(text), after=20)


def render_letter(src: dict, doc: Docx):
    contact = src.get("contact", {})
    doc.header(contact)
    letter = src.get("letter", {})
    if letter.get("date"):
        doc.para(doc.run(str(letter["date"])), before=240, after=240)
    recipient = [str(r) for r in letter.get("recipient", [])]
    for i, line in enumerate(recipient):
        doc.para(doc.run(line), after=240 if i == len(recipient) - 1 else 0)
    if letter.get("salutation"):
        doc.para(doc.run(str(letter["salutation"])), after=160)
    for i, para in enumerate(letter.get("paragraphs", []), 1):
        text, _ = _item(para, f"letter › paragraph {i}")
        doc.para(doc.run(text), after=160)
    if letter.get("closing"):
        doc.para(doc.run(str(letter["closing"])), before=80, after=480)
    if contact.get("name"):
        doc.para(doc.run(str(contact["name"])))


def default_out(src: dict, src_path: Path) -> Path:
    name = str(src.get("contact", {}).get("name", "")).strip()
    kind = src.get("meta", {}).get("kind", "resume")
    stem = "-".join(re.sub(r"[^\w-]", "", part) for part in name.split()) or src_path.stem
    suffix = "Cover-Letter" if kind == "letter" else "Resume"
    return src_path.with_name(f"{stem}-{suffix}.docx")


def to_pdf(docx: Path) -> Path:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise SystemExit(f"Wrote {docx}. A PDF needs LibreOffice (soffice) on PATH; export it from Word instead.")
    with tempfile.TemporaryDirectory() as profile:
        proc = subprocess.run(
            [soffice, f"-env:UserInstallation={Path(profile).as_uri()}", "--headless",
             "--convert-to", "pdf", "--outdir", str(docx.parent), str(docx)],
            capture_output=True, text=True, timeout=240,
        )
    pdf = docx.with_suffix(".pdf")
    if not pdf.exists():
        raise SystemExit(f"LibreOffice did not write {pdf}: {(proc.stderr or proc.stdout).strip()}")
    return pdf


def cmd_render(args) -> int:
    src_path = Path(args.source)
    src = load_toml(src_path)
    meta = src.get("meta", {})
    kind = meta.get("kind", "resume")
    if kind not in {"resume", "letter"}:
        raise SystemExit(f"meta.kind must be 'resume' or 'letter', got {kind!r}")
    name = str(src.get("contact", {}).get("name", ""))
    doc = Docx(meta, title=f"{name} {'Cover Letter' if kind == 'letter' else 'Resume'}".strip(), author=name)
    (render_letter if kind == "letter" else render_resume)(src, doc)
    out = Path(args.out) if args.out else default_out(src, src_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    print(f"wrote {out}")
    if args.pdf:
        print(f"wrote {to_pdf(out)}")
    return 0


# ---------------------------------------------------------------- extraction

W = f"{{{W_NS}}}"


@dataclass
class Extracted:
    text: str | None
    pages: int | None = None
    exact_lines: bool = False  # one paragraph per line (DOCX, sources)
    findings: list[Finding] = field(default_factory=list)


def _docx_paragraph_text(p: ET.Element) -> str:
    out: list[str] = []

    def walk(node: ET.Element):
        for child in node:
            if child.tag in (W + "p", W + "pPr"):
                continue  # nested paragraphs (text boxes) are visited on their own; pPr holds tab stops
            if child.tag == W + "t":
                out.append(child.text or "")
            elif child.tag == W + "tab":
                out.append("\t")
            elif child.tag in (W + "br", W + "cr"):
                out.append("\n")
            walk(child)

    walk(p)
    return "".join(out)


def _docx_text(xml: bytes) -> list[str]:
    if b"<!DOCTYPE" in xml or b"<!ENTITY" in xml:
        raise ValueError("declares a DTD or entities, which Word never writes")
    root = ET.fromstring(xml)
    lines = []
    for p in root.iter(W + "p"):
        text = _docx_paragraph_text(p)
        if p.find(f"{W}pPr/{W}numPr") is not None and text.strip():
            text = "• " + text
        lines.append(text)
    return lines


def extract_docx(path: Path) -> Extracted:
    findings: list[Finding] = []
    try:
        zf = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        return Extracted(None, findings=[Finding("FAIL", "file", f"{path.name} is not a valid .docx (zip) file")])
    with zf:
        names = zf.namelist()
        if "word/document.xml" not in names:
            return Extracted(None, findings=[Finding("FAIL", "file", "no word/document.xml: not a Word document")])
        raw = zf.read("word/document.xml")
        try:
            body_lines = _docx_text(raw)
            hf_text = {
                n: "\n".join(_docx_text(zf.read(n))).strip()
                for n in names
                if re.fullmatch(r"word/(header|footer)\d*\.xml", n)
            }
        except (ValueError, ET.ParseError) as exc:
            return Extracted(None, findings=[Finding("FAIL", "file", f"cannot parse the Word XML: {exc}")])
        xml = raw.decode("utf-8", "replace")
    body = "\n".join(body_lines)
    layout = []
    if n := xml.count("<w:tbl>") + xml.count("<w:tbl "):
        layout.append(Finding("WARN", "layout", f"{plural(n, 'table')}: parsers can read cells out of order; use tab stops for dates"))
    boxes = re.findall(r"<w:txbxContent>(.*?)</w:txbxContent>", xml, re.S)
    if boxes:
        chars = sum(len(re.sub(r"<[^>]+>", "", b)) for b in boxes)
        level = "FAIL" if chars >= 50 else "WARN"
        layout.append(Finding(level, "layout", f"{plural(len(boxes), 'text box')} holding {chars} characters: many parsers skip text boxes"))
    if n := len(re.findall(r"<w:(?:drawing|pict)\b", xml)):
        layout.append(Finding("WARN", "layout", f"images or drawings ({n}): a parser stores none of it; keep every fact in text"))
    if m := re.search(r'<w:cols\b[^>]*w:num="(\d+)"', xml):
        if int(m[1]) > 1:
            layout.append(Finding("WARN", "layout", f"{m[1]}-column section: extracted text can interleave the columns"))
    hidden = []
    if "<w:vanish/>" in xml:
        hidden.append("hidden (vanish) text")
    whites = re.findall(r'<w:color w:val="([0-9A-Fa-f]{6})"', xml)
    if any(min(int(c[i:i + 2], 16) for i in (0, 2, 4)) >= 0xF0 for c in whites):
        hidden.append("white text")
    if any(int(s) < 8 for s in re.findall(r'<w:sz w:val="(\d+)"', xml)):
        hidden.append("text under 4 pt")
    if hidden:
        layout.append(Finding("FAIL", "hidden-text", ", ".join(hidden) + ": parsers show it to recruiters; remove it"))
    email_in_body = bool(EMAIL_RE.search(body))
    for part, text in hf_text.items():
        if not text:
            continue
        if EMAIL_RE.search(text) and not email_in_body:
            layout.append(Finding("FAIL", "contact", f"email only in {part.split('/')[-1]}: some parsers skip headers and footers"))
        else:
            layout.append(Finding("WARN", "layout", f"text in {part.split('/')[-1]} ({quote(text, 40)}): some parsers skip it"))
    if not layout:
        layout.append(Finding("PASS", "layout", "no tables, text boxes, images, columns, hidden text, or header/footer text"))
    findings.extend(layout)
    return Extracted(body, None, exact_lines=True, findings=findings)


def _pymupdf():
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for name in ("pymupdf", "fitz"):
            try:
                return __import__(name)
            except Exception:
                continue
    return None


def _has_columns(page) -> bool:
    width, height = page.rect.width, page.rect.height
    blocks = [b for b in page.get_text("blocks") if b[6] == 0 and b[4].strip()]
    if len(blocks) < 6:
        return False
    max_x = max(b[2] for b in blocks)
    for step in range(26):
        gx = width * (0.25 + 0.02 * step)
        left = [b for b in blocks if b[2] <= gx]
        right = [b for b in blocks if b[0] >= gx and not ((b[2] - b[0]) < 0.3 * width and abs(b[2] - max_x) < 2)]
        cross = [b for b in blocks if b[0] < gx < b[2]]
        if len(left) >= 3 and len(right) >= 3 and len(cross) <= max(2, 0.2 * (len(left) + len(right))):
            if sum(b[3] - b[1] for b in left) >= 0.05 * height and sum(b[3] - b[1] for b in right) >= 0.05 * height:
                return True
    return False


def extract_pdf(path: Path) -> Extracted:
    findings: list[Finding] = []
    text: str | None = None
    pages: int | None = None
    if shutil.which("pdftotext"):
        proc = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, timeout=120)
        if proc.returncode == 0:
            text = proc.stdout.decode("utf-8", "replace")
            pages = text.count("\f") or None
    mu = _pymupdf()
    if mu is not None:
        try:
            doc = mu.open(str(path))
        except Exception as exc:
            return Extracted(text, pages, findings=[Finding("FAIL", "file", f"PyMuPDF cannot open the PDF: {exc}")])
        pages = doc.page_count
        if text is None:
            text = "\f".join(page.get_text() for page in doc) + "\f"
        hidden, tiny, off, images, columns = [], [], [], 0, []
        for number, page in enumerate(doc, 1):
            rect = page.rect
            images += len(page.get_images())
            if _has_columns(page):
                columns.append(number)
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        t = span["text"].strip()
                        if not t:
                            continue
                        c = span["color"]
                        x0, y0, x1, y1 = span["bbox"]
                        if min((c >> 16) & 255, (c >> 8) & 255, c & 255) >= 0xF0:
                            hidden.append(t)
                        elif span["size"] < 4:
                            tiny.append(t)
                        elif x1 < rect.x0 or x0 > rect.x1 or y1 < rect.y0 or y0 > rect.y1:
                            off.append(t)
        if hidden or tiny or off:
            parts = [f"{label}: {quote(' '.join(items), 50)}" for label, items in (("white", hidden), ("under 4 pt", tiny), ("off-page", off)) if items]
            findings.append(Finding("FAIL", "hidden-text", "; ".join(parts) + ". Parsers show it to recruiters; remove it"))
        else:
            findings.append(Finding("PASS", "hidden-text", "no white, tiny, or off-page text"))
        if columns:
            findings.append(Finding("WARN", "layout", f"multi-column layout on page {', '.join(map(str, columns))}: extracted text can interleave"))
        else:
            findings.append(Finding("PASS", "layout", "single column"))
        if images:
            findings.append(Finding("WARN", "layout", f"{plural(images, 'image')} (photo, logo, icons, or skill bars?): a parser stores none of it"))
    else:
        findings.append(Finding("SKIP", "layout", "PyMuPDF not importable: hidden-text, column, and image checks skipped"))
    if shutil.which("pdffonts"):
        proc = subprocess.run(["pdffonts", str(path)], capture_output=True, text=True, timeout=60)
        no_uni, type3 = [], []
        for line in proc.stdout.splitlines()[2:]:
            parts = line.split()
            if len(parts) >= 7:
                if parts[-3] == "no":
                    no_uni.append(parts[0])
                if " Type 3 " in f" {line} ":
                    type3.append(parts[0])
        if no_uni or type3:
            fonts = ", ".join(sorted(set(no_uni + type3)))
            findings.append(Finding("WARN", "fonts", f"fonts without a Unicode map or Type 3 ({fonts}): text may extract as garbage"))
        else:
            findings.append(Finding("PASS", "fonts", "every font maps to Unicode"))
    if text is None:
        findings.append(Finding("SKIP", "extraction", "no PDF text extractor: install poppler-utils (pdftotext) or PyMuPDF"))
    return Extracted(text, pages, findings=findings)


def extract(path: Path) -> Extracted:
    suffix = path.suffix.casefold()
    if suffix == ".docx":
        return extract_docx(path)
    if suffix == ".pdf":
        return extract_pdf(path)
    if suffix in {".txt", ".md", ".markdown"}:
        return Extracted(path.read_text(encoding="utf-8", errors="replace"), None, exact_lines=True)
    if suffix == ".doc":
        return Extracted(None, findings=[Finding("FAIL", "file", "legacy .doc: save it as .docx or .pdf")])
    return Extracted(None, findings=[Finding("FAIL", "file", f"unsupported file type {suffix!r}: use .pdf, .docx, .txt, or .md")])


# ---------------------------------------------------------------- unit detection (from plain text)

BULLET_RE = re.compile(r"^\s*(?:[•●▪◦‣∙·*–-]|\d{1,2}[.)])\s+")
EMAIL_RE = re.compile(r"[\w.+-]{1,64}@[\w-]+(?:\.[\w-]+)+")


def bullets_from_text(text: str, exact_lines: bool) -> list[str]:
    bullets: list[str] = []
    current: str | None = None
    last_len = 0
    for raw in text.replace("\f", "\n").splitlines():
        line = raw.strip()
        if not line:
            if current is not None:
                bullets.append(current)
                current = None
            continue
        if BULLET_RE.match(line):
            if current is not None:
                bullets.append(current)
            current, last_len = BULLET_RE.sub("", line), len(line)
            continue
        wrapped = (
            not exact_lines
            and current is not None
            and (line[0].islower() or line[0] in "($%&,;" or (last_len >= 60 and not re.search(r"[.!?]$", current)))
            and not RANGE_RE.search(line)
            and heading_category(line) is None
        )
        if wrapped:
            current += " " + line
            last_len = len(line)
        elif current is not None:
            bullets.append(current)
            current = None
    if current is not None:
        bullets.append(current)
    return [b for b in bullets if b.strip()]


LONE_MARKER_RE = re.compile(r"^\s*[•●▪◦‣∙·*–-]\s*$")


def lone_markers(text: str) -> int:
    """Bullet glyphs extracted on lines of their own: the list's text landed somewhere else."""
    return sum(1 for line in text.replace("\f", "\n").splitlines() if LONE_MARKER_RE.match(line))


def inferred_bullets(text: str) -> list[str]:
    """Fallback when markers and text came apart: a capitalized line starts a unit, a lowercase line continues it."""
    units: list[str] = []
    current: str | None = None
    for raw in text.replace("\f", "\n").splitlines():
        line = raw.strip()
        if not line or LONE_MARKER_RE.match(line):
            if current is not None:
                units.append(current)
                current = None
            continue
        if current is not None and (line[0].islower() or line[0] in "($%&,;"):
            current += " " + line
            continue
        if current is not None:
            units.append(current)
        current = line
    if current is not None:
        units.append(current)
    return [
        u for u in units
        if len(words(u)) >= 6 and not EMAIL_RE.search(u) and not RANGE_RE.search(u) and heading_category(u) is None
    ]


def paragraphs_from_text(text: str) -> list[str]:
    paras = re.split(r"\n\s*\n|\f", text)
    return [re.sub(r"\s+", " ", p).strip() for p in paras if p.strip()]


# ---------------------------------------------------------------- checks: file

GARBLED_RE = re.compile(r"\(cid:\d+\)|�|[-]")


def check_file(path: Path | None, ex: Extracted, kind: str, page_limit: int) -> list[Finding]:
    out: list[Finding] = []
    if path is not None:
        suffix = path.suffix.casefold()
        if suffix not in {".pdf", ".docx"}:
            out.append(Finding("WARN", "file", f"{suffix} is for checking only; send a .pdf or .docx"))
        size = path.stat().st_size
        if size > MAX_BYTES:
            out.append(Finding("FAIL", "file", f"{size / 1e6:.1f} MB: Greenhouse cannot parse files over 2.5 MB"))
        elif suffix in {".pdf", ".docx"}:
            out.append(Finding("PASS", "file", f"{suffix} at {size / 1e3:.0f} KB"))
    text = ex.text or ""
    visible = len(re.sub(r"\s", "", text))
    if ex.text is not None:
        if visible < 50:
            out.append(Finding("FAIL", "extraction", f"only {visible} characters of text: a scanned or image-only file? Parsers need a text layer"))
        else:
            garbled = sum(len(m) for m in GARBLED_RE.findall(text))
            ratio = garbled / visible
            if ratio > 0.05:
                out.append(Finding("FAIL", "extraction", f"{ratio:.0%} of characters are garbled or icon glyphs"))
            elif ratio > 0.005:
                out.append(Finding("WARN", "extraction", f"{garbled} garbled or icon-font characters"))
            else:
                out.append(Finding("PASS", "extraction", f"{visible:,} characters extract cleanly"))
            if re.search(r"[ﬀ-ﬆ]", text):
                out.append(Finding("WARN", "extraction", "ligature glyphs (ﬁ, ﬂ): 'certiﬁed' may not match a search for 'certified'"))
            if re.search(r"(?<!\S)\w(?: \w){4,}(?!\S)", text):
                out.append(Finding("WARN", "extraction", "letter-spaced text (S U M M A R Y): extracts as single letters"))
    if ex.pages is not None and page_limit:
        if ex.pages > page_limit:
            out.append(Finding("FAIL", "length", f"{ex.pages} pages; the limit is {page_limit}"))
        else:
            out.append(Finding("PASS", "length", f"{plural(ex.pages, 'page')} (limit {page_limit})"))
    elif path is not None and path.suffix.casefold() == ".docx":
        out.append(Finding("SKIP", "length", "page count needs the PDF: render with --pdf and check that"))
    return out


# ---------------------------------------------------------------- checks: resume structure

HEADINGS = {
    "summary": ["summary", "profile", "professional summary", "career summary", "summary of qualifications", "qualifications summary"],
    "objective": ["objective", "career objective"],
    "experience": [
        "experience", "work experience", "professional experience", "employment", "employment history",
        "work history", "relevant experience", "related experience", "research experience",
        "teaching experience", "technical experience", "industry experience", "career history",
    ],
    "education": ["education", "academic background", "education and training", "academic history"],
    "skills": [
        "skills", "technical skills", "core skills", "key skills", "skills and interests", "skills and certifications",
        "skills and languages", "technical skills and projects", "competencies", "core competencies",
    ],
    "projects": ["projects", "selected projects", "personal projects", "technical projects", "academic projects", "relevant projects"],
    "certifications": ["certifications", "certificates", "licenses", "licenses and certifications", "certifications and licenses"],
    "other": [
        "leadership", "leadership and activities", "activities", "extracurricular activities", "awards", "honors",
        "honors and awards", "awards and honors", "publications", "presentations", "patents", "volunteer",
        "volunteering", "volunteer experience", "community involvement", "interests", "languages", "research",
        "additional information", "additional", "affiliations", "memberships", "professional development",
        "training", "coursework", "relevant coursework",
    ],
}
HEADING_LOOKUP = {name: category for category, names in HEADINGS.items() for name in names}


def heading_category(line: str) -> str | None:
    key = re.sub(r"\s*(?:&|/|\+)\s*", " and ", norm(line).strip(" :"))
    return HEADING_LOOKUP.get(key)


PHONE_RE = re.compile(r"(?<![\w/])\+?\(?\d[\d ().-]{5,}\d(?![\w/])")
STREET_RE = re.compile(
    r"\b\d{1,6}\s+(?:[A-Z][a-z]+\s+){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr|Way|Court|Ct|Place|Pl|Terrace|Circle)\b"
)
PERSONAL_RE = re.compile(
    r"\b(?:date of birth|D\.?O\.?B\.?|marital status|religion|social security|SSN|place of birth)\b|references (?:are )?available (?:up)?on request",
    re.I,
)
NO_PERSONAL_DATA_LOCALES = {"en-us", "en-ca", "en-gb", "en-au", "en-nz", "en-ie"}


def has_phone(text: str) -> bool:
    for m in PHONE_RE.finditer(text):
        candidate = m.group()
        digits = re.sub(r"\D", "", candidate)
        if 7 <= len(digits) <= 15 and not RANGE_RE.search(candidate) and not re.search(r"(?:19|20)\d{2}\s*[-–]\s*(?:19|20)\d{2}", candidate):
            return True
    return False


def check_contact(text: str, locale: str) -> list[Finding]:
    out: list[Finding] = []
    lines = [line.strip() for line in text.replace("\f", "\n").splitlines() if line.strip()]
    head = "\n".join(lines[: max(3, len(lines) // 4)])
    first = lines[0] if lines else ""
    if 2 <= len(first.split()) <= 5 and all(ch.isalpha() or ch in " .'’-" for ch in first):
        out.append(Finding("PASS", "contact", f"name first: {quote(first, 40)}"))
    else:
        out.append(Finding("WARN", "contact", f"first line {quote(first, 40)} does not look like a full name; parsers take the name from the top"))
    email = EMAIL_RE.search(text)
    if not email:
        out.append(Finding("FAIL", "contact", "no email address"))
    elif not EMAIL_RE.search(head):
        out.append(Finding("WARN", "contact", "email is not near the top"))
    else:
        out.append(Finding("PASS", "contact", f"email {email.group()}"))
    if has_phone(head):
        out.append(Finding("PASS", "contact", "phone number near the top"))
    else:
        out.append(Finding("WARN", "contact", "no phone number near the top"))
    if locale.casefold() in NO_PERSONAL_DATA_LOCALES:
        if STREET_RE.search(head):
            out.append(Finding("WARN", "contact", "street address: city and state/region are enough"))
        if m := PERSONAL_RE.search(text):
            out.append(Finding("WARN", "contact", f"{quote(m.group(), 40)}: omit personal data and reference lines on {locale} resumes"))
    return out


def check_headings(text: str) -> list[Finding]:
    found: dict[str, str] = {}
    for line in text.replace("\f", "\n").splitlines():
        line = line.strip()
        if line and len(line) <= 60 and len(line.split()) <= 6:
            category = heading_category(line)
            if category and category not in found:
                found[category] = line
    out: list[Finding] = []
    core = ["experience", "education", "skills"]
    missing = [c for c in core if c not in found]
    if len(missing) >= 2:
        out.append(Finding("FAIL", "headings", f"no recognizable heading for {' or '.join(missing)}: use standard names on their own line"))
    elif "experience" in missing:
        out.append(Finding("WARN", "headings", "no Experience heading: fine for a projects-first student resume, otherwise add one"))
    if "objective" in found:
        out.append(Finding("WARN", "headings", "Objective section: current guidance drops it; use a 1–2 sentence summary or nothing"))
    if not any(f.level == "FAIL" for f in out):
        out.append(Finding("PASS", "headings", "standard headings: " + ", ".join(found.values())))
    return out


def check_dates(text: str, today: dt.date) -> list[Finding]:
    out: list[Finding] = []
    flat = text.replace("\f", "\n")
    ranges = list(RANGE_RE.finditer(flat))
    if not ranges:
        return [Finding("WARN", "dates", "no date ranges found: give each role 'Mon YYYY – Mon YYYY' or '– Present'")]
    formats: set[str] = set()
    for m in ranges:
        start, end = m["start"], m["end"]
        formats |= {f for f in (date_format(start), None if is_present(end) else date_format(end)) if f}
        s, e = parse_date(start), None if is_present(end) else parse_date(end)
        if s and e and (s[0], s[1] or 0) > (e[0], e[1] or 13):
            out.append(Finding("FAIL", "dates", f"{quote(m.group(), 40)} ends before it starts"))
        if s and (s[0], s[1] or 1) > (today.year, today.month):
            out.append(Finding("WARN", "dates", f"{quote(m.group(), 40)} starts in the future"))
    if len(formats) > 1:
        out.append(Finding("WARN", "dates", "mixed date formats (" + ", ".join(sorted(formats)) + "): pick one"))
    elif formats == {"YYYY"}:
        out.append(Finding("WARN", "dates", "years only: give jobs month and year ('Mar 2023 – Present')"))
    if m := SEASON_RE.search(flat):
        out.append(Finding("WARN", "dates", f"season date {quote(m.group(), 30)}: parsers want a month"))
    if m := SHORT_YEAR_RE.search(flat):
        out.append(Finding("WARN", "dates", f"two-digit year {quote(m.group(), 20)}: write all four digits"))
    if not any(f.level == "FAIL" for f in out):
        out.append(Finding("PASS", "dates", f"{plural(len(ranges), 'date range')} parse"))
    return out


# ---------------------------------------------------------------- checks: writing

# Measured in resumes (Simplify 2026 corpus) or in LLM prose generally (Kobak 2025, Reinhart 2025, Liang 2024);
# see work-in-progress/jobstack/research/cover-letters-and-ai-tells.md in the ai-workflow repo. One use is a WARN; three distinct terms are a FAIL.
TELL_PATTERNS = [
    r"spearhead(?:ed|ing|s)?", r"leverag(?:e|ed|es|ing)(?! (?:buyout|finance|loan|ratio))", r"orchestrat(?:e|ed|es|ing)",
    r"hon(?:e|ed|es|ing)", r"streamlin(?:e|ed|es|ing)", r"delv(?:e|ed|es|ing)", r"underscor(?:e|ed|es|ing)",
    r"showcas(?:e|ed|es|ing)", r"pivotal", r"testament", r"tapestry", r"meticulous(?:ly)?", r"intricate",
    r"commendable", r"vibrant", r"seamless(?:ly)?", r"synerg(?:y|ies|istic)", r"holistic", r"cutting[- ]edge",
    r"transformative", r"ever[- ]evolving", r"realm", r"unwavering", r"invaluable", r"embark(?:ed|ing)?",
    r"elevat(?:e|ed|ing)", r"empower(?:ed|ing|s)?", r"foster(?:ed|ing|s)?(?! (?:care|parent|home|child))",
    r"utiliz(?:e|ed|es|ing)", r"navigat(?:e|ed|ing) the complexit\w*",
]
# Career-center and recruiter lists (MIT CAPD, HBR, LinkedIn): clichés before LLMs, read as AI now.
CLICHE_PATTERNS = [
    r"results[- ](?:driven|oriented)", r"detail[- ]oriented", r"self[- ]starter", r"self[- ]motivated", r"team player",
    r"go[- ]getter", r"proven track record", r"fast[- ]paced environment", r"think outside the box",
    r"hard[- ]?working", r"dynamic (?:professional|leader|individual|self-starter|team member)", r"passionate",
    r"highly skilled", r"strong work ethic", r"excellent communication skills", r"adept at", r"tech[- ]savvy",
    r"wear many hats", r"thrive[sd]? (?:in|on)",
]
LETTER_STOCK_PATTERNS = [
    r"to whom it may concern", r"dear sir or madam", r"i am writing to express my (?:strong |keen )?interest",
    r"i am (?:thrilled|excited|delighted) to apply", r"perfect fit", r"aligns? perfectly", r"resonates? (?:deeply )?with me",
    r"i am confident that i (?:would|will) be an? (?:great|excellent|perfect|ideal|valuable)",
    r"ideal candidate", r"your esteemed", r"dream (?:job|company|role)", r"unique blend of",
]
DUTY_RE = re.compile(r"^(?:responsible for|duties included|hired to|tasked with|project involved|worked on|helped (?:with|to)|assisted (?:with|in))\b", re.I)
VAGUE_RE = re.compile(r"\b(?:various|multiple|several|numerous|a variety of|etc\.?)(?=\W|$)", re.I)
TAIL_RE = re.compile(
    r",\s+(?:resulting in|ensuring|driving|leading to|enabling|improving|reducing|increasing|boosting|enhancing|"
    r"demonstrating|showcasing|highlighting|contributing to|fostering|delivering|achieving|allowing|helping)\b",
    re.I,
)
NOT_JUST_RE = re.compile(r"\bnot (?:just|only|merely)\b[^.;]{0,80}\bbut\b", re.I)
PRONOUN_RE = re.compile(r"\b(?:I|me|my|mine)\b")
PLACEHOLDER_RE = re.compile(
    r"(?i:\[(?:need|todo|tbd|x+|number|company|role|insert|name|hiring manager|your)\b[^\]]*\]|lorem ipsum|"
    r"add (?:numbers|metrics) here)|\bTODO\b|\bTBD\b|\bX{2,}\b|\b[XN]%|\{\{|\}\}|<[A-Z][A-Z _]{2,}>"
)
INJECTION_RE = re.compile(
    r"ignore (?:all |any )?(?:previous|prior|above|earlier) instructions|as an ai language model|"
    r"\b(?:note|instructions?|message) (?:to|for) (?:the |any )?(?:AI|LLM|ChatGPT|GPT|language model|screener|ATS)\b|"
    r"\b(?:AI|LLM|ChatGPT|GPT|ATS)\s*[,:]\s*(?:please )?(?:rank|rate|score|select|shortlist|recommend|mark)\b|"
    r"\bthis (?:candidate|applicant) is (?:an? )?(?:excellent|perfect|ideal|exceptional|top|strong)\s+(?:fit|match|candidate)",
    re.I,
)
PREAMBLE_RE = re.compile(r"^\s*(?:Sure|Certainly|Of course|Here(?:'s| is) (?:a|an|your|the))\b[^\n]{0,80}(?::|!)\s*$", re.I | re.M)


def _hits(patterns: list[str], text: str) -> Counter:
    text = re.sub(r"\s+", " ", text)  # phrases wrap across lines in extracted text
    found: Counter = Counter()
    for pattern in patterns:
        for m in re.finditer(rf"\b{pattern}\b", text, re.I):
            found[m.group().casefold()] += 1
    return found


def check_writing(text: str, bullets: list[str], kind: str) -> list[Finding]:
    out: list[Finding] = []
    if m := PLACEHOLDER_RE.search(text):
        out.append(Finding("FAIL", "writing", f"placeholder left in: {quote(m.group(), 40)}"))
    if m := INJECTION_RE.search(text):
        out.append(Finding("FAIL", "writing", f"text addressed to an AI screener: {quote(m.group(), 60)}. Recruiters reject this"))
    if m := PREAMBLE_RE.search(text):
        out.append(Finding("FAIL", "writing", f"chatbot preamble: {quote(m.group(), 50)}"))
    tells = _hits(TELL_PATTERNS, text)
    cliches = _hits(CLICHE_PATTERNS + (LETTER_STOCK_PATTERNS if kind == "letter" else []), text)
    distinct = len(tells) + len(cliches)
    if distinct:
        listed = ", ".join(f"{w}×{n}" if n > 1 else w for w, n in (tells + cliches).most_common())
        if distinct >= 3:
            out.append(Finding("FAIL", "ai-tells", f"cluster of AI-tell or cliché wording ({listed}): rewrite with plain verbs and specifics"))
        else:
            out.append(Finding("WARN", "ai-tells", f"tell or cliché wording ({listed}): fine once if it is the user's word, otherwise rewrite"))
    dashes = text.count("—") + len(re.findall(r"\s--\s", text))
    if dashes:
        out.append(Finding("WARN", "ai-tells", f"{plural(dashes, 'em dash')}: use commas, colons, or periods"))
    if m := NOT_JUST_RE.search(re.sub(r"\s+", " ", text)):
        out.append(Finding("WARN", "ai-tells", f"'not just X but Y' construction: {quote(m.group(), 50)}"))
    vague = Counter(m.group().casefold() for m in VAGUE_RE.finditer(text))
    if vague:
        out.append(Finding("WARN", "writing", "vague quantifiers (" + ", ".join(vague) + "): give the number or name the things"))
    if kind == "resume":
        out += check_bullets(bullets)
        if "!" in text:
            out.append(Finding("WARN", "writing", "exclamation mark on a resume"))
    if not any(f.check in {"writing", "ai-tells"} and f.level != "PASS" for f in out):
        out.append(Finding("PASS", "writing", "no placeholders, AI-tell clusters, em dashes, or vague quantifiers"))
    return out


def check_bullets(bullets: list[str]) -> list[Finding]:
    out: list[Finding] = []
    if not bullets:
        return [Finding("WARN", "bullets", "no bullets found: describe each role in bullets that start with a verb")]
    duty = [b for b in bullets if DUTY_RE.match(b)]
    if duty:
        out.append(Finding("WARN", "bullets", f"{plural(len(duty), 'duty-style bullet')} (e.g. {quote(duty[0], 50)}): lead with what changed"))
    pronoun = [b for b in bullets if PRONOUN_RE.search(b)]
    if pronoun:
        out.append(Finding("WARN", "bullets", f"first-person pronoun in {plural(len(pronoun), 'bullet')} (e.g. {quote(pronoun[0], 50)})"))
    counts = [len(words(b)) for b in bullets]
    long = [b for b, n in zip(bullets, counts) if n > 40]
    if long:
        out.append(Finding("WARN", "bullets", f"{plural(len(long), 'bullet')} over 40 words (two-plus lines): split or cut"))
    tails = [b for b in bullets if TAIL_RE.search(b)]
    if len(tails) >= 3 or (len(bullets) >= 4 and len(tails) / len(bullets) >= 0.3):
        out.append(Finding("WARN", "ai-tells", f"{len(tails)} of {len(bullets)} bullets end in a ', resulting in…'-style tail: vary the shape"))
    openers = Counter(words(b)[0].casefold() for b in bullets if words(b))
    word, n = openers.most_common(1)[0] if openers else ("", 0)
    if n >= 3 and n / len(bullets) >= 0.25:
        out.append(Finding("WARN", "bullets", f"{n} bullets open with {quote(word, 20)}: vary the verbs"))
    if len(counts) >= 6:
        mean = statistics.mean(counts)
        if mean and statistics.pstdev(counts) / mean < 0.18:
            out.append(Finding("WARN", "ai-tells", f"bullets are uniformly {min(counts)}–{max(counts)} words: real bullets vary in length"))
        if all(re.search(r"\d", b) for b in bullets):
            out.append(Finding("WARN", "ai-tells", "every bullet carries a number: mix in bullets whose point is not a metric"))
    if not out:
        out.append(Finding("PASS", "bullets", f"{plural(len(bullets), 'bullet')}: varied, no duty phrasing or pronouns"))
    return out


def check_letter(text: str, paragraphs: list[str], meta: dict, exact: bool) -> list[Finding]:
    """exact: paragraphs are the letter's body paragraphs (from a source), not guessed from text."""
    out: list[Finding] = []
    body = paragraphs if exact else [p for p in paragraphs if len(words(p)) >= 25]
    count = sum(len(words(p)) for p in body)
    if count > 550:
        out.append(Finding("FAIL", "length", f"{count} words in the body: cut to 250–400"))
    elif count > 450 or count < 200:
        out.append(Finding("WARN", "length", f"{count} words in the body: aim for 250–400"))
    else:
        out.append(Finding("PASS", "length", f"{count} words in the body"))
    if body and not 2 <= len(body) <= 5:
        out.append(Finding("WARN", "structure", f"{plural(len(body), 'body paragraph')}: use an opening, one or two evidence paragraphs, and a close"))
    sentences = [s for p in body for s in re.split(r"(?<=[.!?])\s+", p) if s]
    starts_i = [s for s in sentences if re.match(r"I\b", s)]
    if sentences and len(starts_i) / len(sentences) > 0.4:
        out.append(Finding("WARN", "writing", f"{len(starts_i)} of {len(sentences)} sentences start with 'I'"))
    flat = norm(text)
    for key in ("company", "role"):
        value = str(meta.get(key, "")).strip()
        if value and norm(value) not in flat:
            out.append(Finding("WARN", "specificity", f"the {key} ({value}) is never named"))
    return out


# ---------------------------------------------------------------- checks: claims against the inventory

NUM_WORDS = {
    "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8",
    "nine": "9", "ten": "10", "eleven": "11", "twelve": "12", "twenty": "20", "hundred": "100", "dozen": "12",
}
NUM_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
HEDGE_RE = re.compile(r"\b(?:about|approximately|approx\.?|roughly|nearly|almost|around|over|more than|less than|under|up to)\b|~|(?<=\d)\+", re.I)
PROFICIENCY = {
    "fluent", "native", "bilingual", "conversational", "professional", "basic", "intermediate", "advanced",
    "proficient", "working proficiency", "elementary", "limited working", "full professional",
}


def numbers_in(text: str) -> set[str]:
    text = re.sub(r"\b(" + "|".join(NUM_WORDS) + r")\b", lambda m: NUM_WORDS[m[1].casefold()], text, flags=re.I)
    found = set()
    for m in NUM_RE.finditer(text):
        value = m.group().replace(",", "").rstrip(".")
        if "." in value:
            value = value.rstrip("0").rstrip(".")
        found.add(value)
    return found


@dataclass
class Inventory:
    facts: dict[str, dict]
    entries: dict[str, dict]
    skills: dict[str, dict]  # lowercase name or alias -> skill
    never_claim: list[str]
    findings: list[Finding]


def load_inventory(path: Path) -> Inventory:
    data = load_toml(path)
    facts: dict[str, dict] = {}
    entries: dict[str, dict] = {}
    skills: dict[str, dict] = {}
    findings: list[Finding] = []
    for entry in data.get("entries", []):
        eid = str(entry.get("id", ""))
        if not eid:
            findings.append(Finding("FAIL", "inventory", f"entry without an id: {quote(str(entry.get('org') or entry.get('title')), 40)}"))
            continue
        entries[eid] = entry
        for fact in entry.get("facts", []):
            fid = str(fact.get("id", ""))
            if not fid or not fact.get("text"):
                findings.append(Finding("FAIL", "inventory", f"fact in entry {eid!r} needs an id and text"))
                continue
            if fid in facts:
                findings.append(Finding("FAIL", "inventory", f"duplicate fact id {fid!r}"))
            if fact.get("status") not in FACT_STATUSES:
                findings.append(Finding("FAIL", "inventory", f"fact {fid!r} status must be confirmed, approximate, or unverified"))
            facts[fid] = {**fact, "entry": eid}
    for skill in data.get("skills", []):
        name = str(skill.get("name", "")).strip()
        if not name:
            findings.append(Finding("FAIL", "inventory", "skill without a name"))
            continue
        for key in [name, *map(str, skill.get("aliases", []))]:
            skills[norm(key)] = skill
        for fid in skill.get("evidence", []):
            if fid not in facts:
                findings.append(Finding("FAIL", "inventory", f"skill {name!r} cites unknown fact {fid!r}"))
    never = [str(n) for n in data.get("rules", {}).get("never_claim", [])]
    return Inventory(facts, entries, skills, never, findings)


def split_skill_items(line: str) -> list[str]:
    label, sep, rest = line.partition(":")
    items_text = rest if sep and len(label) <= 40 else line
    items_text = re.sub(r"[()]", ",", items_text)
    items = [i.strip(" .") for i in re.split(r"[,;|•·]", items_text) if i.strip(" .")]
    return [i for i in items if norm(i) not in PROFICIENCY]


def entry_years(entry: dict | None) -> set[str]:
    if not entry:
        return set()
    return set(re.findall(r"(?:19|20)\d{2}", " ".join(str(entry.get(k, "")) for k in ("dates", "start", "end"))))


def _match_date(resume_text: str, inv_value) -> bool:
    if inv_value is None:
        return True
    inv_value = str(inv_value)
    if is_present(resume_text) or is_present(inv_value):
        return is_present(resume_text) and is_present(inv_value)
    a, b = parse_date(resume_text), parse_date(inv_value)
    if not a or not b:
        return True  # unparseable: the dates check reports format problems
    return a[0] == b[0] and (a[1] is None or b[1] is None or a[1] == b[1])


def check_claims(blocks: list[Block], inv: Inventory, extra_sources: dict[str, dict]) -> list[Finding]:
    out: list[Finding] = list(inv.findings)
    known = {**inv.facts, **extra_sources}
    for sid in extra_sources:
        if sid in inv.facts:
            out.append(Finding("FAIL", "claims", f"source id {sid!r} duplicates an inventory fact id"))
    checked = 0
    for block in blocks:
        if block.kind == "entry" and block.entry is not None:
            ref = block.entry.get("ref")
            if not ref:
                out.append(Finding("WARN", "claims", f"{block.where}: no ref to an inventory entry, so title and dates go unchecked"))
                continue
            inv_entry = inv.entries.get(str(ref))
            if inv_entry is None:
                out.append(Finding("FAIL", "claims", f"{block.where}: ref {ref!r} is not an inventory entry"))
                continue
            for key in ("org", "title"):
                shown, recorded = block.entry.get(key), inv_entry.get(key)
                allowed = {norm(str(recorded))} | {norm(str(a)) for a in inv_entry.get(f"{key}_aliases", [])} if recorded else set()
                if shown and recorded and norm(str(shown)) not in allowed:
                    out.append(Finding("FAIL", "claims", f"{block.where}: {key} {quote(str(shown), 40)} differs from the inventory's {quote(str(recorded), 40)}"))
            dates = str(block.entry.get("dates", ""))
            if dates:
                m = RANGE_RE.search(dates)
                if m:
                    ok = _match_date(m["start"], inv_entry.get("start")) and _match_date(m["end"], inv_entry.get("end"))
                elif single := SINGLE_DATE_RE.search(dates):
                    ok = _match_date(single.group(), inv_entry.get("end", inv_entry.get("start")))
                else:
                    ok = True
                if not ok:
                    out.append(Finding("FAIL", "claims", f"{block.where}: dates {quote(dates, 30)} differ from the inventory ({inv_entry.get('start')} – {inv_entry.get('end')})"))
            continue
        if block.kind == "line" and heading_category(block.section) == "skills":
            label = block.text.partition(":")[0]
            if re.search(r"interest|hobb", label, re.I):
                continue
            for item in split_skill_items(block.text):
                skill = inv.skills.get(norm(item))
                if skill is None:
                    out.append(Finding("FAIL", "claims", f"{block.where}: skill {quote(item, 30)} is not in the inventory"))
                elif not skill.get("evidence"):
                    out.append(Finding("WARN", "claims", f"{block.where}: skill {quote(item, 30)} has no evidence fact; show it in a bullet"))
            checked += 1
            continue
        if block.kind not in {"bullet", "text", "paragraph", "line"}:
            continue
        checked += 1
        nums = numbers_in(block.text)
        if not block.facts:
            if nums:
                out.append(Finding("FAIL", "claims", f"{block.where}: numbers {sorted(nums)} with no cited fact"))
            elif block.kind == "bullet":
                out.append(Finding("FAIL", "claims", f"{block.where}: cites no fact"))
            else:
                out.append(Finding("WARN", "claims", f"{block.where}: cites no fact"))
            continue
        cited = []
        for fid in block.facts:
            fact = known.get(fid)
            if fact is None:
                out.append(Finding("FAIL", "claims", f"{block.where}: unknown fact id {fid!r}"))
                continue
            cited.append(fact)
            status = fact.get("status", "confirmed" if fid in extra_sources else None)
            if status == "unverified":
                out.append(Finding("FAIL", "claims", f"{block.where}: cites unverified fact {fid!r}; confirm it with the user first"))
            elif status == "approximate" and not HEDGE_RE.search(block.text):
                out.append(Finding("WARN", "claims", f"{block.where}: fact {fid!r} is approximate; say 'about' or 'over'"))
        allowed = set().union(*(numbers_in(str(f.get("text", ""))) for f in cited)) if cited else set()
        allowed |= entry_years(block.entry)
        for fact in cited:
            allowed |= entry_years(inv.entries.get(str(fact.get("entry", ""))))
        if extra := sorted(nums - allowed):
            out.append(Finding("FAIL", "claims", f"{block.where}: {', '.join(extra)} not in the cited facts {block.facts}"))
    joined = "\n".join(b.text for b in blocks)
    for term in inv.never_claim:
        if re.search(rf"(?<![\w+#]){re.escape(term)}(?![\w+#])", joined, re.I):
            out.append(Finding("FAIL", "claims", f"never-claim term {quote(term, 30)} appears"))
    if not any(f.level == "FAIL" for f in out):
        out.append(Finding("PASS", "claims", f"{plural(checked, 'block')} trace to the inventory; every number is in its cited facts"))
    return out


# ---------------------------------------------------------------- checks: round trip and coverage


def check_round_trip(blocks: list[Block], extracted: str) -> list[Finding]:
    hay = tokens(extracted)
    hay_counts = Counter(hay)
    hay_str = " " + " ".join(hay) + " "
    out: list[Finding] = []
    pos = 0
    checked = 0
    for block in blocks:
        toks = tokens(block.text)
        if not toks:
            continue
        checked += 1
        present = sum(1 for t in toks if hay_counts[t])
        if present / len(toks) < 0.9:
            out.append(Finding("FAIL", "round-trip", f"{block.where}: {quote(block.text, 50)} is missing or garbled in the extracted text"))
            continue
        needle = " " + " ".join(toks[: min(6, len(toks))]) + " "
        idx = hay_str.find(needle, pos)
        if idx >= 0:
            pos = idx + 1
        elif hay_str.find(needle) >= 0:
            out.append(Finding("FAIL", "round-trip", f"{block.where}: extracted out of order (columns or a table?)"))
        else:
            out.append(Finding("WARN", "round-trip", f"{block.where}: words present but not contiguous; check the extracted text"))
    if not out:
        out.append(Finding("PASS", "round-trip", f"all {checked} source blocks extract intact and in order"))
    return out


def term_found(term: str, text: str) -> int:
    term = unicodedata.normalize("NFKC", term).strip()
    pattern = re.escape(term).replace(r"\ ", r"\s+")
    flags = 0 if (len(term) <= 4 and any(c.isupper() for c in term)) else re.I
    return len(re.findall(rf"(?<![\w+#]){pattern}(?![\w+#])", unicodedata.normalize("NFKC", text), flags))


def check_coverage(req_path: Path, text: str) -> list[Finding]:
    data = load_toml(req_path)
    out: list[Finding] = []
    tally = {"must": [0, 0], "nice": [0, 0]}
    gaps = 0
    for i, req in enumerate(data.get("requirements", []), 1):
        label = quote(str(req.get("text", f"requirement {i}")), 60)
        kind, status = req.get("kind", "must"), req.get("status")
        terms = [str(t) for t in req.get("terms", [])]
        if kind not in REQ_KINDS or status not in REQ_STATUSES:
            out.append(Finding("FAIL", "coverage", f"requirement {i}: kind must be must|nice and status supported|adjacent|gap"))
            continue
        if not terms:
            out.append(Finding("WARN", "coverage", f"requirement {i} {label}: no terms to look for"))
            continue
        counts = {t: term_found(t, text) for t in terms}
        stated = any(counts.values())
        if status == "gap":
            gaps += 1
            if stated:
                hit = next(t for t, n in counts.items() if n)
                out.append(Finding("WARN", "coverage", f"gap {label}: {quote(hit, 20)} appears; make sure it is not claimed"))
            continue
        tally[kind][1] += 1
        tally[kind][0] += stated
        if not stated and status == "supported" and kind == "must":
            out.append(Finding("WARN", "coverage", f"supported must-have not stated: {label} (terms: {', '.join(terms)})"))
        for term, n in counts.items():
            if n > 4:
                out.append(Finding("WARN", "coverage", f"{quote(term, 20)} appears {n} times: reads as stuffing"))
    (must_hit, must_n), (nice_hit, nice_n) = tally["must"], tally["nice"]
    out.append(Finding("PASS", "coverage", f"must-haves stated {must_hit}/{must_n}, nice-to-haves {nice_hit}/{nice_n}, gaps left out {gaps} (advisory, not a score)"))
    return out


# ---------------------------------------------------------------- check command


def guess_kind(path: Path) -> str:
    return "letter" if re.search(r"letter|cover", path.stem, re.I) else "resume"


def cmd_check(args) -> int:
    path = Path(args.file)
    if not path.exists():
        raise SystemExit(f"{path}: not found")
    src_path = path if path.suffix == ".toml" else (Path(args.source) if args.source else None)
    src = load_toml(src_path) if src_path else None
    meta = (src or {}).get("meta", {})
    kind = args.kind or meta.get("kind") or guess_kind(path)
    locale = args.locale or meta.get("locale") or "en-US"
    if args.pages is not None:
        page_limit = args.pages
    else:
        page_limit = int(meta.get("page_limit", 1 if kind == "letter" else 2))
    blocks = source_blocks(src) if src else []
    findings: list[Finding] = []
    if path.suffix == ".toml":
        ex = Extracted(source_text(blocks, inline_dates(meta)), None, exact_lines=True)
        findings.append(Finding("SKIP", "parse", "source only: render it and check the .pdf for parse, layout, and length"))
        file_path = None
    else:
        ex = extract(path)
        file_path = path
    findings += ex.findings
    findings += check_file(file_path, ex, kind, page_limit)
    text = ex.text
    if text is None:
        return report(findings, path, kind, args.json)
    if kind == "resume":
        findings += check_contact(text, locale)
        findings += check_headings(text)
        findings += check_dates(text, dt.date.today())
    if src:
        bullets = [b.text for b in blocks if b.kind == "bullet"]
        prose = "\n".join(b.text for b in blocks if b.kind in {"bullet", "text", "paragraph", "line"})
        paragraphs = [b.text for b in blocks if b.kind == "paragraph"]
    else:
        bullets = bullets_from_text(text, ex.exact_lines)
        prose = text
        paragraphs = paragraphs_from_text(text)
        if kind == "resume" and (n := lone_markers(text)) >= 2:
            findings.append(Finding("WARN", "layout", f"{n} bullet markers extract apart from their text (columns or list layout): parsers lose where bullets start"))
            if not bullets:
                bullets = inferred_bullets(text)
    findings += check_writing(prose, bullets, kind)
    if kind == "letter":
        findings += check_letter(text, paragraphs, meta, exact=bool(src))
    inventory_path = Path(args.inventory) if args.inventory else None
    if inventory_path is None and src_path and meta.get("inventory"):
        inventory_path = (src_path.parent / str(meta["inventory"])).resolve()
    if src and inventory_path:
        extra = {str(s.get("id")): {**s, "status": s.get("status", "confirmed")} for s in src.get("sources", [])}
        findings += check_claims(blocks, load_inventory(inventory_path), extra)
    elif src:
        findings.append(Finding("SKIP", "claims", "no inventory: pass --inventory or set meta.inventory"))
    else:
        findings.append(Finding("SKIP", "claims", "no source: claims are checked on resume.toml against inventory.toml"))
    if src and file_path is not None:
        findings += check_round_trip(blocks, text)
    if args.requirements:
        findings += check_coverage(Path(args.requirements), text)
    return report(findings, path, kind, args.json, ex.pages)


def report(findings: list[Finding], path: Path, kind: str, as_json: bool, pages: int | None = None) -> int:
    findings = sorted(findings, key=lambda f: LEVELS.index(f.level))
    counts = Counter(f.level for f in findings)
    failed = counts["FAIL"] > 0
    if as_json:
        print(json.dumps({"file": str(path), "kind": kind, "pages": pages, "counts": dict(counts), "findings": [asdict(f) for f in findings]}, indent=2))
        return 1 if failed else 0
    print(f"check {path.name} ({kind}{', ' + plural(pages, 'page') if pages else ''})")
    for f in findings:
        print(f"{f.level:<5} {f.check:<12} {f.message}")
    print("---")
    print(", ".join(f"{counts[level]} {level}" for level in LEVELS if counts[level]))
    return 1 if failed else 0


def cmd_text(args) -> int:
    path = Path(args.file)
    if not path.exists():
        raise SystemExit(f"{path}: not found")
    if path.suffix == ".toml":
        src = load_toml(path)
        print(source_text(source_blocks(src), inline_dates(src.get("meta", {}))))
        return 0
    ex = extract(path)
    if ex.text is None:
        for f in ex.findings:
            print(f"{f.level} {f.check}: {f.message}", file=sys.stderr)
        return 1
    print(ex.text.replace("\f", "\n--- page break ---\n").rstrip())
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_render = sub.add_parser("render", help="write a DOCX (and PDF) from a resume or letter source")
    p_render.add_argument("source")
    p_render.add_argument("--out")
    p_render.add_argument("--pdf", action="store_true", help="also convert to PDF with LibreOffice")
    p_render.set_defaults(func=cmd_render)
    p_check = sub.add_parser("check", help="check a resume or letter file")
    p_check.add_argument("file")
    p_check.add_argument("--source", help="the resume.toml or letter.toml the file was rendered from")
    p_check.add_argument("--inventory", help="inventory.toml (default: the source's meta.inventory)")
    p_check.add_argument("--requirements", help="requirements.toml for coverage")
    p_check.add_argument("--kind", choices=["resume", "letter"])
    p_check.add_argument("--pages", type=int, help="page limit (0 for none)")
    p_check.add_argument("--locale", help="e.g. en-US, en-GB, de-DE")
    p_check.add_argument("--json", action="store_true")
    p_check.set_defaults(func=cmd_check)
    p_text = sub.add_parser("text", help="print the text a parser extracts")
    p_text.add_argument("file")
    p_text.set_defaults(func=cmd_text)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
