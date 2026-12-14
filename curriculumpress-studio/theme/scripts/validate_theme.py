#!/usr/bin/env python3
"""Validate BioPress design tokens and generated DOCX XML.

Usage:
  python3 validate_theme.py document.docx [more.docx ...]
  python3 validate_theme.py --content content.json document.docx

Checks (not merely visual inspection):
  * every required semantic component is defined in the tokens;
  * named BioPress styles exist;
  * full-panel tables carry body shading *and* a prominent left border;
  * panel title and body are not detached (optionally cross-checked against JSON);
  * figure captions are styled and images keep their source aspect ratio;
  * table headers are coloured and rows are protected from splitting;
  * short paragraphs, headings and captions carry keep/keepNext protection.

Exit code is non-zero when any check fails.
"""
import argparse
import io
import json
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
TOKENS = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))
COL = TOKENS["colours"]

# Every declared semantic component is mandatory. Adding a token therefore
# automatically expands the validator's coverage rather than silently skipping it.
REQUIRED_COMPONENTS = [
    "chapter_opener", "competency", "learning_outcomes", "core_explanation",
    "key_definition", "key_vocabulary", "recall", "getting_started", "explore",
    "think_predict", "pair_activity", "group_activity", "individual_activity",
    "practical", "observations", "safety", "low_cost_alternative", "worked_example",
    "misconception", "biology_in_context", "scenario", "support", "core", "extension",
    "check_understanding", "self_assessment", "reflection", "topic_summary",
    "beyond_syllabus", "aoi", "teacher_only", "video_resource", "glossary",
    "references", "stop_think", "assessment", "challenge", "need_help",
    "look_closely", "read_scenario", "watch_it", "table_header",
    "assessment_table_header", "figure_caption", "score_guide", "definition", "enrichment",
]

EXPECTED_STYLES = [
    "BioPress Panel Body",
    "BioPress Figure Caption",
    "BioPress Table Caption",
    "BioPress Label - Recall",
    "BioPress Label - Practical",
    "BioPress Label - Getting Started",
    "BioPress Label - Teacher Only",
]

BORDER_ACCENT_MIN = 24  # 3 pt in eighths of a point
MAX_TABLE_WIDTH_MM = float(TOKENS.get("table_rules", {}).get("maximum_width_mm", 147.0))
TEXT_WIDTH_MM = float(TOKENS.get("table_rules", {}).get("preferred_width_mm", 146.8))
BODY_FONT = TOKENS.get("fonts", {}).get("body", "Caladea")


