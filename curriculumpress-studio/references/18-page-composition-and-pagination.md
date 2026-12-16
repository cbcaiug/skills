# Page composition, paragraph integrity and pagination

## 1. Objective

Produce pages that read naturally, use space intelligently and never split small semantic units in ways that interrupt learning. The page is a designed reading surface, not merely a flow of text.

## 2. Page composition planning

During outlining, recommend layout treatments for visually important blocks. Use `../templates/page-composition-plan-template.md`.

Possible treatments:
- Single-column explanatory text.
- Two-column or side-by-side text plus figure.
- Full-width or half-page figure.
- Inline inset figure.
- Multi-panel sequence/comparison.
- Table/data panel.
- Activity or practical-work panel.
- Definition/key-word callout.
- Full-page plate or visual summary.

For each, record the content anchor, learning purpose, approximate size/orientation, adjacent text, figure/table/media ID and whether the layout is essential or flexible.

Do not assign a fixed number of pages to every LO before content is written. Page estimates are provisional until content, assets and trim size are confirmed.

## 2A. Responsive panel orientation

Side-by-side (left/right) panels are a flexible layout choice, not a fixed requirement. Use them only when the page width, text length, diagram scale and response-space needs allow both panels to remain comfortable to read. When the available space is limited—or side-by-side placement would cause cramped text, undersized labels, reduced writing space or crowded figures—stack the panels vertically (upper then lower). Preserve logical reading order, comparison labels, panel headings and cross-references. Do not shrink fonts or squeeze content just to preserve a two-column arrangement. Apply this to comparisons, activities, case studies, answer panels, lesson-plan components, AoI materials and teacher/learner pages.

A stacked layout is preferable to a visually balanced but unreadable side-by-side layout. Reconsider page breaks, orientation, full-width placement or a multi-page continuation before reducing approved type size.

## 3. Paragraph integrity

- Keep ordinary explanatory paragraphs together on one page when the paragraph can reasonably fit within the available page area.
- If a paragraph is too long to fit on a page, split it at a genuine conceptual boundary into two coherent paragraphs. Do not force an excessively long paragraph to remain intact if it creates a large blank area or page overflow.
- Do not split a short paragraph so that a fragment of a sentence is stranded at the top or bottom of another page.
- Apply widow/orphan control so a single first or last line is not stranded where the renderer supports it.
- Avoid arbitrary manual page breaks within a continuous explanation.
- Do not use repeated blank paragraphs to position content. Use styles, spacing, section breaks and deliberate layout containers.

This is the required treatment for the common defect where a sentence starts at the bottom of one page and continues at the top of the next.

## 4. Heading and content attachment

- Keep each heading with the first paragraph, list item, table or figure it introduces.
- Avoid a heading alone at the bottom of a page.
- For a subheading, keep at least the heading and one meaningful following line/block together.
- Keep figure captions with their figure; keep table captions with the table or at least its first row.
- Keep activity titles with task instructions and task instructions with the first required response space/materials where practical.
- Keep question stems with their response options, data/diagram stimulus and answer space where possible.
- Keep definition terms with their explanation.
- Keep callout titles and their contents together when the callout is short enough to fit. Long callouts may flow naturally if their internal paragraphs remain coherent.

## 5. Lists, questions and practical tasks

- Keep each bullet/numbered list item together when it is short enough to fit.
- Avoid splitting a question stem from its stimulus, options or subparts. For very long multi-part tasks, split at a clear sub-question boundary and repeat context only when necessary.
- Keep safety warnings with the practical step they qualify.
- Keep apparatus/materials lists and procedure headings with the content that follows.
- Leave sufficient room for learner responses in printed workbooks; do not strand response lines on the next page without the prompt.

## 6. Tables and figures

Follow `15-table-and-data-presentation.md` and `16-asset-first-illustration-production.md`.

- Keep a figure and caption together. Place the figure close to the first explanatory reference.
- Prefer inline images in Word for stable placement. Use borderless tables or supported columns for side-by-side layouts; avoid fragile floating anchors by default.
- Preserve image proportions and meaningful content. Never shrink labels below readable print size simply to fit a planned box.
- Avoid splitting an individual table row across pages. Repeat header rows for long tables and allow page breaks between rows.
- Keep a short table together if it fits without causing excessive whitespace. Do not force a long table onto one page.
- A wide table may need landscape orientation, a split table or a different visual representation.
- Keep figure/table numbering and cross-references stable through reordering.

## 7. Word/DOCX implementation guidance

Where using Microsoft Word or a compatible DOCX generation library, use paragraph/table properties equivalent to:
- `Keep lines together` for ordinary short body paragraphs and individual list items where appropriate.
- `Keep with next` for headings, figure/table captions, callout headings and labels that must remain attached to the next block.
- `Page break before` for deliberate chapter/major-section starts, not as a substitute for pagination management.
- Widow/orphan control for body paragraphs.
- Table header row repeat and row `cantSplit`/no-split behaviour.

Apply constraints selectively. Do not set every paragraph in an entire section to keep with next; that can chain blocks, create large gaps or cause blank pages. Do not keep an entire long table together. Confirm the generated document's actual Word properties and the renderer's behaviour; different editors may interpret them differently.

## 8. Space and page balance

- Use white space deliberately; do not fill every gap with decorative boxes.
- Avoid a page with only a heading or a small orphaned block unless it is a deliberate chapter opener.
- If keep rules produce large blank regions, redesign the composition: move a figure, shorten a callout, adjust column arrangement or split content at a semantic boundary.
- Do not reduce body font size or line spacing excessively to force content onto a page.
- Choose full-page, half-page, side-by-side or vertically stacked panel/figure treatments based on educational importance, available width and final readability. If two panels cannot sit side by side without crowding or reducing type, stack them upper-and-lower.
- Keep all newly added or revised text (including captions, tables, labels, annotations and panel text) clean and readable at actual print size and 100% PDF view; additionally inspect it at 200% for blur, glyph defects, clipping, overlap and wrapping faults. A 200% check does not replace normal-size legibility.
- The printer's confirmed trim size, margins, gutter and binding allowance control final dimensions.

## 9. Final rendered-page inspection

Render all pages after the last document modification. Inspect:
- Sentence/paragraph breaks and widow/orphan cases.
- Headings separated from content.
- Figure/caption separation.
- Split rows and missing repeated table headers.
- Questions/stimuli/answer spaces separated.
- Images distorted, cropped or too small.
- Low-resolution or unreadable labels.
- Empty/overfull pages and unexpected blank pages.
- Text/illustration overlap, clipping and footer collision.
- Newly added or revised text at 100% and 200% PDF zoom, including rasterised text and labels.
- Whether left/right panels should instead be stacked vertically to preserve legibility and response space.
- Page numbering, cross-references, links and QR codes.

Fix the source DOCX/template and render again. Record inspected page count, renderer/version, unresolved issues and reviewer. If every page was not inspected, state exactly what was inspected.
