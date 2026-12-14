# 23 — Template engine, builders and automation

## 1. Canonical architecture

`theme/scripts/house_style_builder.py` is the only document-rendering engine. It defines the `Book` API and reads `theme/tokens/design-tokens.json` as its single source of truth for typography, colours, semantic components, page profiles, table limits and banner settings.

`theme/scripts/build_docx.py` is a JSON/content-model adapter over that engine. `theme/scripts/create_templates.py` regenerates the learner/teacher DOCX/DOTX, ODT/OTT and design specimen from the shared renderer. It validates and translates structured blocks into `Book` calls. It must not have its own palette, page geometry, independent component styles or alternate DOCX rendering path. Direct Python scripts and the JSON interface must produce the same house style.

Topic-specific authoring scripts may call `Book`, but they belong in the project workspace under `03 Production tools/Topic N.N build scripts and figures/`, not in the reusable Skill ZIP.

## 2. Dependencies

- Python 3.10+ (or compatible current Python 3).
- `python-docx` and `Pillow` from `theme/requirements.txt`.
- `lxml` for XML ordering/package-cleaning helpers.
- LibreOffice Writer (`soffice`) for ODT/OTT/PDF export.
- `pdftoppm` or an equivalent renderer for PDF page images.
- Optional QR library specified by `theme/requirements-optional.txt`.

Use a virtual environment where appropriate. Do not bundle fonts; check Caladea in the actual runtime and disclose any approved serif fallback.

## 3. Book API and JSON adapter

The canonical `Book` interface supports:
- Topic banner with fixed one-line topic title and variable italic LO subtitle.
- H1/H2, rich-text paragraphs, labels and numbered/alphabetic/sub/bulleted/checkbox lists.
- Semantic full-body panels, white-rule components and title-band practical components.
- Explicit-width tables with fixed layout, repeated header, alternating rows and row integrity.
- Figures with meaningful alt text and captions.
- Watch it blocks with clickable thumbnail and QR, title/channel/verified duration/link/viewing purpose.
- Clickable source references, spacing and page breaks.
- Package cleanup that removes hidden DOCX web-extension/add-in content before upload.

The JSON adapter supports matching semantic blocks (paragraph, heading, list, panel/callout, table, figure, figure placeholder, video, source/link, page break, spacer, chapter opener and supported side-by-side layouts). Nested blocks must remain inside their semantic panel container.

For a figure, require `image_path`, `number`, `caption`, `width_mm` where needed and meaningful `alt_text`. For a Watch it block, require the author-approved thumbnail and QR assets, title, channel/source and verified URL; include duration only when checked. The component is not a video player.

## 4. Non-negotiable builder enforcement

- Load page profiles, colours, fonts and semantic component styles from tokens.
- Enforce the 146.8 mm preferred / 147 mm maximum table width at render time; reject over-width content instead of silently clipping or shrinking.
- Require explicit column widths or a safe adapter-generated width plan; verify the grid-column sum matches the declared fixed table width.
- Enforce one-line fixed topic title; allow deliberate line breaks only in the LO subtitle.
- Apply 3 pt full-panel borders and ensure all nested body blocks stay inside the panel container.
- Apply no-hyphenation to headings/captions/table headers, keep-with-next and short-paragraph/row protection.
- Set meaningful image alt text and preserve aspect ratios.
- Preserve clickable media/source links and accurate Watch it metadata.
- Strip hidden web-extension/add-in parts from DOCX before upload; verify ZIP integrity after cleanup.

## 5. Commands

Build from a structured JSON file:

```bash
python3 theme/scripts/build_docx.py --input content.json --output /path/to/output.docx
```

Select the optional proof profile explicitly when needed:

```bash
python3 theme/scripts/build_docx.py --input content.json --output /path/to/proof.docx --page-profile a4_working_proof
```

The default is `book_189x248`; A4 master files are not shipped.

Validate and run tests:

```bash
python3 theme/scripts/validate_theme.py --content content.json /path/to/output.docx
python3 theme/scripts/validate_theme.py /path/to/learner-master.docx /path/to/teacher-master.docx
python3 theme/scripts/validate_theme.py /path/to/a4-proof.docx
python3 theme/tests/test_theme_xml.py
python3 scripts/validate_skill.py
python3 scripts/static_scenario_checks.py
python3 scripts/validate_prompt_library.py
```

Export companion formats from the DOCX master:

```bash
bash theme/scripts/export_formats.sh /path/to/output.docx /path/to/exports
```

Render pages for visual inspection:

```bash
bash theme/scripts/render_and_inspect.sh /path/to/output.docx /path/to/rendered
```

## 6. Tests and specimen assets

`theme/scripts/create_templates.py` regenerates the learner and teacher DOCX/DOTX and ODT/OTT masters in the canonical 189 × 248 mm book profile, plus the component design specimen. A4 is an optional JSON proof profile, not a separately shipped authoring master. `theme/samples/biopress-component-specimen.json` exercises semantic components, tables, images, nested panel bodies, a Watch it mock-up and links. The corresponding `theme/samples/assets/` assets are synthetic test fixtures only; they are not coursebook illustrations or real media. The abstract geometric image does not depict a living thing or apparatus and is used solely to test image placement/alt text.

The XML regression suite checks full-panel shading/borders/body nesting, fixed widths, page profiles, Caladea, no-hyphenation, alt text, image aspect ratio, table header repetition, row integrity, Watch it relationships and deliberate failure cases. `validate_theme.py` checks the produced DOCX XML and optional content model. Package validators check references/prompts/templates and Python syntax.

A passing XML test is not proof of scientific accuracy, rights clearance, accessibility or visual quality. Render and inspect every page before calling a document complete.

## 7. Quick/AWS distribution strategy

The reusable Skill package keeps all editorial rules, prompt references, house-style templates, builders, tests and validators. For a size-limited upload, omit reproducible output caches only: `theme/samples/output/`, `__pycache__/`, bytecode, temporary renders and logs. Never remove `references/24–26`, `prompts/`, token files, Word/LibreOffice master templates, the shared renderer, JSON adapter, required tests, validators or practical/report templates.
