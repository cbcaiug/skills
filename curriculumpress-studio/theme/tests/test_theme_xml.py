#!/usr/bin/env python3
"""XML-level regression tests for the BioPress theme builder and validator.

Run from the Skill root:
  python3 theme/tests/test_theme_xml.py
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import zipfile

from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT.parent
SCRIPTS = ROOT / "scripts"
SAMPLE = ROOT / "samples/biopress-component-specimen.json"
PY = sys.executable

failures = []


def check(condition, message):
    if not condition:
        failures.append(message)


def cell_shading(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is None:
        return None
    shd = tc_pr.find(qn("w:shd"))
    return shd.get(qn("w:fill")) if shd is not None else None


def left_border_size(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is None:
        return None
    borders = tc_pr.find(qn("w:tcBorders"))
    if borders is None:
        return None
    left = borders.find(qn("w:left"))
    if left is None:
        return None
    return int(left.get(qn("w:sz")) or 0)


def has_tag(paragraph, tag):
    ppr = paragraph._p.pPr
    return ppr is not None and ppr.find(qn(tag)) is not None


def row_tag(row, tag):
    tr_pr = row._tr.trPr
    return tr_pr is not None and tr_pr.find(qn(tag)) is not None


def test_specimen():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "specimen.docx"
        subprocess.run(
            [PY, str(SCRIPTS / "build_docx.py"), "--input", str(SAMPLE), "--output", str(out)],
            check=True,
            capture_output=True,
        )
        doc = Document(out)
        panels = []
        for table in doc.tables:
            if len(table.rows) == 1 and len(table.columns) == 1:
                cell = table.cell(0, 0)
                if cell_shading(cell) and (left_border_size(cell) or 0) >= 24:
                    panels.append((table, cell))

        check(len(panels) >= 25, f"expected many semantic panels, found {len(panels)}")
        for table, cell in panels:
            check(cell_shading(cell), "panel body has no background shading")
            check((left_border_size(cell) or 0) >= 24, "panel left border is below 3 pt")

        # Body fragments must live inside the panel, not after it.
        content = json.loads(SAMPLE.read_text(encoding="utf-8"))
        panel_text = "\n".join(
            c.text + "\n" + "\n".join(t.cell(0, 0).text for t in c.tables)
            for _, c in panels
        )
        for block in content["blocks"]:
            if block.get("type") != "panel":
                continue
            for child in block.get("blocks", []):
                if child.get("type") == "paragraph" and child.get("text"):
                    probe = child["text"][:50]
                    check(probe in panel_text, f"detached panel content: {probe!r}")

        # Pagination protection.
        for paragraph in doc.paragraphs:
            if paragraph.style and paragraph.style.name.startswith("Heading") and paragraph.text.strip():
                check(has_tag(paragraph, "w:keepNext"), f"heading lacks keepNext: {paragraph.text[:30]!r}")
        for table in doc.tables:
            if len(table.rows) < 2:
                continue
            check(row_tag(table.rows[0], "w:tblHeader"), "table header is not marked to repeat")
            for row in table.rows[1:]:
                check(row_tag(row, "w:cantSplit"), "table row is not marked cantSplit")

        # Image aspect ratio and required alt text.
        for shape in doc.inline_shapes:
            descr = shape._inline.docPr.get("descr") if shape._inline.docPr is not None else None
            check(bool(descr and descr.strip()), "image missing alt text")
            blob = shape._inline.graphic.graphicData.pic.blipFill.blip.embed
            part = doc.part.related_parts[blob]
            from PIL import Image as PILImage
            import io
            with PILImage.open(io.BytesIO(part.blob)) as image:
                source = image.width / image.height
            placed = shape.width / shape.height
            check(abs(placed - source) / source < 0.02, "image aspect ratio was distorted")

        # Every table declares a fixed width no greater than 147 mm.
        for table in doc.tables:
            tbl_w = table._tbl.tblPr.find(qn("w:tblW"))
            check(tbl_w is not None and tbl_w.get(qn("w:type")) == "dxa", "table width is not explicit/fixed")
            if tbl_w is not None and tbl_w.get(qn("w:w")):
                check(int(tbl_w.get(qn("w:w"))) / 56.7 <= 147.1, "table exceeds 147 mm")

        result = subprocess.run(
            [PY, str(SCRIPTS / "validate_theme.py"), "--content", str(SAMPLE), str(out)],
            capture_output=True,
            text=True,
        )
        check(result.returncode == 0, f"validator rejected the specimen:\n{result.stdout}\n{result.stderr}")



def test_current_authoring_templates():
    """The shipped learner/teacher masters and native template files use Rule 24 formats."""
    word = ROOT / "templates/word"
    libre = ROOT / "templates/libreoffice"
    required_word = [
        word / "BioPress_Authoring_Master.docx",
        word / "BioPress_Authoring_Master.dotx",
        word / "BioPress_Teacher_Resource_Master.docx",
        word / "BioPress_Teacher_Resource_Master.dotx",
    ]
    required_lo = [
        libre / "BioPress_Authoring_Master.odt",
        libre / "BioPress_Authoring_Master.ott",
        libre / "BioPress_Teacher_Resource_Master.odt",
        libre / "BioPress_Teacher_Resource_Master.ott",
    ]

    check(not list(word.glob("*_A4.*")), "A4 authoring masters must not be shipped; Rule 24 book trim is canonical")
    check(not list(libre.glob("*_A4.*")), "A4 LibreOffice masters must not be shipped; Rule 24 book trim is canonical")

    for path in required_word + required_lo:
        check(path.is_file(), f"missing current authoring template: {path.relative_to(ROOT)}")
        if not path.is_file():
            continue
        with zipfile.ZipFile(path) as archive:
            check(archive.testzip() is None, f"invalid ZIP/OOXML package: {path.name}")
            if path.suffix == ".dotx":
                content_types = archive.read("[Content_Types].xml")
                check(b"wordprocessingml.template.main+xml" in content_types,
                      f"DOTX has incorrect main content type: {path.name}")
            if path.suffix in (".odt", ".ott"):
                check("mimetype" in archive.namelist(), f"ODF package missing mimetype: {path.name}")
                mime = archive.read("mimetype")
                if path.suffix == ".ott":
                    check(mime == b"application/vnd.oasis.opendocument.text-template",
                          f"OTT has incorrect mimetype: {path.name}")
                else:
                    check(mime == b"application/vnd.oasis.opendocument.text",
                          f"ODT has incorrect mimetype: {path.name}")

    for path in (
        word / "BioPress_Authoring_Master.docx",
        word / "BioPress_Teacher_Resource_Master.docx",
    ):
        if path.is_file():
            result = subprocess.run(
                [PY, str(SCRIPTS / "validate_theme.py"), str(path)],
                capture_output=True, text=True,
            )
            check(result.returncode == 0, f"template failed Rule 24 validation: {path.name}\n{result.stdout}\n{result.stderr}")

    pdf = ROOT / "templates/pdf/BioPress_Design_Specimen.pdf"
    specimen_docx = ROOT / "templates/pdf/BioPress_Design_Specimen.docx"
    check(pdf.is_file() and pdf.stat().st_size > 10_000, "missing or empty fixed PDF design specimen")
    check(specimen_docx.is_file(), "missing editable DOCX design specimen")


def test_detached_panel_is_rejected():
    """A shaded title cell with the body outside the panel must fail validation."""
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.docx"
        doc = Document()
        table = doc.add_table(rows=1, cols=1)
        cell = table.cell(0, 0)
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), "E8F3F1")
        tc_pr.append(shd)
        borders = OxmlElement("w:tcBorders")
        left = OxmlElement("w:left")
        left.set(qn("w:val"), "single")
        left.set(qn("w:sz"), "24")
        left.set(qn("w:color"), "247E83")
        borders.append(left)
        tc_pr.append(borders)
        cell.paragraphs[0].add_run("GETTING STARTED")
        # body deliberately outside the shaded container
        doc.add_paragraph("This body should have been inside the panel.")
        doc.save(bad)

        content = Path(tmp) / "bad.json"
        content.write_text(json.dumps({
            "blocks": [{
                "type": "panel",
                "kind": "getting_started",
                "title": "GETTING STARTED",
                "blocks": [{"type": "paragraph", "text": "This body should have been inside the panel."}],
            }]
        }), encoding="utf-8")

        result = subprocess.run(
            [PY, str(SCRIPTS / "validate_theme.py"), "--content", str(content), str(bad)],
            capture_output=True,
            text=True,
        )
        check(result.returncode != 0, "validator accepted a detached panel body")


def test_width_and_title_guards():
    sys.path.insert(0, str(SCRIPTS))
    from house_style_builder import Book
    book = Book("test footer")
    try:
        book.table("X", "Over-width table", ["A", "B"], [["1", "2"]], [80, 70])
    except ValueError:
        pass
    else:
        check(False, "builder accepted an over-width table")
    try:
        book.banner("BIOLOGY", "Two\nline topic title", "Subtitle")
    except ValueError:
        pass
    else:
        check(False, "builder accepted a multi-line fixed topic title")
    try:
        book.figure(str(ROOT / "samples/assets/F-TEST-01.png"), "T-1", "test", 80)
    except ValueError:
        pass
    else:
        check(False, "builder accepted a figure without alt text")


def test_a4_profile():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "a4.docx"
        subprocess.run(
            [PY, str(SCRIPTS / "build_docx.py"), "--input", str(SAMPLE), "--output", str(out),
             "--page-profile", "a4_working_proof"],
            check=True, capture_output=True,
        )
        doc = Document(out)
        section = doc.sections[0]
        check(abs(section.page_width.mm - 210.0) < 0.3, "A4 profile page width is incorrect")
        check(abs(section.page_height.mm - 297.0) < 0.3, "A4 profile page height is incorrect")
        check(abs(section.left_margin.mm - 31.6) < 0.3, "A4 profile left margin is incorrect")
        result = subprocess.run(
            [PY, str(SCRIPTS / "validate_theme.py"), str(out)],
            capture_output=True, text=True,
        )
        check(result.returncode == 0, f"validator rejected A4 profile:\n{result.stdout}\n{result.stderr}")


def test_json_adapter_rejects_overwidth_table():
    with tempfile.TemporaryDirectory() as tmp:
        payload = Path(tmp) / "wide.json"
        out = Path(tmp) / "wide.docx"
        payload.write_text(json.dumps({
            "metadata": {"title": "Width test"},
            "blocks": [{
                "type": "table", "caption": "Over-width", "headers": ["A", "B"],
                "rows": [["1", "2"]], "widths_mm": [80, 70]
            }]
        }), encoding="utf-8")
        result = subprocess.run(
            [PY, str(SCRIPTS / "build_docx.py"), "--input", str(payload), "--output", str(out)],
            capture_output=True, text=True,
        )
        check(result.returncode != 0, "JSON adapter silently shrank an over-width table")
        check("redesign/split the table" in (result.stderr + result.stdout),
              "JSON adapter does not explain the over-width table correction")



def main():
    test_specimen()
    test_current_authoring_templates()
    test_detached_panel_is_rejected()
    test_width_and_title_guards()
    test_a4_profile()
    test_json_adapter_rejects_overwidth_table()
    if failures:
        print(f"FAILED: {len(failures)} XML regression check(s)")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("PASS: DOCX XML regression checks (panels, borders, detachment, pagination, images).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
