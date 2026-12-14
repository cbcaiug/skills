#!/usr/bin/env python3
"""JSON adapter over the canonical CurriculumPress Book renderer.

No separate palette, page geometry or DOCX renderer lives here.
"""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
from typing import Any
from docx.shared import Mm
from house_style_builder import Book, PAGE_PROFILES, TEXT_W_MM, keep, no_hyphen, table_width, cell_margins


def _table_number(caption: str, default: str) -> tuple[str, str]:
    match = re.match(r"^\s*Table\s+([A-Za-z]?-?[0-9][0-9A-Za-z.-]*)\s*[.: -]*\s*(.*)$", caption, flags=re.I)
    return (match.group(1), match.group(2) or caption) if match else (default, caption)


def _resolve_asset(raw: str, input_path: Path) -> Path:
    path = Path(raw)
    if not path.is_absolute():
        path = (input_path.parent / path).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Required asset not found: {path}")
    return path


def _heading(book: Book, text: str, level: int, container=None) -> None:
    if container is None:
        if level <= 1: book.h1(text)
        elif level == 2: book.h2(text)
        else: book.label(text)
        return
    p = container.add_paragraph()
    style = "Heading 1" if level <= 1 else "Heading 2" if level == 2 else "Heading 3"
    p.style = book.doc.styles[style]
    size = 16 if level <= 1 else 13 if level == 2 else 12
    colour = "1E5B3C" if level <= 1 else "123D28"
    book._fmt(p.add_run(text), size, True, colour=colour)
    p.paragraph_format.space_before = 10 if level > 1 else 14
    p.paragraph_format.space_after = 4 if level > 1 else 8
    keep(p, True); no_hyphen(p)


