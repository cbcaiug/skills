# CurriculumPress Studio Skill v3 — local validation record

**Date:** 24 November 2026  
**Scope:** Local package, template, generator, export, rendering and static instruction checks in the build environment.

## Completed locally

| Check | Result | Evidence / limitation |
|---|---|---|
| Canonical Skill folder and YAML frontmatter | PASS | `curriculumpress-studio/SKILL.md`; `name` matches folder name and required description is present. |
| Local Markdown links | PASS | `python scripts/validate_skill.py`; 42 Markdown files inspected and 23 local links checked. |
| Python syntax | PASS | Six Python scripts syntax-checked by the validator. |
| Static authoring/workflow checks | PASS | `python scripts/static_scenario_checks.py`; 17/17 checks passed. |
| Register schema checks | PASS | All eight CSV registers passed structural validation; empty starter registers are expected. |
| Theme design-token JSON | PASS | Parsed and checked for required palette/component keys. |
| JSON-to-DOCX generator | PASS | Built `final_smoke_v3.docx` from the supplied example JSON. |
| DOCX style validator | PASS | Sample output contains expected semantic styles; 10 paragraphs and 3 tables inspected. |
| Format export | PASS | LibreOffice exported sample DOCX to PDF, DOTX, ODT and OTT. |
| Render helper | PASS | `render_and_inspect.sh` exported PDF and rendered page PNGs. |
| Word authoring templates | PASS in LibreOffice compatibility test | Provisional and A4 DOCX/DOTX templates opened/exported through LibreOffice. Windows Microsoft Word parity has not been tested. |
| LibreOffice authoring templates | PASS in LibreOffice compatibility test | Provisional and A4 ODT/OTT templates opened/exported through LibreOffice. |
| Semantic template styles | PASS | Named paragraph styles and title accent border checked in rendered template proof. |
| Design specimen | PASS | Eight-page DOCX re-rendered; all eight page images visually inspected. Final PDF is eight pages at the provisional trim profile. |
| Theme layout coverage | PASS as specimen | Specimen demonstrates chapter opener, competency/LO panels, concept-first exposition, definitions, optional recall, Explore, Think and Predict, pair/group/individual work, practical, safety, low-cost alternative, tables, figures, differentiated pathways, checks, scenarios, self-assessment, multimedia resource, Biology in Context, AoI, teacher-only score guide, summary, review, glossary and references. |
| QR generator | Not fully verified against external resources | Script is present; only generate QR codes for verified HTTPS URLs. Optional dependency is documented. |

## Not claimed as completed

- Live behavioural testing inside Claude, Codex or OpenCode.
- Cross-renderer parity with Microsoft Word on Windows.
- Full automated figure/table SEQ/REF field generation for every complex layout. The Skill specifies numbering registers and QA; advanced automatic cross-reference fields may require extension or desktop-editor field updates.
- Actual book content or scientific accuracy.
- Current NCDC trim-size approval or printer prepress certification.
- Verification of any user-supplied video's ongoing availability, content or rights.
- Copyright clearance, NCDC evaluation, certification or publication approval.

## Reproduce the local checks

From the Skill folder:

```bash
python3 scripts/validate_skill.py
python3 scripts/static_scenario_checks.py
python3 scripts/validate_register.py assets templates/asset-intake-register.csv
python3 theme/scripts/build_docx.py --input theme/samples/example-content.json --output /tmp/biopress-theme-test.docx
python3 theme/scripts/validate_theme.py /tmp/biopress-theme-test.docx
bash theme/scripts/export_formats.sh /tmp/biopress-theme-test.docx /tmp/biopress-exports
bash theme/scripts/render_and_inspect.sh /tmp/biopress-theme-test.docx /tmp/biopress-rendered
```

The acceptance test plan (`TEST_PLAN.md`) defines 24 live workflow and visual-behaviour scenarios for the target agents. Static package checks do not constitute live model testing or publication sign-off.
