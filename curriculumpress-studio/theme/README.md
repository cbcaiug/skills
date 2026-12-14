# CurriculumPress Biology Theme v2.2

The theme is a subfolder of `curriculumpress-studio`, not a separate Skill. It implements the author-approved Rule 24 Caladea/green-orange Biology coursebook design.

## Canonical design

- Caladea 12 pt body and figure labels; approved serif fallback only when Caladea is unavailable, with the substitution recorded.
- 189 × 248 mm book profile, Rule 24 margins, fixed topic banner and italic LO subtitle, orange bottom rule.
- H1 16 pt, H2/panel title 13 pt; semantic whole-body panels with 3 pt left accent; white reading surface for ordinary prose.
- Green/white table headers, alternating rows, explicit fixed column widths, 146.8 mm builder target and 147 mm absolute maximum.
- Figure alt text, unlabelled image-base workflow, no code-drawn living organisms/apparatus, no distortion, caption integrity, clickable Watch it thumbnail/QR/link.

The canonical values are in `tokens/design-tokens.json`. The complete editorial rules are in `../references/24-coursebook-house-rules.md`.

## Contents

- `tokens/`: palette, typography, page profiles, semantic components, figure and table constraints.
- `references/19–23`: visual design, component catalogue, template formats, page composition and rendering/automation.
- `templates/word/`: learner and teacher DOCX/DOTX authoring masters in the Rule 24 book-trim profile.
- `templates/libreoffice/`: learner and teacher ODT/OTT masters in the Rule 24 book-trim profile.
- `templates/pdf/`: editable DOCX and fixed PDF multi-page component specimen.
- `templates/html/`: sample digital page and CSS theme; print parity is not implied without separate testing.
- `scripts/house_style_builder.py`: the single canonical `Book` renderer.
- `scripts/build_docx.py`: structured JSON adapter over the same renderer; no separate palette or page engine.
- `scripts/create_templates.py`: reproducible learner/teacher master and format generation.
- `scripts/validate_theme.py`, `tests/`: XML/design validation and regression tests.
- `samples/`: structured specimen JSON and synthetic assets used only for tests.

## Build the specimen and validate the engine

```bash
python3 theme/scripts/build_docx.py \
  --input theme/samples/biopress-component-specimen.json \
  --output /tmp/biopress-specimen.docx
python3 theme/scripts/validate_theme.py \
  --content theme/samples/biopress-component-specimen.json \
  /tmp/biopress-specimen.docx
python3 theme/tests/test_theme_xml.py
```

## Regenerate templates and design specimen

```bash
python3 theme/scripts/create_templates.py
python3 theme/scripts/validate_theme.py \
  theme/templates/word/BioPress_Authoring_Master.docx \
  theme/templates/word/BioPress_Teacher_Resource_Master.docx
python3 theme/tests/test_theme_xml.py
```

This creates DOCX/DOTX, ODT/OTT, and a fixed PDF design specimen from the canonical renderer. Caladea must be installed in the active runtime; do not bundle font binaries.

## Optional A4 proof output

A4 is available as an optional JSON build profile for temporary review proofs; it is not shipped as a separate authoring master and must never replace the Rule 24 189 × 248 mm book master. Both profiles preserve the same 146.8 mm text column and 147 mm absolute table-width limit.

## Quick/AWS slim distribution

Keep all reusable rules, prompts, tokens, semantic components, authoring templates, builders, validators and tests. Exclude only reproducible generated output/caches such as `theme/samples/output/`, `__pycache__/`, bytecode, temporary renders and local logs. See `../PACKAGE_MANIFEST_v4.md`.

An XML pass or successful PDF export does not prove publication readiness. Inspect every final rendered page and complete scientific, curriculum, rights, source, accessibility and human-review gates.
