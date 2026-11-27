#!/usr/bin/env python3
"""Build a CurriculumPress Biology DOCX from structured JSON.

Usage:
  python3 build_docx.py --input content.json --output output.docx [--page-profile working_proof]

Supported top-level blocks:
  heading, paragraph, list, table, figure, figure_placeholder, panel, callout,
  video, link, page_break, spacer, chapter_opener

`panel` (and its legacy alias `callout`) supports nested `blocks`, so a semantic
component can contain paragraphs, sub-headings, lists, tables, figures, links and
video references.  The whole panel body is rendered inside the shaded container
with a prominent left accent border, not just the title.
"""
import argparse
import json
from pathlib import Path

from docx import Document
from docx.shared import Mm, Pt, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = Path(__file__).resolve().parents[1]
TOK = json.loads((HERE / "tokens/design-tokens.json").read_text(encoding="utf-8"))
C = TOK["colours"]
COMPONENTS = TOK["semantic_components"]
FONTS = TOK.get("fonts", {})
PAG = TOK.get("pagination", {})

ACCENT_BORDER_EIGHTHS = 20  # 2.5 pt in eighths of a point
SUBTLE_BORDER_EIGHTHS = 3   # 0.375 pt


def color(value):
    return RGBColor.from_string(value)


def shade(cell, fill):
    props = cell._tc.get_or_add_tcPr()
    element = props.find(qn("w:shd"))
    if element is None:
        element = OxmlElement("w:shd")
        props.append(element)
    element.set(qn("w:val"), "clear")
    element.set(qn("w:color"), "auto")
    element.set(qn("w:fill"), fill)


def set_cell_borders(cell, accent, background=None, left_only=False):
    """Left border prominent; other borders subtle (or none for rule-only)."""
    props = cell._tc.get_or_add_tcPr()
    borders = props.first_child_found_in("w:tcBorders")
    if borders is not None:
        props.remove(borders)
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "bottom", "left", "right"):
        element = OxmlElement(f"w:{edge}")
        if edge == "left":
            element.set(qn("w:val"), "single")
            element.set(qn("w:sz"), str(ACCENT_BORDER_EIGHTHS))
            element.set(qn("w:color"), accent)
        elif left_only:
            element.set(qn("w:val"), "nil")
        else:
            element.set(qn("w:val"), "single")
            element.set(qn("w:sz"), str(SUBTLE_BORDER_EIGHTHS))
            element.set(qn("w:color"), C["border"])
        element.set(qn("w:space"), "0")
        borders.append(element)
    props.append(borders)


def set_cell_margins(cell, top=120, start=170, bottom=120, end=170):
    props = cell._tc.get_or_add_tcPr()
    margins = props.first_child_found_in("w:tcMar")
    if margins is not None:
        props.remove(margins)
    margins = OxmlElement("w:tcMar")
    for edge, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:w"), str(value))
        element.set(qn("w:type"), "dxa")
        margins.append(element)
    props.append(margins)


def keep(paragraph, with_next=False):
    props = paragraph._p.get_or_add_pPr()
    if PAG.get("keep_short_paragraphs_together", True):
        props.append(OxmlElement("w:keepLines"))
    if with_next:
        props.append(OxmlElement("w:keepNext"))


def no_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:cantSplit")) is None:
        tr_pr.append(OxmlElement("w:cantSplit"))


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:tblHeader")) is None:
        tr_pr.append(OxmlElement("w:tblHeader"))


def shade_paragraph(paragraph, fill):
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def add_hyperlink(paragraph, text, url):
    relationship = paragraph.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    colour = OxmlElement("w:color")
    colour.set(qn("w:val"), C["learning_teal"])
    props.append(colour)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    props.append(underline)
    run.append(props)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def panel_variant(kind):
    component = COMPONENTS.get(kind, COMPONENTS["core_explanation"])
    style = (component.get("style") or "").lower()
    background = C[component["background"]]
    accent = C[component["accent"]]
    if kind == "chapter_opener":
        return "fill", background, accent
    if "title band" in style:
        return "title_band", background, accent
    if "left rule" in style or "side rule" in style:
        return "rule", C["paper"], accent
    if component["background"] in ("paper", "white"):
        return "rule", C["paper"], accent
    return "full", background, accent


def style_named_paragraph(paragraph, style_name):
    try:
        paragraph.style = style_name
    except KeyError:
        pass