def _render_one(book: Book, block: dict[str, Any], input_path: Path, container=None, depth=0) -> None:
    kind = block.get("type")
    available_width = TEXT_W_MM if container is None else max(35.0, TEXT_W_MM - 10.0 - depth * 4.0)

    if kind in ("panel", "callout"):
        title = block.get("title") or str(block.get("kind", "Panel")).replace("_", " ").title()
        def draw(cell):
            if block.get("body"):
                book.p(str(block["body"]), container=cell)
            if block.get("items"):
                style = block.get("list_style")
                if style not in ("num", "alpha", "sub", "bullet", "box"):
                    style = "bullet" if block.get("ordered") is False else "num"
                book.items([str(x) for x in block["items"]], container=cell, style=style)
            _render_blocks(book, block.get("blocks", []), input_path, container=cell, depth=depth+1)
            if block.get("url"):
                book.source(f"{block.get('link_text', 'Open resource')} {block['url']}", container=cell, size=9)
        book.panel(str(block.get("kind", "activity")), title, draw,
                   split=bool(block.get("allow_split", False)), container=container)
        return

    if kind == "chapter_opener":
        if container is not None: raise ValueError("chapter_opener must be a top-level block")
        title = block.get("topic_title") or block.get("text", "")
        subtitle = block.get("subtitle", "")
        eyebrow = block.get("eyebrow", "BIOLOGY · SENIOR [N] · TERM [N]")
        book.banner(eyebrow, title, subtitle)
        return

    if kind == "heading":
        _heading(book, str(block.get("text", "")), int(block.get("level", 2)), container)
        return

    if kind == "paragraph":
        book.p(str(block.get("text", "")), container=container,
               size=block.get("size_pt"), after=float(block.get("space_after_pt", 6)))
        return

    if kind == "list":
        items = [str(x) for x in block.get("items", [])]
        style = block.get("style")
        if style not in ("num", "alpha", "sub", "bullet", "box"):
            style = "num" if block.get("ordered", False) else "bullet"
        book.items(items, container=container, style=style,
                   size=block.get("size_pt"), start=int(block.get("start", 1)))
        return

    if kind == "table":
        headers = [str(x) for x in block.get("headers", [])]
        rows = [[str(x) for x in row] for row in block.get("rows", [])]
        if not headers: raise ValueError("A table requires at least one header")
        limit = available_width
        widths = block.get("widths_mm")
        if widths is None:
            width = float(block.get("width_mm", limit))
            if width > limit + 1e-6:
                raise ValueError(
                    f"Requested table width {width:.2f} mm exceeds available {limit:.2f} mm; "
                    "redesign the table or choose a narrower explicit width rather than silently shrinking it"
                )
            widths = [round(width / len(headers), 3)] * len(headers)
            widths[-1] = round(width - sum(widths[:-1]), 3)
        widths = [float(x) for x in widths]
        if sum(widths) > limit + 1e-6:
            raise ValueError(
                f"Table column widths total {sum(widths):.2f} mm, exceeding available {limit:.2f} mm; "
                "redesign/split the table instead of silently shrinking columns"
            )
        number, caption = _table_number(str(block.get("caption", "")), str(block.get("number", "1")))
        book.table(number, caption, headers, rows, widths,
                   size=int(block.get("size_pt", 10)),
                   first_bold=bool(block.get("first_column_bold", False)),
                   container=container, max_width_mm=limit)
        return

    if kind == "figure":
        asset = _resolve_asset(str(block.get("image_path", "")), input_path)
        width = float(block.get("width_mm", min(120, available_width)))
        if width > available_width + 1e-6:
            raise ValueError(f"Figure width {width:.2f} mm exceeds available {available_width:.2f} mm")
        alt = str(block.get("alt_text", "")).strip()
        if not alt:
            raise ValueError("Every figure requires meaningful alt_text in the structured content")
        book.figure(str(asset), str(block.get("number", "1")), str(block.get("caption", "")),
                    width, alt_text=alt, container=container)
        return

    if kind == "figure_placeholder":
        text = str(block.get("text") or "Approved figure asset pending.")
        title = str(block.get("title") or block.get("figure_id") or "Figure placement")
        book.panel("need_help", title, lambda cell: book.p(text, container=cell), container=container)
        return

    if kind == "video":
        required = ("thumbnail_path", "qr_path", "title", "channel", "url")
        missing = [key for key in required if not block.get(key)]
        if missing: raise ValueError(f"Watch it requires {', '.join(missing)}")
        thumb = _resolve_asset(str(block["thumbnail_path"]), input_path)
        qr = _resolve_asset(str(block["qr_path"]), input_path)
        title = str(block["title"])
        book.panel("watch_it", "Watch it", lambda cell: book.video(
            cell, str(thumb), str(qr), title, str(block["channel"]),
            str(block.get("duration", "")), str(block["url"]), block.get("note")
        ), container=container)
        return

    if kind in ("link", "source"):
        label = str(block.get("text") or block.get("title") or block.get("url", ""))
        url = str(block.get("url", ""))
        if url: book.source(f"{label} {url}", container=container, size=int(block.get("size_pt", 10)))
        else: book.p(label, container=container)
        return

    if kind == "page_break":
        if container is not None: raise ValueError("page_break is only valid at document level")
        book.doc.add_page_break(); return

    if kind == "spacer":
        if container is None: book.gap(float(block.get("points", 4)))
        else:
            p = container.add_paragraph(); p.paragraph_format.space_after = Mm(0); p.paragraph_format.line_spacing = Mm(1)
        return

    if kind == "side_by_side":
        if container is not None: raise ValueError("side_by_side must be a top-level block")
        columns = block.get("columns", [])
        if len(columns) != 2: raise ValueError("side_by_side requires exactly two columns")
        gutter = float(block.get("gutter_mm", 4))
        col_width = TEXT_W_MM / 2
        table = book.doc.add_table(rows=1, cols=2)
        table_width(table, TEXT_W_MM)
        table.autofit = False
        for grid, width in zip(table._tbl.tblGrid.findall("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}gridCol"), (col_width, col_width)):
            grid.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}w", str(int(width*56.7)))
        for index, (cell, content) in enumerate(zip(table.rows[0].cells, columns)):
            # Preserve the exact table/grid width and create the requested gutter with inner cell margins.
            cell_margins(cell, t=80, l=int((gutter / 2 if index == 1 else 0) * 56.7),
                         b=80, r=int((gutter / 2 if index == 0 else 0) * 56.7))
            _render_blocks(book, content.get("blocks", []), input_path, container=cell, depth=1)
        return

    raise ValueError(f"Unsupported block type: {kind}")


def _render_blocks(book: Book, blocks: list[dict[str, Any]], input_path: Path, container=None, depth=0) -> None:
    for block in blocks:
        _render_one(book, block, input_path, container=container, depth=depth)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--page-profile", choices=sorted(PAGE_PROFILES),
                        help="Override metadata.page_profile (default: book_189x248)")
    args = parser.parse_args()
    input_path = Path(args.input).resolve()
    output = Path(args.output).resolve()
    payload = json.loads(input_path.read_text(encoding="utf-8"))
    metadata = payload.get("metadata", {})
    page_profile = args.page_profile or str(metadata.get("page_profile", "book_189x248"))
    book = Book(str(metadata.get("footer_text", "Biology | Coursebook working draft")),
                page_profile=page_profile)
    _render_blocks(book, payload.get("blocks", []), input_path)
    book.save(str(output), str(metadata.get("title", "CurriculumPress Biology")))
    print(f"Built {output} using canonical House Style Book renderer (Caladea, {TEXT_W_MM:.1f} mm text width).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
