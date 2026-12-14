# 21 — Document templates and supported formats

## 1. Authoring masters

The `theme/templates/` assets are regenerated from the canonical tokens and shared `Book` renderer. A file restored from an older repository version is not assumed to comply merely because it exists.

| Location | File | Purpose |
|---|---|---|
| `templates/word/` | `BioPress_Authoring_Master.docx`, `.dotx` | Editable/reusable learner-notes master and Word template, 189 × 248 mm |
| `templates/word/` | `BioPress_Teacher_Resource_Master.docx`, `.dotx` | Editable/reusable teacher-resource master and Word template, 189 × 248 mm |
| `templates/libreoffice/` | `BioPress_Authoring_Master.odt`, `.ott` | Native editable/reusable learner-notes master and template |
| `templates/libreoffice/` | `BioPress_Teacher_Resource_Master.odt`, `.ott` | Native editable/reusable teacher-resource master and template |
| `templates/pdf/` | `BioPress_Design_Specimen.docx`, `.pdf` | Editable and fixed, multi-page design/component specimen; not a blank manuscript template |
| `templates/html/` | `BioPress_Sample_Page.html`, `BioPress_Theme.css` | Sample digital-page theme, subject to separate responsive/accessibility QA |

Only 189 × 248 mm authoring masters are shipped. The optional `a4_working_proof` profile can be requested through structured JSON for a specific proof, but A4 master files are not included and must never replace the Rule 24 book-trim masters by default.

## 2. Template alignment gate

Before packaging or updating a master, validate:
- 189 × 248 mm page size and Rule 24 margins;
- Caladea 12 pt body and figure labels (or explicitly recorded approved serif fallback);
- fixed topic banner title, variable italic LO subtitle and orange rule;
- H1/H2 hierarchy, semantic whole-body panels and 3 pt left borders;
- correct learner/teacher footer, page-number field and page balance;
- green table headers, alternating rows, explicit fixed column widths and 146.8 mm target / 147 mm absolute maximum;
- figure captions, alt text, preserved image ratios and no-hyphenation properties;
- Watch it thumbnail/QR/link composition and the printed-vs-digital delivery distinction;
- all other applicable requirements in `references/24-coursebook-house-rules.md`.

The learner and teacher masters are distinct: the teacher master contains facilitation, answers, teacher-only panels and a coursebook Item C scoring-guide scaffold. Teacher-only content must never leak into the learner edition.

## 3. Single editable master

For KDE Neon/LibreOffice, prefer ODT/OTT for native editing; retain DOCX/DOTX for Word compatibility. For automated generation, use the shared `Book` renderer to create the DOCX master, then export ODT/PDF companions with LibreOffice. Do not independently maintain substantively different DOCX and ODT versions.

PDF is proof/delivery format, not the substantive editing master. Export PDF from the approved editable document. The design specimen PDF is a fixed visual reference and is not the learner/teacher template.

## 4. Page profiles

- `book_189x248`: author-approved 189 × 248 mm page, L 21.2, R 21.0, T 19.0, B 22.0 mm; 146.8 mm text width.
- `a4_working_proof`: optional 210 × 297 mm JSON proof profile, L/R 31.6 mm and T/B 25 mm; 146.8 mm text width. It does not have a separately shipped master template.

The book profile remains subject to confirmation against current NCDC specifications and printer requirements before publication lock. A4 is a proof/workbench profile, not a print-size assumption and not the default coursebook master.

## 5. Build and export chain

There is one rendering engine:

```text
approved content model
  -> theme/scripts/build_docx.py (JSON adapter)
  -> theme/scripts/house_style_builder.py (canonical Book renderer)
  -> DOCX master
  -> LibreOffice headless export
  -> ODT / PDF companions
  -> rendered-page inspection
```

The JSON adapter is not a competing renderer. Direct Python scripts and JSON content must use the same tokens, page geometry, component semantics, width enforcement, typography and pagination helpers.

Do not use ReportLab, WeasyPrint, Markdown-to-PDF converters or another improvised independent renderer for standard textbook DOCX/PDF production. Do not patch only the exported PDF to conceal a defect in the editable source.

## 6. Quality gate

Run the Studio/package validator, theme XML tests, prompt SHA test and template tests. Render every learner/teacher master and the component specimen; inspect each page at normal reading size and at 100% where needed. Inspect panels, tables, figures, media/QR, footer, captions, pagination, image labels and page balance. A successful export is not proof of design compliance.
