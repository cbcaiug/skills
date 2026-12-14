# Canonical CurriculumPress renderer. Typography, colours, semantic components,
# page profiles and widths are read from theme/tokens/design-tokens.json.
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


from lxml import etree as _et
_W="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
_ORD={'pPr': {'pStyle': 0, 'keepNext': 1, 'keepLines': 2, 'pageBreakBefore': 3, 'framePr': 4, 'widowControl': 5, 'numPr': 6, 'suppressLineNumbers': 7, 'pBdr': 8, 'shd': 9, 'tabs': 10, 'suppressAutoHyphens': 11, 'kinsoku': 12, 'wordWrap': 13, 'overflowPunct': 14, 'topLinePunct': 15, 'autoSpaceDE': 16, 'autoSpaceDN': 17, 'bidi': 18, 'adjustRightInd': 19, 'snapToGrid': 20, 'spacing': 21, 'ind': 22, 'contextualSpacing': 23, 'mirrorIndents': 24, 'suppressOverlap': 25, 'jc': 26, 'textDirection': 27, 'textAlignment': 28, 'textboxTightWrap': 29, 'outlineLvl': 30, 'divId': 31, 'cnfStyle': 32, 'rPr': 33, 'sectPr': 34, 'pPrChange': 35}, 'rPr': {'rStyle': 0, 'rFonts': 1, 'b': 2, 'bCs': 3, 'i': 4, 'iCs': 5, 'caps': 6, 'smallCaps': 7, 'strike': 8, 'dstrike': 9, 'outline': 10, 'shadow': 11, 'emboss': 12, 'imprint': 13, 'noProof': 14, 'snapToGrid': 15, 'vanish': 16, 'webHidden': 17, 'color': 18, 'spacing': 19, 'w': 20, 'kern': 21, 'position': 22, 'sz': 23, 'szCs': 24, 'highlight': 25, 'u': 26, 'effect': 27, 'bdr': 28, 'shd': 29, 'fitText': 30, 'vertAlign': 31, 'rtl': 32, 'cs': 33, 'em': 34, 'lang': 35, 'eastAsianLayout': 36, 'specVanish': 37, 'oMath': 38}, 'tcPr': {'cnfStyle': 0, 'tcW': 1, 'gridSpan': 2, 'hMerge': 3, 'vMerge': 4, 'tcBorders': 5, 'shd': 6, 'noWrap': 7, 'tcMar': 8, 'textDirection': 9, 'tcFitText': 10, 'vAlign': 11, 'hideMark': 12}, 'tblPr': {'tblStyle': 0, 'tblpPr': 1, 'tblOverlap': 2, 'bidiVisual': 3, 'tblStyleRowBandSize': 4, 'tblStyleColBandSize': 5, 'tblW': 6, 'jc': 7, 'tblCellSpacing': 8, 'tblInd': 9, 'tblBorders': 10, 'shd': 11, 'tblLayout': 12, 'tblCellMar': 13, 'tblLook': 14}, 'trPr': {'cnfStyle': 0, 'divId': 1, 'gridBefore': 2, 'gridAfter': 3, 'wBefore': 4, 'wAfter': 5, 'cantSplit': 6, 'trHeight': 7, 'tblHeader': 8, 'tblCellSpacing': 9, 'jc': 10, 'hidden': 11}, 'tcBorders': {'top': 0, 'start': 1, 'left': 2, 'bottom': 3, 'end': 4, 'right': 5, 'insideH': 6, 'insideV': 7, 'tl2br': 8, 'tr2bl': 9}, 'pBdr': {'top': 0, 'left': 1, 'bottom': 2, 'right': 3, 'between': 4, 'bar': 5}, 'tcMar': {'top': 0, 'start': 1, 'left': 2, 'bottom': 3, 'end': 4, 'right': 5}}
def _ln(e): return _et.QName(e).localname
def reorder(root):
    for parent in [e for e in root.iter() if isinstance(e.tag,str) and _ln(e) in _ORD and _et.QName(e).namespace==_W]:
        order=_ORD[_ln(parent)]; kids=[c for c in parent if isinstance(c.tag,str)]
        last={}
        for c in kids: last[_ln(c)]=c
        keep=[c for c in kids if last[_ln(c)] is c]
        for c in kids:
            if c not in keep: parent.remove(c)
        srt=sorted(keep,key=lambda c:order.get(_ln(c),999))
        if srt!=keep:
            for c in keep: parent.remove(c)
            for c in srt: parent.append(c)

