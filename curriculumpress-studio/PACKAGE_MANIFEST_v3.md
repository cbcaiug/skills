# CurriculumPress Studio Skill v3 — package manifest

## Package root

`curriculumpress-studio/`

## Root files

- `SKILL.md` — canonical Claude/Codex/OpenCode-compatible Skill instructions.
- `README.md` — overview and installation summary.
- `INSTALL_GUIDE.md` — installation and theme-only patch guidance.
- `CHANGELOG_v2.md`, `CHANGELOG_v3.md` — release history.
- `PACKAGE_MANIFEST.md`, `PACKAGE_MANIFEST_v3.md` — package information.

## Main content

- `references/01`–`18` — workflow, curriculum, pedagogy, activities, assessment, science evidence, illustration, teacher resources, assembly, production, tracker, reference use, tools, CBC prompt integration, table planning, asset-first illustration, multimedia and pagination.
- `templates/` — Markdown authoring templates and CSV evidence registers.
- `examples/` — illustrative proposed S3 Biology outline.
- `tests/` — acceptance plan and local validation report.
- `scripts/` — Skill/register validators and static checks.

## Integrated theme subsystem

`theme/` is part of the same Skill, not a separate Skill.

- `theme/SKILL` companion documentation: `README.md` and theme reference modules 19–23.
- `theme/tokens/design-tokens.json` — canonical colours, component mappings, typography and page profiles.
- `theme/templates/word/` — DOCX and DOTX master templates; provisional trim and A4 working profiles.
- `theme/templates/libreoffice/` — ODT and OTT master templates; provisional trim and A4 working profiles.
- `theme/templates/pdf/` — editable DOCX and fixed eight-page PDF design specimen.
- `theme/templates/html/` — HTML/CSS sample page for a future digital edition.
- `theme/scripts/` — JSON-to-DOCX builder, legacy content adapter, export, render, theme validation and QR generation utilities.
- `theme/samples/` — sample structured JSON input and the comprehensive `biopress-component-specimen.json` component regression specimen (with rendered output/pages).
- `theme/tests/test_theme_xml.py` — DOCX XML regression tests for panels, borders, detachment, pagination and image ratios.
- `theme/requirements*.txt` — required (`python-docx`, `Pillow`) and optional Python dependencies.

## Installation

Recommended complete installation: extract the archive containing `curriculumpress-studio/` into `~/.agents/skills/` after backing up the previous Skill directory. See `INSTALL_GUIDE.md`.

The standalone theme archive is distributed separately for users who intentionally want to patch an existing Skill directory. Extract its `theme/` folder inside the existing `curriculumpress-studio/` directory and replace the relevant Skill instructions and production QA reference as directed in the install guide.

## Important limitations

- The 189 × 248 mm profile is provisional and must be checked against current NCDC requirements and printer specifications.
- A4 variants are supplied for working proofs.
- The JSON-to-DOCX generator supports common semantic blocks and is a starter production engine, not a complete desktop-publishing suite.
- The only approved DOCX/PDF route is JSON → DOCX → LibreOffice → PDF → rendered inspection. ReportLab, Markdown-to-PDF converters and other improvised renderers must not be used as a fallback. A plain white page with coloured headings is a FAILED theme application.
- The design specimen is illustrative, not approved NCDC learner content.