def setup_document(doc, profile_name):
    profile = TOK["page_profiles"][profile_name]
    section = doc.sections[0]
    section.page_width = Mm(profile["width_mm"])
    section.page_height = Mm(profile["height_mm"])
    section.top_margin = Mm(16)
    section.bottom_margin = Mm(17)
    section.left_margin = Mm(18)
    section.right_margin = Mm(16)

    normal = doc.styles["Normal"]
    normal.font.name = FONTS.get("body", "Arial")
    normal.font.size = Pt(FONTS.get("body_size_pt", 10.5))
    normal.font.color.rgb = color(C["ink"])
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.widow_control = True

    for name, size, colour in (
        ("Title", 28, C["biology_green"]),
        ("Heading 1", 19, C["biology_green"]),
        ("Heading 2", 14, C["learning_teal"]),
        ("Heading 3", 11.5, C["biology_green"]),
    ):
        style = doc.styles[name]
        style.font.name = FONTS.get("body", "Arial")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = color(colour)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.keep_together = True
        style.paragraph_format.space_before = Pt(10)
        style.paragraph_format.space_after = Pt(5)

    named_styles = [
        ("BioPress Panel Body", FONTS.get("body_size_pt", 10.5), False, C["ink"]),
        ("BioPress Figure Caption", FONTS.get("caption_size_pt", 8.5), False, C["muted"]),
        ("BioPress Table Caption", FONTS.get("caption_size_pt", 8.5), True, C["biology_green"]),
        ("BioPress Table Header - Biology", FONTS.get("caption_size_pt", 8.5), True, C["white"]),
        ("BioPress Table Header - Assessment", FONTS.get("caption_size_pt", 8.5), True, C["white"]),
    ]
    for component_name, component in COMPONENTS.items():
        named_styles.append(
            (f"BioPress Label - {component_name.replace('_', ' ').title()}", 8, True, C[component["accent"]])
        )
    for style_name, style_size, is_bold, style_colour in named_styles:
        style = doc.styles[style_name] if style_name in doc.styles else doc.styles.add_style(style_name, WD_STYLE_TYPE.PARAGRAPH)
        style.font.name = FONTS.get("body", "Arial")
        style.font.size = Pt(style_size)
        style.font.bold = is_bold
        style.font.color.rgb = color(style_colour)
        style.paragraph_format.space_after = Pt(3)
        style.paragraph_format.keep_together = True

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run("CURRICULUMPRESS  |  BIOLOGY")
    run.bold = True
    run.font.size = Pt(8)
    run.font.color.rgb = color(C["biology_green"])

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("BIOLOGY COURSEBOOK  •  ")
    run.font.size = Pt(8)
    run.font.color.rgb = color(C["muted"])
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)


# ---------------------------------------------------------------------------
# Nested block rendering (works inside a panel cell or at document level)
# ---------------------------------------------------------------------------
def add_paragraph_to(container, text, style_name="BioPress Panel Body", bold=False, italic=False,
                     size=None, colour=None, align=None, keep_next=False):
    paragraph = container.add_paragraph()
    if style_name:
        style_named_paragraph(paragraph, style_name)
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    if colour:
        run.font.color.rgb = colour
    if align is not None:
        paragraph.alignment = align
    keep(paragraph, keep_next)
    return paragraph


def add_list_to(container, items, ordered, style_prefix=""):
    for index, item in enumerate(items, start=1):
        if ordered:
            # Manual numbering restarts at 1 for every list and avoids Word
            # continuing numbering across unrelated panels.
            paragraph = container.add_paragraph()
            paragraph.paragraph_format.left_indent = Pt(18)
            paragraph.paragraph_format.first_line_indent = Pt(-18)
            text = f"{index}.  {item}"
        else:
            paragraph = container.add_paragraph(style="List Bullet")
            text = item
        run = paragraph.add_run(text)
        run.font.name = FONTS.get("body", "Arial")
        run.font.size = Pt(FONTS.get("body_size_pt", 10.5))
        run.font.color.rgb = color(C["ink"])
        keep(paragraph)


