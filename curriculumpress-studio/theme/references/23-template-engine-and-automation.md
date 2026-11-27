# Template engine and automation

The theme is not only a style guide. It includes editable templates, a visual specimen and a small JSON-to-DOCX builder.

## Dependencies
- Python 3.10+ (or a compatible current Python 3 release).
- `python-docx` and `Pillow` packages; install with `python3 -m pip install -r theme/requirements.txt` if missing.
- LibreOffice Writer for ODT/OTT/PDF exports (native `libreoffice`/`soffice`, or a user Flatpak `org.libreoffice.LibreOffice` install; the export scripts resolve either).
- `pdftoppm` for PNG rendering in the supplied shell helper (optional; another PDF renderer can be used).
- Optional QR generation: `python3 -m pip install -r theme/requirements-optional.txt`.

Do not install globally on managed systems if a virtual environment is preferred.

## Templates supplied

- `theme/templates/word/BioPress_Authoring_Master.docx` and `.dotx`: provisional 189 x 248 mm trim profile.
- `theme/templates/word/BioPress_Authoring_Master_A4.docx` and `.dotx`: A4 working-proof profile.
- `theme/templates/libreoffice/BioPress_Authoring_Master.odt` and `.ott`: provisional trim profile.
- `theme/templates/libreoffice/BioPress_Authoring_Master_A4.odt` and `.ott`: A4 working-proof profile.
- `theme/templates/pdf/BioPress_Design_Specimen.docx` and `.pdf`: editable/fixed visual references, not blank templates.
- `theme/templates/html/BioPress_Sample_Page.html` and `BioPress_Theme.css`: sample digital edition theme.

## Build a DOCX from structured JSON

```bash
python3 theme/scripts/adapt_content.py --input content-v1.json --output content-v2.json --images-dir images
python3 theme/scripts/build_docx.py --input content-v2.json --output /path/to/output.docx --page-profile working_proof
```

Supported top-level blocks: `heading`, `paragraph`, `list`, `table`, `figure`, `figure_placeholder`, `panel` (legacy alias `callout`), `video`, `link`, `page_break`, `spacer` and `chapter_opener`. Supported nested panel children: `paragraph`, `heading`, `list`, `table`, `figure`, `link` and `spacer`.

A panel receives the full component treatment — pale body shading, a prominent 2.5 pt left accent border, coloured uppercase title, internal padding and keep-together — with **all** body blocks nested inside the container cell. Panel `kind` values should match `theme/tokens/design-tokens.json`; the variant (full tint, white with teal rule, title band, chapter fill) is derived from the token's `style`. For an image use `type: figure`, an existing `image_path`, `caption`, optional `layout` and optional `width_mm`. A `video` block accepts `url`, `title`, `purpose`, `fallback`, `link_text` and a `qr_path` generated from a verified URL. Do not supply a figure or media resource that has not passed scientific, accessibility and rights review.

`theme/samples/biopress-component-specimen.json` exercises every semantic component and nested block type; its output is in `theme/samples/output/`.

## Generate a QR code for a verified resource

```bash
python3 theme/scripts/generate_qr.py --url 'https://verified.example/resource' --output /path/to/resource-qr.png
```

Use only a URL that has been checked and approved. A QR code does not replace a readable fallback URL or an offline alternative.

## Export companion formats

```bash
bash theme/scripts/export_formats.sh /path/to/output.docx /path/to/exports
```

This produces PDF, ODT and OTT variants from the single DOCX master. Inspect conversions because Word and LibreOffice may interpret some advanced layout features differently. ReportLab, Markdown-to-PDF converters and other improvised renderers are not part of this pipeline and must not be substituted.

## Render pages

```bash
bash theme/scripts/render_and_inspect.sh /path/to/output.docx /path/to/rendered
```

## Validate

```bash
python3 theme/scripts/validate_theme.py --content content-v2.json /path/to/output.docx
python3 theme/tests/test_theme_xml.py
```

Validation inspects DOCX XML (not just the JSON): panel body shading, left-border thickness, title/body attachment, caption styles, table headers and banding, image existence/ratios, and keep/keepNext pagination protection. It fails when a component has only a coloured heading and its body sits outside the panel. The regression suite additionally proves that a deliberately detached panel is rejected. Full visual QA still requires rendering and inspecting every PDF page.

The generator is a starter engine, not a full desktop-publishing system. It handles common semantic blocks and basic layouts. For complex multi-column layouts, mixed orientation, print imposition or advanced cross-reference fields, use an appropriate publishing application or extend the builder using the same design tokens. The agent must be honest about its execution environment and never claim a render/inspection that did not occur.
