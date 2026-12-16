# DOCX/PDF production and publication QA

## 1. Production is a separate approval gate

Create finished Word/PDF files only after the author has approved the relevant manuscript content and explicitly requested production. The outline stage must not produce a finished learner document.

## 2. Use a reusable template and semantic styles

Use the approved project template and named Word styles for chapter title, Heading 1–3, body, caption, figure, table header, activity, definition, callout and teacher-only content. Preserve editable text/tables where practical. Use modular page layouts; do not force every subject concept into one fixed page arrangement.

Before locking page size, margins, typography or binding, inspect the current NCDC specifications and obtain printer requirements. Older NCDC values in project examples are provisional until confirmed. Record any contradictions in the source document rather than silently choosing one.

## 3. Document content controls

- Ensure title/edition, subject/class, topic/LO, author/editor credits and rights statements are correct.
- Preserve source IDs in the editorial register, but keep internal metadata out of learner display where it is not useful.
- Use automatic or stable figure/table numbering and captions; see `15-table-and-data-presentation.md`.
- Plan tables before drafting and generate captions/cross-references from a single numbering register.
- Keep tables readable, avoid splitting rows, repeat header rows for long tables and allow page breaks between rows.
- Keep figures with captions and relevant explanation; match uploaded assets to stable figure IDs before placement.
- Apply asset-first placement and media link rules in `16-asset-first-illustration-production.md` and `17-multimedia-and-digital-resources.md`.
- Apply paragraph integrity, heading attachment, responsive panel orientation and page-balance rules in `18-page-composition-and-pagination.md`. When a side-by-side layout makes either panel cramped, stack the panels vertically instead of shrinking type or content.
- When source evidence is in a scan, image-heavy PDF or visually structured page—or extracted text is incomplete, garbled or ambiguous—inspect the relevant full-page image at sufficient resolution and zoom. Use detail crops as supplements, not replacements for page context; do not rely on OCR alone for visual evidence.
- Add alt text to images and meaningful headings for navigation.
- Keep equation, chemical notation and units accurate and consistently formatted.
- Check cross-references, contents and page numbers after final pagination.

## 4. PDF export and rendering

1. Export from the approved final DOCX using a controlled renderer.
2. Confirm intended page size, orientation, fonts and searchable text.
3. Render every PDF page to an image.
4. Inspect every page at normal reading size and 100% zoom; inspect every newly added or revised text element again at 200% zoom.
5. At 200%, confirm added/revised prose, table text, panel content, captions, labels, footnotes and figure annotations remain crisp and readable, with no raster blur, clipped glyphs, malformed characters, overlaps or broken wrapping. This detail check supplements actual print-size and 100% legibility; it does not excuse text that is too small at normal size.
6. Check clipping, overlap, unexpected blank pages, split sentences/paragraphs, widows/orphans, headings detached from content, captions separated from figures/tables, split table rows, repeated headers, figure-label correspondence, image distortion/crop/resolution, video links/QR targets, contrast, page sequence, footer/header consistency and reading order.
6. Fix defects in the DOCX/template and re-render. Do not patch only the PDF unless the author expressly directs that route and the editable source is also reconciled.
7. Run accessibility checks for heading hierarchy, alt text, table headers, links, searchable text and reading order.
8. Record renderer/version, inspection date, pages inspected, reviewer and unresolved defects.

A successful export is not proof of quality. If visual inspection tools are unavailable, say so and do not claim full page QA.

## 5. Production metadata and rights

Confirm image rights and attribution before release. Remove internal review notes, hidden comments, tracked changes, temporary provenance tags and teacher-only content from the learner release file. Retain a separate editorial master and audit trail. Do not remove legally required attributions or accessibility metadata.

## 6. Publication and printer confirmation

Before production lock, verify the applicable NCDC evaluation category/process, current textbook specs, trim size, body type size, margins, binding allowance, bleed/crop marks, paper stock, raster resolution, colour profile, PDF requirements and printer proof requirements. Do not imply an NCDC certificate or approval without documentary evidence.


## 7. Media references in output files

Use descriptive clickable hyperlinks in DOCX and PDF. Printed editions should use a tested QR code and readable fallback URL where appropriate. Do not embed full video files in ordinary PDF/DOCX by default; use a supported digital player only in a controlled interactive edition. Record link verification date and provide an offline alternative for essential content. See `17-multimedia-and-digital-resources.md`.

## 8. Mandatory CurriculumPress Biology visual theme

For every styled Biology document, use the integrated theme at `theme/`. Do not improvise a generic template or apply only blue heading colours.

Before producing a styled document, read:
- `theme/references/19-visual-design-system.md`
- `theme/references/20-component-style-catalogue.md`
- `theme/references/21-document-templates-and-formats.md`
- `theme/references/22-page-layout-and-typesetting.md`
- `theme/references/23-template-engine-and-automation.md`