def add_table_to(container, block, width_mm=None):
    caption = block.get("caption", "")
    if caption:
        paragraph = container.add_paragraph()
        style_named_paragraph(paragraph, "BioPress Table Caption")
        run = paragraph.add_run(caption)
        run.bold = True
        run.font.size = Pt(FONTS.get("caption_size_pt", 8.5))
        run.font.color.rgb = color(C["biology_green"])
        keep(paragraph, True)

    headers = block.get("headers", [])
    rows = block.get("rows", [])
    if not headers:
        return
    table = container.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    repeat_header(table.rows[0])
    is_assessment = block.get("style") in ("assessment", "data", "rubric")
    header_colour = C["assessment_blue"] if is_assessment else C["biology_green"]
    tint = C["blue_tint"] if is_assessment else C["green_tint"]

    for index, heading in enumerate(headers):
        cell = table.rows[0].cells[index]
        shade(cell, header_colour)
        cell.text = ""
        paragraph = cell.paragraphs[0]
        run = paragraph.add_run(str(heading))
        run.bold = True
        run.font.size = Pt(FONTS.get("caption_size_pt", 8.5))
        run.font.color.rgb = color(C["white"])

    for row_index, row in enumerate(rows, start=1):
        cells = table.add_row().cells
        no_split(table.rows[-1])
        for column_index, value in enumerate(row):
            cell = cells[column_index]
            cell.text = ""
            paragraph = cell.paragraphs[0]
            run = paragraph.add_run(str(value))
            run.font.size = Pt(FONTS.get("caption_size_pt", 8.5))
            run.font.color.rgb = color(C["ink"])
        if row_index % 2 == 0:
            for cell in cells:
                shade(cell, tint)

    for row in table.rows:
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell, 80, 100, 80, 100)
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(1)
                keep(paragraph)
    return table


def add_figure_to(container, block, default_width_mm=None):
    image_path = Path(block.get("image_path", ""))
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    layout = block.get("layout", "half_page")
    if block.get("width_mm"):
        width = Mm(float(block["width_mm"]))
    elif layout == "full_page":
        width = Mm(150)
    elif layout == "half_page":
        width = Mm(105)
    elif layout == "side" or layout == "inline":
        width = Mm(72)
    else:
        width = Mm(default_width_mm or 105)
    paragraph = container.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.add_run().add_picture(str(image_path), width=width)
    keep(paragraph, True)
    caption = block.get("caption", "")
    if caption:
        cap = container.add_paragraph()
        style_named_paragraph(cap, "BioPress Figure Caption")
        run = cap.add_run(caption)
        run.italic = True
        run.font.size = Pt(FONTS.get("caption_size_pt", 8.5))
        run.font.color.rgb = color(C["muted"])
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        keep(cap)


def add_link_to(container, block):
    paragraph = container.add_paragraph()
    add_hyperlink(paragraph, block.get("link_text", block.get("text", "Open resource")), block.get("url", "#"))
    keep(paragraph)


def render_blocks_to(doc, blocks, nested=False, container=None):
    """Render a list of blocks either at document level (container=doc) or into a cell."""
    target = container if container is not None else doc
    for block in blocks:
        block_type = block.get("type")
        if block_type == "heading":
            level = max(1, min(3, int(block.get("level", 1))))
            if nested:
                paragraph = target.add_paragraph()
                run = paragraph.add_run(block.get("text", ""))
                run.bold = True
                run.font.size = Pt(10.5)
                run.font.color.rgb = color(C["biology_green"])
                keep(paragraph, True)
            else:
                paragraph = doc.add_heading(block.get("text", ""), level=level)
                keep(paragraph, True)
        elif block_type == "paragraph":
            add_paragraph_to(target, block.get("text", ""))
        elif block_type == "list":
            add_list_to(target, block.get("items", []), bool(block.get("ordered")))
        elif block_type == "table":
            add_table_to(target, block)
        elif block_type == "figure":
            add_figure_to(target, block)
        elif block_type == "link":
            add_link_to(target, block)
        elif block_type == "spacer":
            target.add_paragraph()
        elif block_type in ("panel", "callout"):
            add_panel(doc, block)
        else:
            raise ValueError(f"Unsupported nested block type: {block_type}")


def panel_content_paragraphs(block):
    """Collect plain-text fragments that must live inside the panel container."""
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
    return fragments


