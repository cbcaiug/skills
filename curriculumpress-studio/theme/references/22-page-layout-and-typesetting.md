# 22 — Page layout, composition and typesetting

## 1. Page profiles and printable area

Use the canonical profiles in ../tokens/design-tokens.json:

- Book: 189 × 248 mm; margins L 21.2, R 21.0, T 19.0, B 22.0 mm.
- Optional A4 JSON proof: 210 × 297 mm; margins L/R 31.6, T/B 25 mm. No A4 authoring master is shipped.
- Both use a 146.8 mm text column. The maximum allowed table width is 147 mm; builder target is 146.8 mm.

Do not silently change dimensions or margins in a topic script. Confirm current NCDC/printer requirements before publication lock.

## 2. Composition modes

Choose a mode that serves the learning function and amount of detail:

1. Full-page/near-full-page figure for complex structures or plates needing readable labels.
2. Half-page figure for one main structure/process with concise prose.
3. Side-by-side text and figure using a stable fixed-width table/borderless grid, not fragile floating anchors.
4. Inline figure near its first substantive explanation.
5. Multi-panel comparison/stages with clear panel identifiers and captions.
6. Practical/activity spread where method, safety, evidence and recording space can be read comfortably.
7. Scenario spread for stimulus, tasks, evidence and response space.
8. AoI spread for an integrated topic task; detailed teacher holistic scoring grid remains separate by default.

Plan likely composition during outline stage. Final page location and page count remain provisional until text and assets are placed.

## 3. Figures and image placement

- Match each asset to its stable figure ID and approved brief; never guess an ambiguous match.
- Preserve aspect ratio and all scientifically meaningful content. Do not stretch or crop labels, scale bars, anatomical structures, apparatus, arrows or context.
- Compute tall image height as placed width × pixel height ÷ pixel width. For a long vertically stacked sequence (about more than four stages), consider two-column/serpentine composition where it improves readability.
- Keep figure and caption together. Figure labels are Caladea 12 pt at print size. Headings/captions belong in document text, not baked into image pixels. Apply `../../references/20-figure-legibility-and-output-qa.md` for PPI, editable labels and final-output acceptance.
- Leader lines must not cross an organism/apparatus or another label; use a small filled round dot for target points, not a star. Use at most one magnified inset per figure and show its exact source area.
- Provide meaningful alt text and refer to the figure in prose at or before its insertion.
- Apply the complete image-base, prompt, scientific correction and rights rules in Rule 24; do not programmatically draw living organisms/apparatus/cells as figure bases.

## 4. Tables and data

- Plan a table only when rows/columns genuinely clarify comparison, classification, measurements or structured reference.
- Explicitly define every column width. Sum must be no more than 146.8 mm preferred / 147 mm absolute maximum.
- Do not hide overflow by reducing font size. Split, redesign, use a landscape section or choose another presentation.
- Use clear headers; repeat header rows; prevent individual rows from splitting; allow a long table to continue naturally between rows.
- Keep units, provenance, source notes and data status visible. Hypothetical/simulated data must be labelled.

## 5. Pagination integrity

- Keep headings with the following paragraph; no hyphenation in banner titles, headings, panel titles, captions or table headers.
- Keep short paragraphs together. If a paragraph is long, split at a meaningful semantic boundary rather than creating a large unbreakable block.
- Keep figure captions with their figures, table captions with their tables and question stems with relevant stimuli/tasks where possible.
- Prevent table rows from splitting and repeat table headers on continuation pages.
- Keep short panels together. Long content may split only when enabled and at a defensible boundary.
- Do not use repeated blank paragraphs for positioning. Use styles, spacing, tables and explicit page breaks.
- Avoid widows/orphans, stranded headings, clipped text, unexpected blank pages, tiny text and large unexplained white gaps.

## 6. Rendered-page checks

Render every final PDF page. Check intended physical print size and inspect figures at 100% and 200% PDF zoom; use 400% diagnostically only. Inspect labels, lines, pixelation/compression, panel integrity, captions, page numbers, links, QR codes and grayscale. Re-render after corrections. Apply `../../references/20-figure-legibility-and-output-qa.md`; disclose unavailable inspection.
