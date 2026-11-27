# CurriculumPress Biology Theme v1.0

This is the visual-design and document-production subsystem for the `curriculumpress-studio` Skill. It is a folder inside the Skill, not a second Skill.

## Contents
- `tokens/design-tokens.json`: canonical colours, typography, page profiles and semantic components.
- `references/`: design system, component catalogue, template formats, page layout and automation procedures.
- `templates/word/`: Word-compatible `.docx` and `.dotx` authoring templates in provisional-trim and A4-working variants.
- `templates/libreoffice/`: native `.odt` and `.ott` templates in provisional-trim and A4-working variants.
- `templates/pdf/`: editable DOCX and fixed PDF design specimen.
- `templates/html/`: HTML/CSS theme for a future digital edition.
- `scripts/`: JSON-to-DOCX builder, legacy content adapter, export, render, validation and QR-code utilities.
- `samples/`: structured JSON examples, including the full component specimen.
- `tests/`: DOCX XML regression tests (panel shading, left borders, detachment, pagination, image ratios).
- `requirements.txt`: required Python dependencies (`python-docx`, `Pillow`).
- `requirements-optional.txt`: optional QR-code dependency.

## Recommended use on KDE Neon
Use the LibreOffice `.ott` template for manual authoring or the `.odt` master for native editing. For automated generation, use the JSON-to-DOCX builder, then convert to ODT/PDF with LibreOffice. Python 3, `python-docx`, `Pillow` and LibreOffice are required for the automated document-production route.

Example (single authoritative pipeline):
```bash
python3 scripts/adapt_content.py --input content-v1.json --output content-v2.json --images-dir images
python3 scripts/build_docx.py --input content-v2.json --output /tmp/biopress-sample.docx
python3 scripts/validate_theme.py --content content-v2.json /tmp/biopress-sample.docx
python3 tests/test_theme_xml.py
bash scripts/export_formats.sh /tmp/biopress-sample.docx /tmp/biopress-exports
```

The sample JSON is illustrative. Replace it with approved content; never treat its example wording or values as verified curriculum content.

## Nested semantic panels

A `panel` block (legacy alias `callout`) receives the full component treatment: tinted body, 2.5 pt left accent border, coloured title and internal padding. The body supports nested `blocks`:

```json
{
  "type": "panel",
  "kind": "getting_started",
  "title": "GETTING STARTED",
  "keep_together": true,
  "blocks": [
    {"type": "paragraph", "text": "You have already studied specialised cells."},
    {"type": "list", "items": ["Identify two specialised cells.", "State one adaptation of each."]},
    {"type": "table", "caption": "Table 1. Comparison", "headers": ["Cell", "Adaptation"], "rows": [["Root hair", "Long projection"]]},
    {"type": "figure", "image_path": "images/F-01.jpeg", "caption": "Figure 1. Example."}
  ]
}
```

Supported nested types: `paragraph`, `heading`, `list`, `table`, `figure`, `link`. The whole body is rendered inside the shaded cell. A white reading surface is used for `core_explanation`, `think_predict`, `stop_think` and `individual_activity`.

## Validation

`validate_theme.py` inspects DOCX XML and cross-checks it against the structured content. It fails if a full-panel component has only a coloured heading, if the left border is below 2 pt, if shading is missing, if panel body text is detached, if table headers/rows or figure captions are unstyled, if images are distorted/missing, or if pagination protection is absent. `tests/test_theme_xml.py` additionally proves that a deliberately detached panel is rejected.

A plain white page with coloured headings is a **FAILED** theme application. Do not generate the PDF with ReportLab, Markdown converters or another improvised renderer; export the DOCX master with LibreOffice and inspect every rendered page.

## Optional QR code support
Install `python3 -m pip install -r requirements-optional.txt`, then use `scripts/generate_qr.py` only for verified HTTPS resource URLs. QR codes do not replace readable URLs or offline alternatives.

## Important print note
The 189 x 248 mm page profile is provisional. Confirm the currently applicable NCDC specification and printer requirements before final production. The A4 profile is for working proofs. Do not assume PDF export alone proves print readiness.

## Installation options

### Recommended: complete Skill replacement

Install the complete `CurriculumPress_Studio_Skill_v3.zip` so `SKILL.md`, the editorial references and this entire `theme/` directory are version-aligned. Extract the `curriculumpress-studio/` folder into `~/.agents/skills/` after backing up the existing folder.

### Theme-only update to an existing Skill folder

The standalone theme ZIP has a top-level `theme/` folder. Extract it **into the existing Skill root** (for example `~/.agents/skills/curriculumpress-studio/`). The final path must be `~/.agents/skills/curriculumpress-studio/theme/`. Do not extract it into a sibling directory and do not install it as a separate Skill.

After adding the theme-only folder, replace the existing root `SKILL.md` with the supplied v3 `SKILL.md` and replace `references/10-document-production-and-qa.md` with the v3 copy. The root Skill instructions explicitly direct agents to load theme references, tokens, templates and scripts. The complete Skill ZIP is safer because it keeps every file version-aligned.
