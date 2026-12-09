# Scientific illustrations, image sourcing, rights and accessibility

## 1. Choose the right visual type

- **Real photograph:** organisms, specimens, habitats, field scenes, visible experiments and contexts where authentic appearance matters.
- **Authentic micrograph:** real microscopic appearance when recognition of actual tissue/cells matters.
- **Scientific schematic/vector:** structures, anatomy, cells, organs and mechanisms.
- **Process diagram/infographic:** cycles, sequences, pathways, causal relationships and comparisons.
- **Contextual illustration:** conceptual scenes, settings and scenarios, including AI-generated artwork clearly identified as illustrative.
- **Graph/table/map:** use data and evidence faithfully with clear axes, units and legends.

Never describe AI-generated artwork as a genuine photograph or micrograph. If a schematic is simplified, label it accordingly; use “schematic, not to scale” where needed.

## 2. Required illustration brief

Each figure brief should contain:
1. Unique figure ID.
2. Target LO and learning purpose.
3. Exact proposed insertion point/anchor.
4. Image type.
5. Draft learner-facing caption.
6. Meaningful alt text.
7. Style and visual language.
8. Orientation, aspect ratio and final placement size where known.
9. Subject and every required organism/structure/component.
10. Composition, spatial relationships, scale and flow direction.
11. Exact label list, arrows, legends and scale bars.
12. Palette, contrast and grayscale requirements.
13. Scientific constraints and features that must not be implied.
14. Source or generation strategy.
15. Rights/permission and attribution status.
16. Reviewer, asset version and visual QA status.

Use `../templates/figure-brief-template.md`. For advance prompt generation, uploaded-image matching, orientation/resolution checks and placement, follow `16-asset-first-illustration-production.md` and update `../templates/asset-intake-register.csv`.

## 3. AI illustration prompts

Make prompts self-contained; do not depend on chat history. Specify exact structures, arrangement, orientation, relationships, visible detail, prohibited implications, educational purpose and print requirements. For coursebook AI bases, follow Rule 24: request no embedded text, labels, annotations, arrows, letters or numbers; use the unlabelled result as the only base and add verified labels later as editable vector/text elements. Inspect any labelled/reference version independently for scientific errors. Independently verify every label and biological structure.

AI image models can produce attractive but anatomically incorrect images. A Biology subject reviewer must inspect every substantive scientific figure before publication.

## 4. User-provided and externally sourced images

A user upload is not proof of publication permission. For every external asset record exact creator, source URL, file/version, licence or permission, date checked, commercial-use conditions, required attribution and evidence. Check figure-level acknowledgements and third-party rights, not only the hosting website's general licence.

Do not assume Google Images search results are reusable. Do not copy a figure from a commercial textbook or ask image AI to make a close redraw of it. Create original art from factual scientific references.

## 5. AI-generated image rights

Record platform/provider, model/version if visible, date, exact prompt, edits and the terms applicable at generation. Do not claim AI images are automatically copyright-free, exclusive or cleared for commercial publication. Human review of legal/rights conditions remains necessary.

## 6. Accessibility and production

Alt text should convey the educational purpose and essential information, not merely repeat the caption. Ensure adequate contrast, readable labels at final size, clear leader lines, distinguishable patterns/line types and understandable grayscale reproduction. Put critical explanatory information in the surrounding text or accessible table, not only in colour.

## 7. Figure release gate

A figure is not release-ready until both are complete:
- **Scientific review:** structure, labels, scale, relationship, orientation and caption verified.
- **Rights clearance:** source/permission and attribution verified.

If either is pending, exclude from the release build or use a cleared replacement.


## 8. Advance asset preparation

Figure prompts should be supplied during the approved-outline planning stage so the author can generate or source visuals before final notes assembly. Use stable figure IDs in filenames and registers. Do not wait until document production to discover that important diagrams are missing. Follow `16-asset-first-illustration-production.md`.


## 9. Author-generated image bases and code-drawing restriction

The agent must not use its own image-generation tool for coursebook figure bases. Write a complete, self-contained prompt for the author to run externally; use the returned unlabelled version as the figure base. A labelled/reference version is only for interpretation and must itself be checked against the science.

Never programmatically draw laboratory apparatus or living organisms, organs, tissues, cells or cell structures as a coursebook figure base (including matplotlib, PIL or SVG). Use a rights-cleared source image or an author-generated AI image as the base. Code may add labels, leader lines, filled circular markers, crop masks and callouts only. Abstract flowcharts, graphs and non-representational diagrams are permitted.