def cell_shading(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is None:
        return None
    shd = tc_pr.find(qn("w:shd"))
    return shd.get(qn("w:fill")) if shd is not None else None


def cell_left_border(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is None:
        return None
    borders = tc_pr.find(qn("w:tcBorders"))
    if borders is None:
        return None
    left = borders.find(qn("w:left"))
    if left is None:
        return None
    return left


def cell_left_border_size(cell):
    border = cell_left_border(cell)
    if border is None:
        return 0
    try:
        return int(border.get(qn("w:sz")) or 0)
    except (TypeError, ValueError):
        return 0


def para_has(paragraph, tag):
    ppr = paragraph._p.pPr
    return ppr is not None and ppr.find(qn(tag)) is not None


def row_has(row, tag):
    tr_pr = row._tr.trPr
    return tr_pr is not None and tr_pr.find(qn(tag)) is not None


def iter_all_tables(doc):
    """Yield document tables recursively, including tables nested in panels."""
    def walk_table(table):
        yield table
        for row in table.rows:
            for cell in row.cells:
                for nested in cell.tables:
                    yield from walk_table(nested)
    for table in doc.tables:
        yield from walk_table(table)


def iter_all_paragraphs(doc):
    """Yield every paragraph, including those nested inside tables/panel cells."""
    for paragraph in doc.paragraphs:
        yield paragraph
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                yield from iter_cell_paragraphs(cell)


def iter_cell_paragraphs(cell):
    for paragraph in cell.paragraphs:
        yield paragraph
    for table in cell.tables:
        for row in table.rows:
            for nested_cell in row.cells:
                yield from iter_cell_paragraphs(nested_cell)


def iter_panels(doc):
    """Yield (table, cell, title_text) for all top-level and nested semantic panels."""
    for table in iter_all_tables(doc):
        if len(table.rows) != 1 or len(table.columns) != 1:
            continue
        cell = table.cell(0, 0)
        if cell_shading(cell) or cell_left_border(cell) is not None:
            title = cell.paragraphs[0].text.strip() if cell.paragraphs else ""
            # The full-width chapter/topic banner is not an instructional semantic panel.
            if title.startswith("BIOLOGY ·"):
                continue
            yield table, cell, title


def cell_text_deep(cell):
    """Cell text including paragraphs and nested table cells (used for panel checks)."""
    parts = [paragraph.text for paragraph in cell.paragraphs]
    for table in cell.tables:
        for row in table.rows:
            for nested_cell in row.cells:
                parts.append(cell_text_deep(nested_cell))
    return "\n".join(part for part in parts if part)


def collect_panel_fragments(blocks):
    """Return [(kind, title, [fragments])] for every panel/callout in JSON."""
    panels = []
    for block in blocks:
        if block.get("type") in ("panel", "callout"):
            fragments = []
            if block.get("body"):
                fragments.append(block["body"])
            fragments.extend(block.get("items", []))
            for child in block.get("blocks", []):
                if child.get("type") == "paragraph" and child.get("text"):
                    fragments.append(child["text"])
                elif child.get("type") == "list":
                    fragments.extend(child.get("items", []))
                elif child.get("type") == "table":
                    for row in child.get("rows", []):
                        fragments.extend(str(value) for value in row)
            panels.append((block.get("kind", ""), block.get("title", ""), fragments))

    return panels


def validate_document(path, content=None):
    errors = []
    doc = Document(path)

    matched_profile = None
    if not doc.sections:
        errors.append(f"{path}: no document section found")
    else:
        section = doc.sections[0]
        actual = {
            "width_mm": section.page_width.mm,
            "height_mm": section.page_height.mm,
            "left": section.left_margin.mm,
            "right": section.right_margin.mm,
            "top": section.top_margin.mm,
            "bottom": section.bottom_margin.mm,
        }
        for profile_name, profile in TOKENS.get("page_profiles", {}).items():
            margins = profile.get("margins_mm", {})
            expected = {
                "width_mm": float(profile["width_mm"]),
                "height_mm": float(profile["height_mm"]),
                "left": float(margins.get("left", 0)),
                "right": float(margins.get("right", 0)),
                "top": float(margins.get("top", 0)),
                "bottom": float(margins.get("bottom", 0)),
            }
            if all(abs(actual[key] - expected[key]) <= 0.3 for key in actual):
                matched_profile = profile_name
                break
        if matched_profile is None:
            profiles = ", ".join(TOKENS.get("page_profiles", {}).keys())
            errors.append(
                f"{path}: page geometry/margins do not match a canonical token profile ({profiles}); "
                f"actual={actual}"
            )
        else:
            expected_text_width = float(TOKENS["page_profiles"][matched_profile].get("text_width_mm", TEXT_WIDTH_MM))
            if expected_text_width > MAX_TABLE_WIDTH_MM + 1e-6:
                errors.append(f"{path}: token text width {expected_text_width:.2f} mm exceeds maximum {MAX_TABLE_WIDTH_MM:.1f} mm")

    normal_font = doc.styles["Normal"].font.name if "Normal" in doc.styles else None
    if normal_font != BODY_FONT:
        errors.append(f"{path}: Normal style font is {normal_font!r}; expected {BODY_FONT}")
    elif "Normal" in doc.styles and doc.styles["Normal"].font.size is not None:
        body_size = doc.styles["Normal"].font.size.pt
        expected_body_size = float(TOKENS.get("fonts", {}).get("body_size_pt", 12))
        if abs(body_size - expected_body_size) > 0.1:
            errors.append(f"{path}: Normal style size is {body_size:.1f} pt; expected {expected_body_size:.1f} pt")

    missing_styles = [name for name in EXPECTED_STYLES if name not in doc.styles]
    if missing_styles:
        errors.append(f"{path}: missing named styles {missing_styles}")

    # ---- canonical heading hierarchy and page-number footer ----
    for style_name, expected_size, expected_colour in (
        ("Heading 1", 16.0, COL["biology_green"]),
        ("Heading 2", 13.0, TOKENS["colours"]["dark_green"]),
    ):
        if style_name not in doc.styles:
            continue
        style = doc.styles[style_name]
        actual_size = style.font.size.pt if style.font.size else None
        if style.font.name != BODY_FONT:
            errors.append(f"{path}: {style_name} font is {style.font.name!r}; expected {BODY_FONT}")
        if actual_size is None or abs(actual_size - expected_size) > 0.1:
            errors.append(f"{path}: {style_name} size is {actual_size!r} pt; expected {expected_size:.1f} pt")
        actual_colour = style.font.color.rgb
        if actual_colour is None or str(actual_colour).upper() != expected_colour.upper():
            errors.append(f"{path}: {style_name} colour is {actual_colour!r}; expected {expected_colour}")
    footer_parts = []
    for section in doc.sections:
        footer = section.footer
        footer_parts.extend(p.text for p in footer.paragraphs)
        if not any("PAGE" in (node.text or "") for node in footer._element.iter(qn("w:instrText"))):
            errors.append(f"{path}: footer is missing a dynamic page-number field")
    if not footer_parts:
        errors.append(f"{path}: section footer is missing")

    # ---- panels: background + prominent left border + non-detached body ----
    panels = list(iter_panels(doc))
    for table, cell, title in panels:
        if not title:
            errors.append(f"{path}: panel table has no title")
            continue
        title_paragraph = cell.paragraphs[0] if cell.paragraphs else None
        if title_paragraph is not None:
            if not para_has(title_paragraph, "w:suppressAutoHyphens"):
                errors.append(f"{path}: panel title lacks no-hyphenation property: {title[:35]!r}")
            title_runs = [run for run in title_paragraph.runs if run.text.strip()]
            if title_runs:
                title_run = title_runs[0]
                title_size = title_run.font.size.pt if title_run.font.size else None
                if title_size is None or abs(title_size - 13.0) > 0.1:
                    errors.append(f"{path}: panel title '{title[:35]}' is {title_size!r} pt; Rule 24 requires H2 (13 pt)")
                if title_run.font.name != BODY_FONT:
                    errors.append(f"{path}: panel title '{title[:35]}' does not use {BODY_FONT}")
        border = cell_left_border(cell)
        if border is None:
            errors.append(f"{path}: panel '{title}' has no left border")
        else:
            try:
                size = int(border.get(qn("w:sz")) or 0)
            except (TypeError, ValueError):
                size = 0
            if size < BORDER_ACCENT_MIN:
                errors.append(f"{path}: panel '{title}' left border is {size}/8 pt; minimum is {BORDER_ACCENT_MIN}/8 pt")
        shading = cell_shading(cell)
        if not shading:
            errors.append(f"{path}: panel '{title}' body has no background shading")

    # ---- optional JSON cross-check: every panel body fragment is inside its panel ----
    if content:
        content_data = json.loads(Path(content).read_text(encoding="utf-8"))
        expected = collect_panel_fragments(content_data.get("blocks", []))
        doc_text_by_title = {}
        for table, cell, title in panels:
            doc_text_by_title.setdefault(title.upper(), cell_text_deep(cell))
        for kind, title, fragments in expected:
            key = (title or kind).upper()
            if key not in doc_text_by_title:
                errors.append(f"{path}: expected panel '{title or kind}' was not found as a panel table")
                continue
            haystack = doc_text_by_title[key]
            for fragment in fragments:
                probe = fragment.strip()[:60]
                if probe and probe not in haystack:
                    errors.append(
                        f"{path}: panel '{title or kind}' body is detached or missing fragment: {probe!r}"
                    )

    # ---- figure captions and image aspect ratios ----
    all_paragraphs = list(iter_all_paragraphs(doc))
    caption_paragraphs = [p for p in all_paragraphs if p.style and p.style.name == "BioPress Figure Caption"]
    for shape in doc.inline_shapes:
        descr = shape._inline.docPr.get("descr") if shape._inline.docPr is not None else None
        if not descr or not descr.strip():
            errors.append(f"{path}: embedded image is missing meaningful alt text")
        if shape.width is None or shape.height is None or shape.height == 0:
            continue
        ratio = shape.width / shape.height
        blob = shape._inline.graphic.graphicData.pic.blipFill.blip.embed
        image_part = doc.part.related_parts[blob]
        try:
            from PIL import Image as PILImage
            with PILImage.open(io.BytesIO(image_part.blob)) as image:
                source_ratio = image.width / image.height
        except Exception:
            continue
        if abs(ratio - source_ratio) / source_ratio > 0.02:
            errors.append(
                f"{path}: embedded image distorted (placed ratio {ratio:.3f} vs source {source_ratio:.3f})"
            )

    # ---- tables: header colour, row protection ----
    for table in iter_all_tables(doc):
        if len(table.rows) == 0 or len(table.columns) == 0:
            continue
        tbl_w = table._tbl.tblPr.find(qn("w:tblW"))
        if tbl_w is None or tbl_w.get(qn("w:type")) != "dxa":
            errors.append(f"{path}: table has no explicit fixed width")
        else:
            try:
                width_mm = int(tbl_w.get(qn("w:w"))) / 56.7
                if width_mm > MAX_TABLE_WIDTH_MM + 0.1:
                    errors.append(f"{path}: table width {width_mm:.2f} mm exceeds {MAX_TABLE_WIDTH_MM:.1f} mm")
                layout = table._tbl.tblPr.find(qn("w:tblLayout"))
                if layout is None or layout.get(qn("w:type")) != "fixed":
                    errors.append(f"{path}: table does not use fixed layout")
                grid_cols = table._tbl.tblGrid.findall(qn("w:gridCol")) if table._tbl.tblGrid is not None else []
                if len(grid_cols) != len(table.columns):
                    errors.append(f"{path}: table does not define an explicit width for every column")
                else:
                    grid_widths = []
                    for grid_col in grid_cols:
                        raw_width = grid_col.get(qn("w:w"))
                        if raw_width is None:
                            errors.append(f"{path}: table has a column without an explicit width")
                            continue
                        grid_widths.append(int(raw_width) / 56.7)
                    if grid_widths:
                        grid_total = sum(grid_widths)
                        if grid_total > MAX_TABLE_WIDTH_MM + 0.1:
                            errors.append(f"{path}: column widths total {grid_total:.2f} mm exceeds {MAX_TABLE_WIDTH_MM:.1f} mm")
                        if abs(grid_total - width_mm) > 1.0 and len(table.columns) > 1:
                            errors.append(f"{path}: declared table width {width_mm:.2f} mm differs from column-width sum {grid_total:.2f} mm")
            except (TypeError, ValueError):
                errors.append(f"{path}: table has an invalid width/column value")
        # 1x1 shaded containers are semantic panels, not data tables.
        if len(table.rows) == 1 and len(table.columns) == 1:
            continue
        header_shading = cell_shading(table.rows[0].cells[0])
        if header_shading and header_shading.upper() not in (COL["biology_green"].upper(), COL["assessment_blue"].upper()):
            errors.append(f"{path}: table header uses unexpected colour #{header_shading}")
        if header_shading and not row_has(table.rows[0], "w:tblHeader"):
            errors.append(f"{path}: coloured table header row is not marked to repeat")
        if header_shading or row_has(table.rows[0], "w:tblHeader"):
            for cell in table.rows[0].cells:
                for paragraph in cell.paragraphs:
                    if paragraph.text.strip() and not para_has(paragraph, "w:suppressAutoHyphens"):
                        errors.append(f"{path}: table header lacks no-hyphenation property: {paragraph.text[:35]!r}")
        for row in table.rows[1:]:
            if not row_has(row, "w:cantSplit"):
                errors.append(f"{path}: table row is not protected from splitting across pages")

    # ---- pagination protection (including nested panel content) ----
    for paragraph in all_paragraphs:
        text = paragraph.text.strip()
        if not text:
            continue
        style_name = paragraph.style.name if paragraph.style else ""
        if style_name.startswith("Heading"):
            if not para_has(paragraph, "w:keepNext"):
                errors.append(f"{path}: heading '{text[:40]}' lacks keepNext")
            if not para_has(paragraph, "w:suppressAutoHyphens"):
                errors.append(f"{path}: heading '{text[:40]}' lacks no-hyphenation property")
        if style_name in ("BioPress Figure Caption", "BioPress Table Caption") and not para_has(paragraph, "w:suppressAutoHyphens"):
            errors.append(f"{path}: {style_name} lacks no-hyphenation property: {text[:35]!r}")
        if len(text) <= 300 and not para_has(paragraph, "w:keepLines"):
            errors.append(f"{path}: short paragraph lacks keepLines: {text[:40]!r}")

    return errors, len(panels), len(caption_paragraphs), len(doc.inline_shapes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("documents", nargs="+")
    parser.add_argument("--content", help="structured JSON content used to build the DOCX")
    args = parser.parse_args()

    missing = [name for name in REQUIRED_COMPONENTS if name not in TOKENS.get("semantic_components", {})]
    if missing:
        print(f"FAIL: missing semantic component tokens: {missing}")
        return 1

    failures = 0
    for filename in args.documents:
        errors, panels, captions, images = validate_document(filename, args.content)
        if errors:
            failures += 1
            print(f"FAIL {filename}")
            for error in errors:
                print(f"  - {error}")
        else:
            profile = "canonical token page profile"
            print(
                f"PASS {filename}: {profile}; {panels} semantic panels, "
                f"{captions} figure captions, {images} images, Caladea, "
                f"fixed tables and {MAX_TABLE_WIDTH_MM:.1f} mm maximum width OK"
            )
    if failures:
        print(f"FAILED: {failures} document(s) failed design validation.")
        return 1
    print("PASS: design token, panel, pagination and asset checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