Use `theme/tokens/design-tokens.json` as the single source of truth for component colours, fonts and page profiles. Use the supplied `.ott`/`.odt` assets for LibreOffice or `.dotx`/`.docx` assets for Microsoft Word. The PDF design specimen is a fixed visual reference, not an editable master.

The component catalogue covers chapter openers, competency and LO panels, core explanatory text, key definitions, optional recall/Getting Started, Explore, Think and Predict, pair/group/individual activities, practical investigations, safety, low-cost alternatives, worked examples, misconceptions, Biology in Context, differentiation pathways, Stop and Think, formative checks, scenario assessment, self-assessment, reflection, topic summaries, Activities of Integration, teacher-only resources, multimedia, tables, figures, glossary and references.

The reading surface remains white. Use semantic pale panels and coloured labels/edge bars for identified learning components. Do not put every paragraph inside a coloured box. Colour must not be the only indicator of a component type.

For automated output, prefer `theme/scripts/build_docx.py` for supported structured content and `theme/scripts/export_formats.sh` for companion formats. If a complex layout exceeds the builder's supported block types, implement it using the same theme tokens and supplied templates. Do not silently downgrade to plain black text and blue headings.

### 8.1 Mandatory panel semantics

A semantic component is a **whole-body panel**, not a coloured heading. For full-panel components the builder must:

1. Put every body paragraph, list item, sub-heading, nested table, figure and link inside the shaded container cell.
2. Apply the token background to the body cell.
3. Apply the Rule 24 3 pt left accent border (Word `w:sz` = 24 eighths of a point); other borders remain subtle.
4. Use the token-defined component accent for the title and dark `ink` for body text.
5. Apply internal padding and keep short panels together (`w:cantSplit`).

White reading-surface and title-band components use their exact token-defined treatment; do not hard-code an older teal/blue palette. Practical investigations use the token-defined learning-blue title band over a white procedure surface. Never place every explanatory paragraph inside a coloured box.

### 8.2 Single authoritative pipeline

The only approved production route is:

```
approved content model (JSON adapter or Book API)  →  theme/scripts/build_docx.py / theme/scripts/house_style_builder.py
  →  DOCX output  →  LibreOffice export to ODT/OTT or PDF as required
  →  rendered-page inspection
```

- **ReportLab, Markdown-to-PDF converters, WeasyPrint and other improvised renderers must not be used** for the standard textbook DOCX/PDF workflow. They bypass the theme and are a release blocker.
- The PDF must be a faithful export of the DOCX master. Do not maintain a separate PDF layout by hand.
- Maintain one authoritative editable master per release. For the author's KDE Neon/LibreOffice workflow, prefer ODT/OTT for native editing after generation; retain DOCX/DOTX compatibility outputs. For a Word-led workflow, DOCX/DOTX may be the editable master. Never maintain substantively divergent DOCX and ODT manuscripts.

### 8.3 Mandatory validation gate

Before declaring a document complete:

```bash
python3 theme/scripts/validate_theme.py --content content.json output.docx
python3 theme/tests/test_theme_xml.py
```

Validation inspects DOCX XML, not only the JSON. It fails when a full-panel component has only a coloured heading and its body sits outside the panel, when shading or the 3 pt left border is missing, when captions are unstyled, when table headers/row protection are wrong, when images are distorted/missing, or when short paragraphs and headings lack keep/keepNext protection.

A plain white page with coloured headings is a **FAILED** Biology theme application. Do not claim visual QA without rendering and inspecting every PDF page.

For the user's KDE Neon workflow, prefer ODT/OTT for native LibreOffice editing and export PDF for review/delivery. DOCX/DOTX are included for Microsoft Word compatibility. Export companion formats from one authoritative editable master and inspect the final rendered pages.


## 9. Rule 24 and current template alignment

Every styled coursebook file must conform to references/24-coursebook-house-rules.md and the canonical tokens/templates. The current target design uses Caladea 12 pt, 189 × 248 mm page geometry, approved margins, fixed topic banner/LO subtitle, green/orange identity, semantic panels, continuous topic numbering and a 147 mm maximum printable table width. Check Caladea availability in the actual runtime; disclose an approved serif fallback rather than silently substituting a sans-serif. Do not bundle font binaries.

The theme renderer is consolidated: theme/scripts/house_style_builder.py is the single canonical Book renderer; theme/scripts/build_docx.py is a structured JSON adapter over that renderer. Both interfaces must use the same design tokens, component semantics, page geometry, widths and pagination. Older Arial/blue templates are superseded and must not be treated as aligned. For KDE Neon/LibreOffice, use the generated ODT/OTT as the native editable master when that is the active workflow; keep one authoritative manuscript and derive compatibility/export formats from it.