# Canonical theme tokens are the single source of truth for the builder.
import json as _json
from pathlib import Path as _Path
_TOKEN_PATH = _Path(__file__).resolve().parents[1] / "tokens" / "design-tokens.json"
TOKENS = _json.loads(_TOKEN_PATH.read_text(encoding="utf-8"))
C = TOKENS["colours"]
FONT = TOKENS["fonts"]["body"]
GREEN, DKGREEN, ORANGE = C["biology_green"], C["dark_green"], C["orange_rule"]
RULE, ALT = C["border"], C["table_alternate"]
TEXT_W_MM = float(TOKENS["table_rules"]["preferred_width_mm"])
PANEL_KIND_ALIASES = {
    "differentiation_a": "support", "differentiation_b": "core", "differentiation_c": "extension",
    "green": "competency", "learning_outcome": "learning_outcomes", "learning_outcome": "learning_outcomes",
    "key_word": "key_vocabulary", "key_words": "key_vocabulary", "key_definition": "key_definition",
    "definition": "definition", "activity": "pair_activity", "read_scenario": "read_scenario",
    "need_help": "need_help", "help": "need_help", "stop_and_think": "stop_think",
    "look_closely": "look_closely", "watch": "watch_it", "watchit": "watch_it",
    "challenge": "challenge", "scenario": "scenario", "score_guide": "score_guide",
}

MAX_TABLE_WIDTH_MM = float(TOKENS["table_rules"]["maximum_width_mm"])
PAGE_PROFILES = {}
for _profile_name, _profile in TOKENS["page_profiles"].items():
    _m = _profile.get("margins_mm", {})
    PAGE_PROFILES[_profile_name] = {
        "width": float(_profile["width_mm"]),
        "height": float(_profile["height_mm"]),
        "left": float(_m.get("left", 21.2)),
        "right": float(_m.get("right", 21.0)),
        "top": float(_m.get("top", 19.0)),
        "bottom": float(_m.get("bottom", 22.0)),
    }


def available_cell_width(container, fallback=TEXT_W_MM):
    """Conservative usable width inside a table cell after semantic-panel padding."""
    if container is None:
        return min(TEXT_W_MM, MAX_TABLE_WIDTH_MM)
    try:
        cell_width = float(container.width.mm)
    except Exception:
        cell_width = fallback
    return max(30.0, min(TEXT_W_MM, MAX_TABLE_WIDTH_MM, cell_width - 8.0))

def rgb(h): return RGBColor.from_string(h)

def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items(): e.set(qn(k), str(v))
    return e

def keep(p, nxt=False):
    pf = p.paragraph_format; pf.keep_together = True
    if nxt: pf.keep_with_next = True
    pf.widow_control = True

def para_border(p, side, colour, size_eighths, space=1):
    pPr = p._p.get_or_add_pPr()
    b = pPr.find(qn("w:pBdr"))
    if b is None: b = _el("w:pBdr"); pPr.append(b)
    b.append(_el(f"w:{side}", **{"w:val": "single", "w:sz": size_eighths, "w:space": space, "w:color": colour}))

def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(_el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": fill}))

def shade_paragraph(paragraph, fill):
    pPr = paragraph._p.get_or_add_pPr()
    shd = pPr.find(qn("w:shd"))
    if shd is None:
        shd = _el("w:shd")
        pPr.append(shd)
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)

def cell_borders(cell, colour, left_eighths=24, other_eighths=4, sides=None):
    tcPr = cell._tc.get_or_add_tcPr()
    bd = _el("w:tcBorders")
    for s in ("top", "left", "bottom", "right"):
        sz = left_eighths if s == "left" else other_eighths
        c = colour if not sides else sides.get(s, colour)
        bd.append(_el(f"w:{s}", **{"w:val": "single" if sz else "nil", "w:sz": sz, "w:space": 0, "w:color": c}))
    tcPr.append(bd)

def cell_margins(cell, t=110, l=200, b=110, r=170):
    tcPr = cell._tc.get_or_add_tcPr(); m = _el("w:tcMar")
    for s, v in (("top", t), ("start", l), ("bottom", b), ("end", r)):
        m.append(_el(f"w:{s}", **{"w:w": v, "w:type": "dxa"}))
    tcPr.append(m)

