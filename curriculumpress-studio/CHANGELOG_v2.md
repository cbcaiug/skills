# CurriculumPress Studio Skill v2 — changelog

## Added
- Purposeful table/data planning, source provenance, chapter-scoped numbering and cross-reference controls.
- Asset-first figure workflow: complete prompts in the outline, early user asset upload, stable ID matching, visual preflight, aspect-ratio preservation, layout recommendations and placement checks.
- Dedicated multimedia planning: exact URL, creator, duration/timestamp, captions/transcript, access checks, print QR/short URL, digital hyperlink/embed distinction and offline fallback.
- Page-composition planning: full-page, half-page, side-by-side, inline and multi-panel patterns.
- Strict pagination guidance for paragraph integrity, headings, captions, table rows, lists, question stems and practical instructions.
- Expanded outline and section-draft templates plus table, asset, media and page-composition registers.
- Expanded acceptance tests from 10 to 17.

## Changed
- Main Skill now routes table, asset, multimedia and pagination tasks to dedicated references.
- DOCX/PDF QA now explicitly checks split sentences/paragraphs, figure-caption separation, table row integrity, image distortion and QR/link targets.
- Tracker guidance now describes the additional registers without claiming that existing workbooks already contain new tabs.
- Validator now follows Anthropic's current documented `name`/`description` field limits and canonical `SKILL.md` filename.

## Retained
- Outline-only first response for new LO scope.
- Explicit author approval before drafting.
- LO-by-LO default, with related LOs mapped together but not silently merged.
- Exact NCDC wording and KUSVA preservation.
- Prior-learning analysis mandatory; visible recall activity optional.
- Separate learner and teacher resources.
- Human scientific, editorial, rights and publication gates.

## Not claimed
- No live Claude behavioural tests have been run.
- No automatic access to the author's file library, browser, image generator, Word or PDF tools is created by this Skill.
- No scientific, legal, licensing or NCDC approval is implied.