def add_panel(doc, block):
    kind = block.get("kind", "core_explanation")
    variant, background, accent = panel_variant(kind)
    title = block.get("title", kind.replace("_", " ").title())
    keep_together = block.get("keep_together", True)
    content_blocks = list(block.get("blocks", []))
    if block.get("body"):
        content_blocks.insert(0, {"type": "paragraph", "text": block["body"]})
    if block.get("items"):
        content_blocks.append({"type": "list", "items": block["items"], "ordered": block.get("ordered", False)})
    if block.get("url"):
        content_blocks.append({"type": "link", "url": block["url"], "link_text": block.get("link_text", "Open resource")})

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    if variant == "fill":
        shade(cell, background)
        set_cell_borders(cell, background, background)
    elif variant == "full":
        shade(cell, background)
        set_cell_borders(cell, accent, background)
    elif variant == "title_band":
        shade(cell, C["paper"])
        set_cell_borders(cell, accent, C["paper"])
    else:  # rule: white with prominent left rule only
        shade(cell, C["paper"])
        set_cell_borders(cell, accent, C["paper"], left_only=True)
    set_cell_margins(cell)
    if keep_together:
        no_split(table.rows[0])

    # Title
    title_paragraph = cell.paragraphs[0]
    title_run = title_paragraph.add_run(title.upper())
    title_run.bold = True
    title_run.font.size = Pt(8)
    title_run.font.color.rgb = color(C["white"] if variant in ("fill", "title_band") else accent)
    if variant == "title_band":
        shade_paragraph(title_paragraph, accent)
    keep(title_paragraph, True)

    # Body content stays inside the same cell (full semantic treatment)
    render_blocks_to(doc, content_blocks, nested=True, container=cell)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--page-profile", choices=TOK["page_profiles"].keys())
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    metadata = data.get("metadata", {})
    profile = args.page_profile or metadata.get("page_profile", "working_proof")
    doc = Document()
    setup_document(doc, profile)

    if metadata.get("title"):
        title_paragraph = doc.add_heading(metadata["title"], 0)
        keep(title_paragraph)
    if metadata.get("class_level"):
        meta_paragraph = doc.add_paragraph(f"{metadata['class_level']}  |  {metadata.get('chapter', '')}  |  {metadata.get('topic', '')}")
        keep(meta_paragraph)

    for block in data.get("blocks", []):
        block_type = block.get("type")
        if block_type == "chapter_opener":
            table = doc.add_table(rows=1, cols=1)
            cell = table.cell(0, 0)
            shade(cell, C["biology_green"])
            set_cell_borders(cell, C["biology_green"], C["biology_green"])
            set_cell_margins(cell, 260, 220, 260, 220)
            no_split(table.rows[0])
            paragraph = cell.paragraphs[0]
            run = paragraph.add_run(block.get("text", block.get("title", "Chapter")))
            run.bold = True
            run.font.size = Pt(24)
            run.font.color.rgb = color(C["white"])
            keep(paragraph)
            if block.get("subtitle"):
                sub = cell.add_paragraph()
                sub_run = sub.add_run(block["subtitle"])
                sub_run.font.size = Pt(11)
                sub_run.font.color.rgb = color(C["white"])
                keep(sub)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif block_type == "panel" or block_type == "callout":
            add_panel(doc, block)
        elif block_type == "heading":
            paragraph = doc.add_heading(block.get("text", ""), level=max(1, min(3, int(block.get("level", 1)))))
            keep(paragraph, True)
        elif block_type == "paragraph":
            paragraph = doc.add_paragraph(block.get("text", ""))
            keep(paragraph)
        elif block_type == "list":
            add_list_to(doc, block.get("items", []), bool(block.get("ordered")))
        elif block_type == "table":
            add_table_to(doc, block)
        elif block_type == "figure":
            add_figure_to(doc, block)
        elif block_type == "figure_placeholder":
            add_panel(doc, {
                "kind": "figure_placeholder",
                "title": block.get("figure_id", "FIGURE"),
                "blocks": [{"type": "paragraph", "text": f"[Insert approved asset: {block.get('layout', 'half_page')} · {block.get('aspect_ratio', '4:3')}] {block.get('description', '')}"}],
            })
            cap = doc.add_paragraph(block.get("caption", ""))
            style_named_paragraph(cap, "BioPress Figure Caption")
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            keep(cap)
        elif block_type == "video":
            add_panel(doc, {
                "kind": "video_resource",
                "title": "Watch and explore: " + block.get("title", "Video resource"),
                "body": f"Purpose: {block.get('purpose', '')}  Offline alternative: {block.get('fallback', 'Provide a printed diagram or explanation.')}",
                "url": block.get("url", ""),
                "link_text": block.get("link_text", "Watch resource"),
            })
        elif block_type == "link":
            add_link_to(doc, block)
        elif block_type == "page_break":
            doc.add_page_break()
        elif block_type == "spacer":
            doc.add_paragraph()
        else:
            raise ValueError(f"Unsupported block type: {block_type}")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.core_properties.title = metadata.get("title", "Biology coursebook")
    doc.core_properties.author = "CurriculumPress Studio"
    doc.save(output)
    print(f"Created {output}")


if __name__ == "__main__":
    main()