def no_split(row):
    trPr = row._tr.get_or_add_trPr(); trPr.append(_el("w:cantSplit"))

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr(); trPr.append(_el("w:tblHeader"))

def table_width(table, mm):
    """Set an explicit fixed table width and enforce the 147 mm house limit."""
    if mm <= 0 or mm > min(TEXT_W_MM, MAX_TABLE_WIDTH_MM) + 1e-6:
        raise ValueError(f"Table width {mm:.2f} mm exceeds the {TEXT_W_MM:.1f} mm text-column limit")
    table.autofit = False
    tblPr = table._tbl.tblPr
    existing = tblPr.find(qn("w:tblW"))
    if existing is not None:
        tblPr.remove(existing)
    tblPr.append(_el("w:tblW", **{"w:w": int(mm * 56.7), "w:type": "dxa"}))
    layout = tblPr.find(qn("w:tblLayout"))
    if layout is None:
        layout = _el("w:tblLayout")
        tblPr.append(layout)
    layout.set(qn("w:type"), "fixed")

class Book:
    def __init__(self, footer_text, page_profile="book_189x248"):
        if page_profile not in PAGE_PROFILES:
            raise ValueError(f"Unknown page profile: {page_profile}. Choose one of {sorted(PAGE_PROFILES)}")
        self.page_profile = page_profile
        self.doc = d = Document()
        s = d.sections[0]
        profile = PAGE_PROFILES[page_profile]
        s.page_width, s.page_height = Mm(profile["width"]), Mm(profile["height"])
        s.left_margin, s.right_margin = Mm(profile["left"]), Mm(profile["right"])
        s.top_margin, s.bottom_margin = Mm(profile["top"]), Mm(profile["bottom"])
        s.footer_distance = Mm(10)
        st = d.styles["Normal"]
        st.font.name = FONT; st.font.size = Pt(12)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        pf = st.paragraph_format; pf.space_after = Pt(6); pf.line_spacing = 1.2
        for style_name, size, colour, bold in (
            ("BioPress Panel Body", 12, C["ink"], False),
            ("BioPress Figure Caption", 10, "555555", False),
            ("BioPress Table Caption", 10, GREEN, True),
            ("BioPress Label - Recall", 12, "2B6A9E", True),
            ("BioPress Label - Practical", 12, "2B6A9E", True),
            ("BioPress Label - Getting Started", 12, "2B6A9E", True),
            ("BioPress Label - Teacher Only", 12, "555555", True),
        ):
            if style_name not in d.styles:
                d.styles.add_style(style_name, WD_STYLE_TYPE.PARAGRAPH)
            custom = d.styles[style_name]
            custom.font.name = FONT; custom.font.size = Pt(size); custom.font.bold = bold
            custom.font.color.rgb = rgb(colour)
            custom.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        for style_name, size, colour in (("Heading 1", 16, GREEN), ("Heading 2", 13, DKGREEN), ("Heading 3", 12, DKGREEN)):
            heading_style = d.styles[style_name]
            heading_style.font.name = FONT; heading_style.font.size = Pt(size)
            heading_style.font.bold = True; heading_style.font.color.rgb = rgb(colour)
            heading_style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        # footer
        fp = s.footer.paragraphs[0]
        para_border(fp, "top", RULE, 4, 4)
        fp.paragraph_format.tab_stops.add_tab_stop(Mm(TEXT_W_MM), WD_TAB_ALIGNMENT.RIGHT)
        r = fp.add_run(footer_text + "\t"); self._fmt(r, 9, colour="555555")
        r2 = fp.add_run(); self._fmt(r2, 9, colour="555555")
        for t, v in (("begin", None), (None, "PAGE"), ("end", None)):
            if t:
                r2._r.append(_el("w:fldChar", **{"w:fldCharType": t}))
            else:
                it = _el("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = v; r2._r.append(it)

    @staticmethod
    def _fmt(run, size=None, bold=False, italic=False, colour=None, spacing=None):
        run.font.name = FONT
        run._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
        if size: run.font.size = Pt(size)
        run.bold = bold; run.italic = italic
        if colour: run.font.color.rgb = rgb(colour)
        if spacing: run._r.get_or_add_rPr().append(_el("w:spacing", **{"w:val": spacing}))
        return run

    # ---- inline rich text: **bold** segments
    def _rich(self, p, text, size=None, colour=None):
        import re as _re
        for seg in _re.split(r"(\*\*[^*]+\*\*|(?<![*\w])\*[^*\s][^*]*\*(?![*\w]))", text):
            if not seg: continue
            if seg.startswith("**") and seg.endswith("**") and len(seg) > 4:
                self._fmt(p.add_run(seg[2:-2]), size, bold=True, colour=colour)
            elif seg.startswith("*") and seg.endswith("*") and len(seg) > 2:
                r = p.add_run(seg[1:-1]); self._fmt(r, size, colour=colour); r.italic = True
            else:
                self._fmt(p.add_run(seg), size, colour=colour)
        return p

    def banner(self, eyebrow, title, subtitle):
        if "\n" in title or "\r" in title:
            raise ValueError("The fixed topic banner title must remain on one line; use a deliberate line break only in the subtitle")
        t = self.doc.add_table(rows=1, cols=1); table_width(t, TEXT_W_MM)
        c = t.cell(0, 0); shade_cell(c, GREEN)
        cell_borders(c, GREEN, 4, 4, sides={"bottom": ORANGE})
        tcb = c._tc.tcPr.find(qn("w:tcBorders")).find(qn("w:bottom")); tcb.set(qn("w:sz"), "36")
        cell_margins(c, 200, 200, 200, 200); no_split(t.rows[0])
        p = c.paragraphs[0]; self._fmt(p.add_run(eyebrow), 10, True, colour="CFE6D6", spacing=40); keep(p, True)
        p.paragraph_format.space_after = Pt(2)
        p = c.add_paragraph(); self._fmt(p.add_run(title), 28, True, colour="FFFFFF"); keep(p, True)
        p.paragraph_format.space_after = Pt(2); p.paragraph_format.line_spacing = 1.0
        p = c.add_paragraph(); self._fmt(p.add_run(subtitle), 12, italic=True, colour="FFFFFF"); keep(p)
        p.paragraph_format.space_after = Pt(0)
        self.gap(8)

    def gap(self, pts=4):
        p = self.doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0); r = p.add_run(); r.font.size = Pt(max(1, pts))
        p.paragraph_format.line_spacing = Pt(pts)

    def h1(self, text):
        p = self.doc.add_paragraph()
        p.style = self.doc.styles["Heading 1"]  # semantic Word heading (BIOREV-047, 6 Dec 2026) -- direct formatting below still wins visually
        self._fmt(p.add_run(text), 16, True, colour=GREEN)
        p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(8)
        para_border(p, "bottom", GREEN, 8, 3); keep(p, True)

    def h2(self, text):
        p = self.doc.add_paragraph()
        p.style = self.doc.styles["Heading 2"]  # semantic Word heading (BIOREV-047, 6 Dec 2026) -- direct formatting below still wins visually
        self._fmt(p.add_run(text), 13, True, colour=DKGREEN)
        p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4); keep(p, True)

    def p(self, text, container=None, size=None, after=6, nxt=False):
        tgt = container if container is not None else self.doc
        p = tgt.add_paragraph()
        if container is not None and "BioPress Panel Body" in self.doc.styles:
            p.style = self.doc.styles["BioPress Panel Body"]
        self._rich(p, text, size); p.paragraph_format.space_after = Pt(after)
        keep(p, nxt); return p

    def label(self, text, container=None, colour=DKGREEN):
        tgt = container if container is not None else self.doc
        p = tgt.add_paragraph(); self._fmt(p.add_run(text), 12, True, colour=colour)
        p.paragraph_format.space_after = Pt(3); keep(p, True); return p

    def items(self, items, container=None, style="num", size=None, start=1):
        """style: num -> 1. ; alpha -> (a) ; bullet -> • ; box -> ☐"""
        tgt = container if container is not None else self.doc
        for i, it in enumerate(items):
            mark = {"num": f"{i+start}.", "alpha": f"({chr(97+i+start-1)})", "sub": f"({chr(97+i+start-1)})", "bullet": "•", "box": "☐"}[style]
            p = tgt.add_paragraph()
            if container is not None and "BioPress Panel Body" in self.doc.styles:
                p.style = self.doc.styles["BioPress Panel Body"]
            pf = p.paragraph_format
            pf.left_indent = Mm({"sub": 16, "box": 8, "bullet": 7}.get(style, 9))
            pf.first_line_indent = Mm({"sub": -7, "box": -6, "bullet": -4.5}.get(style, -6.5))
            pf.tab_stops.add_tab_stop(pf.left_indent)
            pf.space_after = Pt(3); keep(p, i < len(items) - 1)
            self._fmt(p.add_run(mark + "\t"), size, colour=("1E5B3C" if style == "box" else None))
            self._rich(p, it, size)

    def panel(self, kind, title, build, split=False, container=None):
        """Render a semantic whole-body panel using the canonical design tokens."""
        kind = PANEL_KIND_ALIASES.get(kind, kind)
        components = TOKENS["semantic_components"]
        if kind not in components:
            raise ValueError(f"Unknown semantic component: {kind}")
        token = components[kind]
        accent = C.get(token.get("accent", "biology_green"), token.get("accent", "biology_green"))
        fill = C.get(token.get("background", "green_tint"), token.get("background", "green_tint"))
        variant = token.get("style", "full_panel")
        if variant == "white reading surface; green headings only":
            variant = "white_rule"
        elif variant == "white with teal left rule" or "white with" in variant:
            variant = "white_rule"
        elif variant == "teal title band; white procedure surface":
            variant = "title_band"
        elif variant == "white or pale amber with amber left rule":
            variant = "white_rule"
        else:
            variant = "full_panel"

        if container is None:
            t = self.doc.add_table(rows=1, cols=1)
            table_width(t, TEXT_W_MM)
            available = TEXT_W_MM
        else:
            try:
                available = min(TEXT_W_MM - 8.0, max(35.0, float(container.width) / 36000.0 - 6.0))
            except Exception:
                available = TEXT_W_MM - 8.0
            t = container.add_table(rows=1, cols=1)
            table_width(t, available)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0)
        if variant == "white_rule":
            shade_cell(c, C["paper"])
            cell_borders(c, accent, 24, 0, sides={"top": C["paper"], "bottom": C["paper"], "right": C["paper"]})
        else:
            shade_cell(c, fill)
            cell_borders(c, accent, 24, 4)
        cell_margins(c)
        if not split:
            no_split(t.rows[0])
        title_p = c.paragraphs[0]
        title_p.style = self.doc.styles["BioPress Panel Body"]
        if variant == "title_band":
            shade_paragraph(title_p, accent)
            cell_margins(c, 150, 200, 150, 170)
        self._fmt(title_p.add_run(title), 13, True, colour=(C["white"] if variant == "title_band" else accent))
        title_p.paragraph_format.space_after = Pt(4)
        keep(title_p, True)
        no_hyphen(title_p)
        build(c)
        if c.paragraphs:
            c.paragraphs[-1].paragraph_format.space_after = Pt(0)
        if container is None:
            self.gap(8)
        else:
            spacer = container.add_paragraph()
            spacer.paragraph_format.space_after = Pt(2)
            spacer.paragraph_format.line_spacing = Pt(2)
        return t

    def table(self, number, caption, headers, rows, widths_mm, size=10, first_bold=False, container=None, max_width_mm=None, style="standard"):
        """Insert an explicitly dimensioned, non-overflowing table."""
        if not headers:
            raise ValueError("A table requires at least one header")
        if len(widths_mm) != len(headers):
            raise ValueError("Every table column requires one explicit width")
        if any(len(row) != len(headers) for row in rows):
            raise ValueError(f"Table {number} has a row whose cell count differs from its header")
        total_width = sum(float(w) for w in widths_mm)
        limit = available_cell_width(container)
        if max_width_mm is not None:
            limit = min(limit, float(max_width_mm))
        if total_width <= 0 or total_width > limit + 1e-6:
            raise ValueError(f"Table {number} width {total_width:.2f} mm exceeds available width {limit:.2f} mm")
        target = container if container is not None else self.doc
        cp = target.add_paragraph()
        cp.style = self.doc.styles["BioPress Table Caption"]
        self._fmt(cp.add_run(f"Table {number}  "), 10, True, colour=GREEN)
        self._fmt(cp.add_run(caption), 10, True, colour=GREEN)
        cp.paragraph_format.space_after = Pt(3)
        keep(cp, True); no_hyphen(cp)
        if container is None:
            t = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
            table_width(t, total_width)
        else:
            t = container.add_table(rows=1 + len(rows), cols=len(headers))
            table_width(t, total_width)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        grid = t._tbl.tblGrid.findall(qn("w:gridCol"))
        for gc, wmm in zip(grid, widths_mm):
            gc.set(qn("w:w"), str(int(float(wmm) * 56.7)))
        for ri, row in enumerate([headers] + rows):
            tr = t.rows[ri]
            no_split(tr)
            if ri == 0:
                repeat_header(tr)
            for ci, val in enumerate(row):
                cell = tr.cells[ci]
                cell.width = Mm(float(widths_mm[ci]))
                cell_borders(cell, RULE, 4, 4)
                cell_margins(cell, 70, 100, 70, 100)
                if ri == 0:
                    shade_cell(cell, GREEN)
                elif ri % 2 == 0:
                    shade_cell(cell, ALT)
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.05
                if ri == 0:
                    self._fmt(p.add_run(str(val)), size, True, colour=C["white"])
                    keep(p, True); no_hyphen(p)
                else:
                    self._fmt(p.add_run(str(val)), size, bold=(first_bold and ci == 0), colour=C["ink"])
                    keep(p)
        if container is None:
            self.gap(8)
        else:
            sp = container.add_paragraph(); sp.paragraph_format.space_after = Pt(2); sp.paragraph_format.line_spacing = Pt(2)
        return t

    def figure(self, path, number, caption, width_mm, alt_text=None, container=None):
        max_width = available_cell_width(container)
        if width_mm <= 0 or width_mm > max_width + 1e-6:
            raise ValueError(f"Figure width {width_mm:.2f} mm exceeds the available {max_width:.1f} mm text-column limit")
        if not alt_text or not str(alt_text).strip():
            raise ValueError(f"Figure {number} requires meaningful alt_text")
        target = container if container is not None else self.doc
        p = target.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        inline = p.add_run().add_picture(path, width=Mm(width_mm))
        descr = (alt_text or caption or f"Figure {number}").strip()
        inline._inline.docPr.set("descr", descr)
        inline._inline.docPr.set("title", f"Figure {number}")
        keep(p, True)
        p.paragraph_format.space_after = Pt(3)
        cp = target.add_paragraph()
        cp.style = self.doc.styles["BioPress Figure Caption"]
        self._fmt(cp.add_run(f"Figure {number}  "), 10, True, colour=GREEN)
        self._rich(cp, caption, 10)
        cp.paragraph_format.space_after = Pt(8)
        keep(cp); no_hyphen(cp)
        return p

    def set_page_profile(self, page_profile):
        if page_profile not in PAGE_PROFILES:
            raise ValueError(f"Unknown page profile: {page_profile}")
        self.page_profile = page_profile
        profile = PAGE_PROFILES[page_profile]
        section = self.doc.sections[0]
        section.page_width, section.page_height = Mm(profile["width"]), Mm(profile["height"])
        section.left_margin, section.right_margin = Mm(profile["left"]), Mm(profile["right"])
        section.top_margin, section.bottom_margin = Mm(profile["top"]), Mm(profile["bottom"])

    def save(self, path, title):
        for root in [self.doc.element] + [sec.footer._element for sec in self.doc.sections]:
            reorder(root)
        self.doc.core_properties.title = title
        self.doc.core_properties.author = "CurriculumPress Studio (draft)"
        self.doc.save(path)


