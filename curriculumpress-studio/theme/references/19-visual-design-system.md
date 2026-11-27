# Visual design system

## Principle
Use colour semantically, not decoratively. The default reading surface is white. Use coloured panels only for components that have a distinct instructional purpose. Normal explanatory prose remains dark text on white with coloured headings.

## Canonical tokens
Read `../tokens/design-tokens.json` before styling. It is the source of truth for the palette and component mapping. Do not invent new colours ad hoc.

## Colour roles
- Biology green `#236B50`: chapter/section identity, competencies, outcomes, topic summaries and standard table headers.
- Learning teal `#247E83`: recall, exploration, practical learning, discussion, active learning and key terminology.
- Application amber `#D79A32`: Biology in Context, scenarios, case studies and Activities of Integration.
- Assessment blue `#455B85`: checks, assessment, data interpretation, review and reflection.
- Safety red `#A94141`: safety warnings only.
- Enrichment purple `#68558A`: optional beyond-syllabus enrichment.
- Teacher slate `#59636E`: teacher-only resources.

## Background rule
Tinted panels are pale. Use `#EAF3EE`, `#E8F3F1`, `#FFF4DE`, `#EDF1F8`, `#FBEAEA`, `#F2EFF8` and `#F1F3F5`. Body text stays `#263238` on white or pale backgrounds. Avoid full-page saturated fills except a chapter opener or deliberate section divider.

## Whole-panel treatment (release requirement)
For a full-panel component, the pale background and a prominent left accent border (about 2.5 pt; Word `w:sz` = 20) must cover **the entire body** — every paragraph, list, sub-heading, nested table, figure and link — not only the title. The title uses the component accent; body text stays dark `#263238`. Keep short panels together (`w:cantSplit`).

Do not confuse the three distinct treatments:
- **Full panel** — pale tinted body, bordered left, coloured title (e.g. Competency, Getting Started, Safety, Differentiation).
- **White surface with accent rule** — white body with a teal left rule and coloured label (e.g. Think and Predict, Stop and Think, Individual activity, Core explanation).
- **Title band** — coloured title band over a white procedure surface (Practical investigation).

A plain white page with only coloured headings is a **FAILED** theme application. Ordinary explanatory prose still stays on the white reading surface; do not box every paragraph.

## Accessibility and print
Colour is never the only signal. Every component also has a textual label, consistent border/icon treatment and readable contrast. Test grayscale print. Do not use red/green alone to communicate success/failure.

## Fonts and page size
Use Arial (Liberation Sans fallback) for stable cross-platform rendering. The provisional 189 x 248 mm profile is not publication-locked; confirm current NCDC and printer specifications. Use the A4 working-proof profile when the trim size is not confirmed.
