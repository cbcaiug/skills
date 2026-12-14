# Phase 2 — CurriculumPress theme and template validation results

**Run date:** 9 December 2026  
**Branch:** `feat/curriculumpress-skill-consolidation`  
**Scope:** Caladea/Rule 24 theme, shared Book renderer, JSON adapter, learner/teacher masters, HTML/CSS sample, theme regression and package-level checks.

## Results completed in the local build environment

| Check | Result | Evidence / limitation |
|---|---|---|
| Canonical font availability | PASS | `fc-match Caladea` resolved to `Caladea-Regular.ttf`; font files are not bundled. |
| Token JSON | PASS | Parsed; includes `book_189x248` and optional `a4_working_proof`, Caladea, semantic component mappings and 146.8 mm text width. |
| Static authoring rules | PASS | `python scripts/static_scenario_checks.py`; 17/17 checks passed, including adaptive 5E entry and restrictions on code-drawn organisms/apparatus. |
| Python syntax | PASS | All Studio `scripts/*.py` and `theme/scripts/*.py` compiled with `py_compile`. |
| Theme XML regression | PASS | `python theme/tests/test_theme_xml.py`; panels/borders, panel-body attachment, alt text, fixed widths, title/page-profile guards and intentional rejection cases passed. |
| Learner master DOCX | PASS | `validate_theme.py`; Caladea, Rule 24 book profile, semantic panels, fixed table widths and pagination passed. |
| Teacher-resource master DOCX | PASS | `validate_theme.py`; Caladea, Rule 24 book profile, teacher-only panels, scoring-guide scaffold and table widths passed. |
| Component specimen DOCX | PASS | `validate_theme.py`; 30 semantic panels, figure caption, 2 images, table grid and width limit passed. |
| Learner master rendered pages | PASS | 2 pages rendered and visually inspected. |
| Teacher-resource master rendered pages | PASS | 3 pages rendered and visually inspected. |
| Component specimen rendered pages | PASS | All 7 pages rendered and visually inspected. Watch it two-column layout, QR/link, panels, tables, captions and abstract figure test fixture inspected. |
| PDF specimen | PASS | Exported from DOCX and independently rendered to 7 page images; all pages inspected. |
| Word/ODF package integrity | PASS | DOCX/DOTX/ODT/OTT archives passed ZIP integrity checks in regression tests. |
| DOCX/ODT/PDF renderer parity | PASS for inspected specimen | LibreOffice-exported PDF matched the DOCX-rendered 7-page specimen in the inspected layout. Microsoft Word on Windows has not been tested. |

## Local checks not claimed

- `scripts/validate_skill.py` on the extracted local working folder reported the four prompt HTML snapshots missing from that extraction. This is a limitation of this local working copy: the exact prompt snapshots had already been copied into the remote Phase 1 branch and their Git blob SHAs matched the upstream app repository. The full package validator and prompt SHA validator must be run on the complete remote branch after the template build workflow completes.
- No live behavioural testing in Quick/AWS or IDE agents has yet been performed. The user will perform the Quick.AWS upload test after pulling and packaging the branch.
- No claim of NCDC approval, printer prepress approval, commercial image clearance or live authoring-agent performance is made.

## Canonical design/build decisions

- `theme/scripts/house_style_builder.py` is the only rendering engine.
- `theme/scripts/build_docx.py` is a structured JSON adapter over the same `Book` renderer.
- Shipped authoring masters follow Rule 24's 189 × 248 mm trim profile. The A4 proof profile remains available at build time; A4 authoring master files are not shipped.
- Caladea 12 pt is canonical. No font binary is included in the package.
- Tables target 146.8 mm and may not exceed 147 mm. Figure alt text is required. Full panels use 3 pt accent borders.

## Reproduction

```bash
python3 theme/scripts/create_templates.py
python3 theme/scripts/validate_theme.py \
  theme/templates/word/BioPress_Authoring_Master.docx \
  theme/templates/word/BioPress_Teacher_Resource_Master.docx \
  theme/templates/pdf/BioPress_Design_Specimen.docx
python3 theme/tests/test_theme_xml.py
python3 scripts/static_scenario_checks.py
python3 scripts/validate_skill.py
python3 scripts/validate_prompt_library.py
```

Render all final DOCX/PDF outputs and inspect every page before publication or Quick.AWS upload.