# ---- Video block: clickable thumbnail (opens YouTube) + QR code + clickable link ----
from docx.opc.constants import RELATIONSHIP_TYPE as _RT
def _hyperlink_wrap(paragraph, run, url):
    rid = paragraph.part.relate_to(url, _RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
    run._r.addprevious(h); h.append(run._r)
    return rid
def _pic_link(run, rid):
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    for tag in ["docPr", "cNvPr"]:
        for el in run._r.iter():
            if el.tag.endswith("}" + tag):
                hl = _et.SubElement(el, "{%s}hlinkClick" % A); hl.set("{%s}id" % R, rid)
def _video(self, container, thumb, qr, title, channel, duration, url, note=None):
    available = min(available_cell_width(container), MAX_TABLE_WIDTH_MM)
    total = min(132.0, available)
    t = container.add_table(rows=1, cols=2)
    t.autofit = False
    table_width(t, total)
    widths = (round(total * 0.47, 2), round(total - total * 0.47, 2))
    for gc, wmm in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths): gc.set(qn("w:w"), str(int(wmm * 56.7)))
    no_split(t.rows[0])
    c0, c1 = t.rows[0].cells
    c0.width, c1.width = Mm(widths[0]), Mm(widths[1])
    p = c0.paragraphs[0]; r = p.add_run(); pic = r.add_picture(thumb, width=Mm(min(58, widths[0] - 4))); keep(p)
    pic._inline.docPr.set("descr", f"Clickable video thumbnail for {title}")
    pic._inline.docPr.set("title", f"Video: {title}")
    rid = _hyperlink_wrap(p, r, url); _pic_link(r, rid)
    p.paragraph_format.space_after = Pt(0); keep(p)
    q = c1.paragraphs[0]; rq = q.add_run(); qr_pic = rq.add_picture(qr, width=Mm(min(22, widths[1] - 6))); keep(q)
    qr_pic._inline.docPr.set("descr", f"QR code linking to {title}")
    qr_pic._inline.docPr.set("title", f"QR code: {title}")
    rid2 = q.part.relate_to(url, _RT.HYPERLINK, is_external=True); _pic_link(rq, rid2)
    q.paragraph_format.space_after = Pt(2)
    tp = c1.add_paragraph(); self._fmt(tp.add_run(title), 10, True); tp.paragraph_format.space_after = Pt(1); keep(tp)
    ip = c1.add_paragraph(); self._fmt(ip.add_run(channel + (f" · {duration}" if duration else "")), 9); ip.paragraph_format.space_after = Pt(1); keep(ip)
    lp = c1.add_paragraph(); lr = lp.add_run(url); self._fmt(lr, 9, colour="1F4E9E"); lr.font.underline = True
    _hyperlink_wrap(lp, lr, url); lp.paragraph_format.space_after = Pt(1); keep(lp)
    hp = c1.add_paragraph(); self._fmt(hp.add_run(note or "Select the thumbnail or link, or scan the QR code. Note what the resource demonstrates."), 9, colour="555555")
    hp.paragraph_format.space_after = Pt(0); keep(hp)
    after = container.add_paragraph(); after.paragraph_format.space_after = Pt(0); keep(after)
    return t
