# CurriculumPress Biology Theme v2.2

The theme is a subfolder of curriculumpress-studio, not a separate Skill. It implements the author-approved Rule 24 Caladea/green-orange Biology coursebook design.

## Canonical design
- Caladea 12 pt body and figure labels; an approved serif fallback only when Caladea is unavailable, with the substitution recorded.
- 189 × 248 mm coursebook profile, Rule 24 margins, fixed topic banner and italic LO subtitle, orange bottom rule.
- H1 16 pt, H2/panel title 13 pt; semantic whole-body panels with 3 pt left accent; white reading surface for ordinary prose.
- Green/white table headers, alternating rows, explicit fixed column widths, 146.8 mm preferred builder width and 147 mm absolute maximum.
- Figure alt text, unlabelled image-base workflow, no code-drawn living organisms/apparatus, no distortion, caption integrity, clickable Watch it thumbnail/QR/link.

Canonical values live in tokens/design-tokens.json. Complete editorial rules live in ../references/24-coursebook-house-rules.md.

## Contents
- tokens/: palette, typography, page profiles, semantic components and table constraints.
- references/19–23: visual design, component catalogue, formats, page composition and renderer/automation.
- templates/word/: learner and teacher DOCX/DOTX authoring masters.
- templates/libreoffice/: learner and teacher ODT/OTT authoring masters.
- templates/pdf/: editable DOCX and fixed PDF component specimen.
- templates/html/: sample digital page and CSS theme; print parity is not implied without testing.
- scripts/house_style_builder.py: the single canonical Book renderer.
- scripts/build_docx.py: structured JSON adapter over the same renderer; no separate palette or page engine.
- scripts/create_templates.py: reproducible learner/teacher master and format generation.
- scripts/validate_theme.py and tests/: XML/design validation and regression tests.
- samples/: structured specimen JSON and synthetic test assets.

## Build and validate
From the Skill root, run:
    python3 theme/scripts/build_docx.py --input theme/samples/biopress-component-specimen.json --output /tmp/biopress-specimen.docx
    python3 theme/scripts/validate_theme.py --content theme/samples/biopress-component-specimen.json /tmp/biopress-specimen.docx
    python3 theme/tests/test_theme_xml.py

To regenerate templates and design specimen:
    python3 theme/scripts/create_templates.py

This creates DOCX/DOTX, available ODT/OTT and a fixed PDF design specimen from the canonical renderer. Caladea must be installed in the active runtime; do not bundle font binaries.

## A4 proof profile
A4 is an optional JSON-generated proof profile only. No separate A4 authoring master is shipped. It must not replace the Rule 24 189 × 248 mm book master. Both profiles retain the 146.8 mm text column and 147 mm absolute table-width maximum.

## Quick/AWS slim distribution
Keep reusable rules, prompts, tokens, semantic components, authoring templates, builders, tests and validators. After the source bundle has been installed and generated masters have been verified, exclude only reproducible generated output/caches and (if needed) the bootstrap installer/base64 bundle. See ../INSTALL_GUIDE.md and ../PACKAGE_MANIFEST.md.
