# CurriculumPress Studio Skill

A reusable authoring and production Skill for Uganda NCDC-aligned secondary Biology coursebooks (S1–S6).

## Included
- Outline-first, author-approved LO-by-LO authoring workflow with adaptive 5E openings.
- Curriculum/progression, pedagogy, activities, assessment, practical science, Biology evidence, illustrations, rights, multimedia, pagination and publication references.
- Complete author-approved Rule 24 house rules and portable project-space/file-governance standards.
- Four exact CBC AI Tool prompt copies with upstream paths/Git blob SHAs; conditional use only.
- Caladea Coursebook Theme v2.2 source bundle, semantic components, canonical shared renderer, JSON adapter, Word/LibreOffice/PDF authoring templates, validators and regression tests.
- Separate independent Reviewer Skill; it consumes shared Studio rules and never edits manuscripts.

## Installation
Keep this Skill as a folder named curriculumpress-studio with SKILL.md at its root. The Reviewer folder must remain a sibling because it consumes shared Studio rules.

After a fresh clone or pull, run from the repository root:

    python3 curriculumpress-studio/scripts/install_theme_bundle.py

This verifies the compact 47.8 KB theme archive, expands reusable source and tests, and regenerates learner/teacher DOCX/DOTX, ODT/OTT and the PDF design specimen where LibreOffice is available.

Caladea 12 pt is the canonical body and figure-label face. Check its availability in the active rendering environment. Liberation Serif is the approved serif fallback; record the substitution if used. Never bundle font binaries.

## Page profile and design
The canonical coursebook profile is 189 × 248 mm with Rule 24 margins. The fixed topic banner, variable LO subtitle, green/orange identity, semantic whole-body panels, 146.8 mm preferred/147 mm maximum table width, figure rules and footer are defined by Rule 24 and the canonical theme tokens.

## Quick/AWS ZIP
For the first upload, include both Skills, all reusable rules, prompts, theme source, generated authoring templates, builder, adapter, validators and tests. Once the theme installer has succeeded and every template is present, a slim ZIP may omit generated caches/renders and the bootstrap bundle parts/installer. Never remove Rule 24, the four prompt snapshots, authoring templates or validation tools. See INSTALL_GUIDE.md and PACKAGE_MANIFEST.md.