Book.video = _video


# ---- Clean package: remove web-extension (add-in) parts left by the base template ----
import zipfile as _zf, re as _re, os as _os, shutil as _sh
def clean_package(path):
    tmp = path + ".tmp"
    with _zf.ZipFile(path) as zi, _zf.ZipFile(tmp, "w", _zf.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            n = it.filename
            if n.startswith("word/webextensions/"): continue
            data = zi.read(n)
            if n == "[Content_Types].xml":
                data = _re.sub(rb'<Override PartName="/word/webextensions/[^"]+"[^>]*/>', b"", data)
            if n == "_rels/.rels":
                data = _re.sub(rb'<Relationship [^>]*webextensiontaskpanes[^>]*/>', b"", data)
            zo.writestr(it, data)
    with _zf.ZipFile(tmp) as zt:
        assert zt.testzip() is None
        assert not any(x.startswith("word/webextensions/") for x in zt.namelist())
    _os.replace(tmp, path)
_orig_save = Book.save
def _save_clean(self, path, title):
    _orig_save(self, path, title); clean_package(path)
Book.save = _save_clean


# ---- House rule (27 Nov 2026): never hyphenate titles, headings, captions or table headers ----
# A long title is broken between words with a deliberate line break: write "\n" in the title text.
def no_hyphen(p):
    pPr = p._p.get_or_add_pPr()
    if pPr.find(qn("w:suppressAutoHyphens")) is None:
        pPr.append(_el("w:suppressAutoHyphens"))
    return p

def _banner_nohyphen(self, eyebrow, title, subtitle):
    if "\n" in title or "\r" in title:
        raise ValueError("The fixed topic banner title must remain on one line; use a deliberate line break only in the subtitle")
    t = self.doc.add_table(rows=1, cols=1); table_width(t, TEXT_W_MM)
    c = t.cell(0, 0); shade_cell(c, GREEN)
    cell_borders(c, GREEN, 4, 4, sides={"bottom": ORANGE})
    tcb = c._tc.tcPr.find(qn("w:tcBorders")).find(qn("w:bottom")); tcb.set(qn("w:sz"), "36")
    cell_margins(c, 200, 200, 200, 200); no_split(t.rows[0])
    p = c.paragraphs[0]; self._fmt(p.add_run(eyebrow), 10, True, colour="CFE6D6", spacing=40); keep(p, True); no_hyphen(p)
    p.paragraph_format.space_after = Pt(2)
    p = c.add_paragraph(); no_hyphen(p)
    for i, line in enumerate(title.split("\n")):
        r = self._fmt(p.add_run(line), 28, True, colour="FFFFFF")
        if i < len(title.split("\n")) - 1: r.add_break()
    keep(p, True); p.paragraph_format.space_after = Pt(2); p.paragraph_format.line_spacing = 1.0
    p = c.add_paragraph(); no_hyphen(p)
    for i, line in enumerate(subtitle.split("\n")):
        r = self._fmt(p.add_run(line), 12, italic=True, colour="FFFFFF")
        if i < len(subtitle.split("\n")) - 1: r.add_break()
    keep(p); p.paragraph_format.space_after = Pt(0)
    self.gap(8)
Book.banner = _banner_nohyphen

_h1, _h2, _label, _panel, _table, _figure = Book.h1, Book.h2, Book.label, Book.panel, Book.table, Book.figure
def _h1_nh(self, text):
    _h1(self, text); no_hyphen(self.doc.paragraphs[-1])
def _h2_nh(self, text):
    _h2(self, text); no_hyphen(self.doc.paragraphs[-1])
def _label_nh(self, text, container=None, colour=DKGREEN):
    return no_hyphen(_label(self, text, container, colour))
def _panel_nh(self, kind, title, build, split=False, container=None):
    made = _panel(self, kind, title, build, split=split, container=container)
    no_hyphen(made.cell(0, 0).paragraphs[0])
    return made

def _table_nh(self, number, caption, headers, rows, widths_mm, size=10, first_bold=False,
              container=None, max_width_mm=None, style="standard"):
    made = _table(self, number, caption, headers, rows, widths_mm, size, first_bold,
                  container=container, max_width_mm=max_width_mm, style=style)
    for cell in made.rows[0].cells:
        for paragraph in cell.paragraphs:
            no_hyphen(paragraph)
    # Caption is the paragraph immediately preceding the table in its parent.
    from docx.text.paragraph import Paragraph
    previous = made._tbl.getprevious()
    parent = container if container is not None else self.doc._body
    if previous is not None and previous.tag == qn("w:p"):
        no_hyphen(Paragraph(previous, parent))
    return made
def _figure_nh(self, path, number, caption, width_mm, alt_text=None, container=None):
    p = _figure(self, path, number, caption, width_mm, alt_text=alt_text, container=container)
    nxt = p._p.getnext()
    if nxt is not None and nxt.tag == qn("w:p"):
        from docx.text.paragraph import Paragraph
        parent = container if container is not None else self.doc._body
        no_hyphen(Paragraph(nxt, parent))
    return p
Book.h1, Book.h2, Book.label, Book.panel, Book.table, Book.figure = _h1_nh, _h2_nh, _label_nh, _panel_nh, _table_nh, _figure_nh

# ---- Sources with clickable links (review BIOREV-012, 27 Nov 2026) ----
def _source(self, text, container=None, size=10, after=3):
    import re as _re2
    tgt = container if container is not None else self.doc
    p = tgt.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.line_spacing = 1.05; keep(p)
    m = _re2.search(r"https?://\S+", text)
    if not m:
        self._rich(p, text, size); return p
    url = m.group(0).rstrip(".,;)")
    self._rich(p, text[:m.start()], size)
    r = p.add_run(url); self._fmt(r, size, colour="1F4E9E"); r.font.underline = True
    _hyperlink_wrap(p, r, url)
    tail = text[m.start() + len(url):]
    if tail: self._rich(p, tail, size)
    return p
Book.source = _source


# JSON generation delegates to this canonical Book renderer.
HOUSE_STYLE_VERSION = "2.1.0"
