# CurriculumPress Studio Skill

A reusable authoring and production Skill for Uganda NCDC-aligned secondary Biology coursebooks (S1–S6).

## Included
- Outline-first, author-approved LO-by-LO authoring workflow with adaptive 5E openings.
- Curriculum/progression, pedagogy, activities, assessment, practical science, evidence, illustrations, rights, multimedia, pagination and publishing references.
- Complete author-approved house rules and portable project-space/file-governance standards.
- Four exact CBC AI Tool prompt copies with upstream paths/Git blob SHAs; conditional use only.
- Caladea design tokens, shared rendering engine, templates, validators and regression tests.
- Separate independent Reviewer Skill; it never edits manuscripts.

## Installation
Keep the Skill as one folder named curriculumpress-studio with SKILL.md at the root. theme/, prompts/, references/, templates/, scripts/ and tests/ remain inside it.

## Typography and page profile
Caladea 12 pt is the canonical body and figure-label face. Page geometry, banner, panels, tables, footer and figure rules are in Rule 24 and theme/tokens/design-tokens.json. Check Caladea in the active runtime; disclose an approved serif fallback rather than silently substituting a sans-serif. Do not bundle font binaries.

## Quick/AWS package size
Keep reusable rules, prompt sources, templates, builder and tests. A slim upload ZIP may omit generated sample renders/outputs, caches and bytecode only. Never remove Rule 24, source prompts, authoring templates or validators.
