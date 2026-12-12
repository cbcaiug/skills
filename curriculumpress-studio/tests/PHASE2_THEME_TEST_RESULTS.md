# Phase 2 — CurriculumPress theme and template validation results

**Run date:** 9 December 2026  
**Branch:** feat/curriculumpress-skill-consolidation  
**Scope:** Caladea/Rule 24 theme, shared Book renderer, JSON adapter, learner/teacher masters, HTML/CSS sample, theme regression and package-level checks.

## Results completed in the local build environment

| Check | Result | Evidence / limitation |
|---|---|---|
| Canonical font availability | PASS | fc-match Caladea resolved to Caladea-Regular.ttf; font files are not bundled. |
| Token JSON | PASS | Parsed; includes book_189x248 and optional a4_working_proof, Caladea, semantic component mappings and 146.8 mm text width. |
| Static authoring rules | PASS | scripts/static_scenario_checks.py; 17/17 checks passed, including adaptive 5E entry and restrictions on code-drawn organisms/apparatus. |
| Python syntax | PASS | Studio scripts and theme scripts compiled with py_compile. |
| Theme XML regression | PASS | theme/tests/test_theme_xml.py; panels/borders, body attachment, alt text, fixed widths, title/page-profile guards and intentional rejection cases passed. |
| Learner master DOCX | PASS | Theme validator; Caladea, Rule 24 book profile, semantic panels, fixed table widths and pagination passed. |
| Teacher-resource master DOCX | PASS | Theme validator; Caladea, Rule 24 book profile, teacher-only panels, scoring-guide scaffold and table widths passed. |
| Component specimen DOCX | PASS | Theme validator; 30 semantic panels, figure caption, 2 images, table grid and width limit passed. |
| Learner master rendered pages | PASS | Two pages rendered and visually inspected. |
| Teacher-resource master rendered pages | PASS | Three pages rendered and visually inspected. |
| Component specimen rendered pages | PASS | All seven pages rendered and visually inspected, including Watch it two-column layout, QR/link, panels, tables, captions and abstract figure test fixture. |
| PDF specimen | PASS | Exported from DOCX, independently rendered to seven page images, and visually inspected. |
| Word/ODF package integrity | PASS | DOCX/DOTX/ODT/OTT archives passed ZIP integrity checks in regression tests. |
| DOCX/ODT/PDF renderer parity | PASS for inspected specimen | LibreOffice-exported PDF matched the inspected DOCX specimen layout. Microsoft Word on Windows has not been tested. |

## Local checks not claimed

- The extracted local working folder did not contain the four prompt HTML snapshots, so a complete local prompt-manifest check was not claimed. The exact four snapshots are present in the remote Phase 1 branch and their Git blob SHAs match the upstream CBC AI Tool files.
- Live behavioural testing in Quick/AWS or IDE agents has not yet been performed. The project owner will run the Quick.AWS upload test after pulling and packaging the branch.
- No claim of NCDC approval, printer prepress approval, commercial image clearance or live authoring-agent performance is made.

## Canonical design/build decisions

- theme/scripts/house_style_builder.py is the only rendering engine.
- theme/scripts/build_docx.py is a structured JSON adapter over the same Book renderer.
- Authoring masters use Rule 24's 189 × 248 mm book trim profile. The A4 proof profile remains available at build time; separate A4 authoring masters are not shipped.
- Caladea 12 pt is canonical. No font binary is included in the package.
- Tables target 146.8 mm and may not exceed 147 mm. Figure alt text is required. Full panels use 3 pt accent borders.

## Reproduction

Run the following from the Studio folder:
    python3 theme/scripts/create_templates.py
    python3 theme/scripts/validate_theme.py theme/templates/word/BioPress_Authoring_Master.docx theme/templates/word/BioPress_Teacher_Resource_Master.docx theme/templates/pdf/BioPress_Design_Specimen.docx
    python3 theme/tests/test_theme_xml.py
    python3 scripts/static_scenario_checks.py
    python3 scripts/validate_skill.py
    python3 scripts/validate_prompt_library.py

Render all final DOCX/PDF outputs and inspect every page before publication or Quick.AWS upload.
