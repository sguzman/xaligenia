#!/usr/bin/env python3
"""Build local editions from Markdown. Requires Pandoc and ReportLab."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from functools import partial
from uuid import NAMESPACE_URL, uuid5
from xml.sax.saxutils import escape, quoteattr

import reportlab
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Preformatted,
                                ListFlowable, ListItem)

ROOT = Path(__file__).resolve().parents[2]


def inline(items):
    result = []
    for item in items:
        kind, value = item["t"], item.get("c")
        if kind == "Str":
            result.append(escape(value))
        elif kind in ("Space", "SoftBreak"):
            result.append(" ")
        elif kind == "LineBreak":
            result.append("<br/>")
        elif kind in ("Emph", "Strong", "Superscript", "Subscript"):
            tag = {"Emph": "i", "Strong": "b", "Superscript": "super",
                   "Subscript": "sub"}[kind]
            result.append(f"<{tag}>{inline(value)}</{tag}>")
        elif kind == "Quoted":
            quote_type, contents = value
            marks = {"SingleQuote": ("‘", "’"), "DoubleQuote": ("“", "”")}
            if quote_type["t"] not in marks:
                raise ValueError("Unsupported quotation type")
            left, right = marks[quote_type["t"]]
            result.append(left + inline(contents) + right)
        elif kind == "Code":
            result.append(escape(value[1]))
        elif kind == "Link":
            url = value[2][0]
            if not url.startswith(("https://", "http://", "mailto:", "#")):
                raise ValueError("Unsupported link target")
            result.append("<link href=" + quoteattr(url) + ">" + inline(value[1]) + "</link>")
        else:
            raise ValueError(f"Unsupported inline: {kind}")
    return "".join(result)


def flow(blocks, styles):
    result = []
    for block in blocks:
        kind, value = block["t"], block.get("c")
        if kind in ("Para", "Plain"):
            result.extend([Paragraph(inline(value), styles["body"]), Spacer(1, 6)])
        elif kind == "Header":
            level, _, contents = value
            result.append(Paragraph(inline(contents), styles["h" + str(min(level, 3))]))
        elif kind == "CodeBlock":
            result.append(Preformatted(value[1], styles["code"]))
        elif kind == "BlockQuote":
            result.extend(flow(value, styles))
        elif kind in ("BulletList", "OrderedList"):
            entries = value if kind == "BulletList" else value[1]
            items = [ListItem(flow(entry, styles)) for entry in entries]
            start = "bullet" if kind == "BulletList" else value[0][0]
            result.append(ListFlowable(items, bulletType="bullet" if kind == "BulletList" else "1",
                                       start=start, leftIndent=18))
        elif kind == "HorizontalRule":
            result.append(Spacer(1, 12))
        else:
            raise ValueError(f"Unsupported block: {kind}")
    return result


def pdf(blocks, path, title, size, margin):
    fontdir = Path(__import__("reportlab").__file__).parent / "fonts"
    for name, file in (("Vera", "Vera.ttf"), ("Vera-Bold", "VeraBd.ttf"),
                       ("Vera-Italic", "VeraIt.ttf"), ("Vera-BoldItalic", "VeraBI.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(fontdir / file)))
    pdfmetrics.registerFontFamily("Vera", normal="Vera", bold="Vera-Bold",
                                  italic="Vera-Italic", boldItalic="Vera-BoldItalic")
    styles = {"body": ParagraphStyle("body", fontName="Vera", fontSize=10.5, leading=15,
                                     alignment=TA_LEFT),
              "code": ParagraphStyle("code", fontName="Courier", fontSize=8, leading=11)}
    for level, points in ((1, 20), (2, 15), (3, 12)):
        styles["h" + str(level)] = ParagraphStyle("h" + str(level), fontName="Vera-Bold",
                            fontSize=points, leading=points * 1.25, spaceBefore=12,
                            spaceAfter=8, keepWithNext=True)
    doc = SimpleDocTemplate(str(path), pagesize=size, title=title, author="", invariant=1,
                            leftMargin=margin, rightMargin=margin,
                            topMargin=margin, bottomMargin=margin)
    def footer(page, _doc):
        page.setFont("Vera", 8)
        page.setFillColor(colors.grey)
        page.drawCentredString(size[0] / 2, margin / 2, str(_doc.page))
    doc.build(flow(blocks, styles), onFirstPage=footer, onLaterPages=footer,
              canvasmaker=partial(canvas.Canvas, invariant=1))


def build(source, output, title, language, epoch):
    source, output = source.resolve(), output.resolve()
    approved = {ROOT / "books" / lang / "manuscript" for lang in ("en", "es")}
    if (source.is_relative_to(ROOT) and source not in approved) or output.is_relative_to(ROOT):
        raise ValueError("Use an approved manuscript directory and build outside the repository.")
    if not source.is_dir() or output.exists() or epoch < 0:
        raise ValueError("Source must exist, output must be new, and epoch nonnegative.")
    chapters = sorted(source.glob("*.md"))
    if not chapters or any(not p.resolve().is_relative_to(source) for p in chapters):
        raise ValueError("Provide local Markdown chapters in the source directory.")
    if not shutil.which("pandoc"):
        raise ValueError("Missing dependency: pandoc")
    digest = hashlib.sha256()
    for chapter in chapters:
        name = chapter.name.encode()
        data = chapter.read_bytes()
        digest.update(len(name).to_bytes(8, "big") + name + len(data).to_bytes(8, "big") + data)
    date = datetime.fromtimestamp(epoch, timezone.utc).date().isoformat()
    metadata = {"title": title, "lang": language, "date": date,
                "identifier": "urn:uuid:" + str(uuid5(NAMESPACE_URL, digest.hexdigest()))}
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(epoch), TZ="UTC")
    common = ["pandoc", "--from=markdown", *map(str, chapters)]
    ast = json.loads(subprocess.check_output(common + ["--to=json"], env=env))
    # Render only supported structures. Reject images and raw markup before EPUB generation.
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        work = Path(tmp)
        stage = work / "editions"
        stage.mkdir()
        pdf(ast["blocks"], stage / "book.pdf", title, A4, 0.8 * inch)
        pdf(ast["blocks"], stage / "print-6x9.pdf", title, (6 * inch, 9 * inch), 0.85 * inch)
        meta = work / "metadata.json"
        meta.write_text(json.dumps(metadata), encoding="utf-8")
        subprocess.run(common + ["--standalone", "--toc", "--to=epub3",
                       "--metadata-file", str(meta), "--output", str(stage / "book.epub")],
                       env=env, check=True)
        (stage / "build.json").write_text(json.dumps({
            "metadata": metadata, "source_sha256": digest.hexdigest(),
            "source_date_epoch": epoch, "chapter_order": [p.name for p in chapters],
            "reportlab_version": reportlab.Version,
            "pandoc_version": subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0],
            "print_note": "6x9 interior layout; printer-specific preflight required."
        }, indent=2) + "\n", encoding="utf-8")
        stage.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--language", required=True)
    parser.add_argument("--epoch", required=True, type=int)
    args = parser.parse_args()
    try:
        build(args.source, args.output, args.title, args.language, args.epoch)
    except (ValueError, OSError, subprocess.CalledProcessError, OverflowError) as error:
        parser.exit(1, f"Build failed: {error}\n")


if __name__ == "__main__":
    main()
