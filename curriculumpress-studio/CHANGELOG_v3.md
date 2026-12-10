# CurriculumPress Studio Skill v3 changes

## Visual design system integrated into the Skill
- Added `theme/` as a first-class subfolder of the existing Skill; it is not a separate Skill.
- Added canonical design tokens for Biology green, learning teal, application amber, assessment blue, safety red, enrichment purple and teacher slate, including pale panel tints.
- Added semantic styles for chapter openers, competencies, learning outcomes, core explanation, definitions, recall, exploration, activities, practicals, safety, misconceptions, context, differentiation, checks, assessment, AoI, teacher-only resources, video resources, figures, tables, summaries and references.
- Added component catalogue, layout and pagination rules, template/format guide and production automation guide.

## Actual templates and outputs
- Added DOCX and DOTX authoring templates.
- Added ODT and OTT LibreOffice templates.
- Added A4 working and provisional 189 x 248 mm trim variants.
- Added editable DOCX and PDF design specimen covering all major semantic components.
- Added HTML/CSS sample digital theme.

## Automation
- Added JSON-to-DOCX generator supporting headings, paragraphs, callouts, lists, tables, figures, figure placeholders, side-by-side composition and video resource blocks.
- Added export helper for PDF, DOTX, ODT and OTT.
- Added render helper and theme validator.
- Added optional QR generator for verified HTTPS media URLs.

## Skill behaviour
- Replaced the root `SKILL.md` with complete v3 instructions.
- Made the visual theme mandatory for styled document production.
- Explicitly routes agents to read theme references and use design tokens/templates/scripts.
- Added installation guide for the author's global `~/.agents/skills/curriculumpress-studio/` setup.

## Status
- Theme templates and specimen were generated and rendered in LibreOffice.
- Visual specimen pages were inspected after rendering.
- JSON-to-DOCX generator smoke test passed.
- Theme static validation passed.
- Cross-application parity with Microsoft Word and long-form print prepress remain human acceptance tests.


## CurriculumPress consolidation — Rule 24 and Caladea Coursebook Theme v2.2
- Adopted the complete author-approved coursebook house rules as the authoritative standard for adaptive openings, A–E learner checks, Item C, AoI, figures, image prompts, code-drawing restrictions, Watch it panels, page geometry, typography, table widths, numbering and upload QA.
- Added a portable project-space/file-governance standard for Quick/AWS and local IDE workspaces; kept AGENTS.md as a short adapter and HANDOVER.md as project-state record.
- Bundled four exact CBC AI Tool HTML prompts with upstream Git blob SHA checks and conditional-use routing.
- Unified the Caladea 12 pt green/orange coursebook design with the richer semantic component catalogue and a shared Book renderer plus JSON adapter.
- Added a reproducible Quick/AWS full/slim package strategy; exclusions are limited to generated output/caches and bootstrap files after template expansion.
- Kept Reviewer independent and non-destructive; it consumes Studio rules by relative sibling references instead of duplicating the authoring standard.
- Reconciled assessment terminology to “scores”, panel accents to 3 pt, KDE Neon ODT/OTT master preference, figure-reference checks and adaptive 5E opening guidance.
- Added a validation workflow to install the theme bundle, regenerate templates, run package/prompt/theme checks, render template proofs and produce full/slim ZIP candidates.
