# Package manifest — CurriculumPress Studio Skill v2

## Entry point
- `SKILL.md` — canonical custom Skill entry point, YAML metadata, workflow router and non-negotiable operating rules.

## References
- `references/01-workflow-and-approval.md` — outline-first gate, drafting modes, explicit approvals and state continuity.
- `references/02-curriculum-and-progression.md` — source hierarchy, exact extraction, scope directives and curriculum relationship taxonomy.
- `references/03-pedagogy-and-exposition.md` — concept-first/definition-first decisions, optional recall, checkpoints and contextualisation.
- `references/04-activities-and-differentiation.md` — activities, practical safety, local resources, flexible pathways and misconceptions.
- `references/05-assessment-and-integration.md` — assessment mix, item design, rubrics and topic-level Activity of Integration.
- `references/06-biology-evidence-and-claims.md` — scientific source verification and claim controls.
- `references/07-illustrations-and-rights.md` — scientific figure types, sourcing, rights and accessibility.
- `references/08-teacher-resource.md` — learner/teacher edition separation.
- `references/09-topic-assembly-and-versioning.md` — topic assembly, revision and release gates.
- `references/10-document-production-and-qa.md` — editable DOCX/PDF production and render QA.
- `references/11-tracker-and-records.md` — workbook integrity and evidence registers.
- `references/12-ncdc-cambridge-reference-use.md` — use of NCDC and Cambridge references.
- `references/13-runtime-and-tool-capability.md` — tool limitations and safe execution.
- `references/14-cbc-prompt-integration.md` — adopted, adapted and excluded principles from the two CBC AI prompts.
- `references/15-table-and-data-presentation.md` — purposeful table selection, data integrity, numbering, cross-references and accessibility.
- `references/16-asset-first-illustration-production.md` — advance figure prompts, uploaded asset matching, resolution/orientation, proportional resizing and placement.
- `references/17-multimedia-and-digital-resources.md` — video URL checking, timestamps, captions, hyperlinks, QR codes, embedding distinctions and offline fallbacks.
- `references/18-page-composition-and-pagination.md` — page layout, paragraph integrity, headings, captions, table/list/question integrity and rendered-page QA.

## Templates and registers
- `templates/lo-outline-template.md` — expanded LO outline, including table, figure, media and page-composition plans.
- `templates/section-draft-template.md` — approved LO draft with stable figure/table/media anchors.
- `templates/figure-brief-template.md` — standalone figure prompt and asset-intake/placement fields.
- `templates/table-plan-template.md` — table purpose, content, data source and layout plan.
- `templates/page-composition-plan-template.md` — page-level composition estimates and pagination risks.
- `templates/activity-plan-template.md`, `templates/aoi-template.md`, `templates/reviewer-report-template.md`.
- CSV registers for prior learning, scope directives, scientific claims, figures/rights, assets, tables, multimedia and section approvals.

## Example
- `examples/s3-topic-9-2a-outline-example.md` — historical proposed outline from BioPress v0.5. It is not approved learner content; verify all metadata and locators against the source PDF before reuse.

## Scripts and tests
- `scripts/validate_skill.py` — validates current Anthropic metadata rules, links, files and Python syntax/security patterns.
- `scripts/validate_register.py` — checks required columns and identifiers for supported CSV register types.
- `scripts/static_scenario_checks.py` — checks presence of core operating instructions; not an LLM behaviour test.
- `tests/TEST_PLAN.md` — 17 live acceptance scenarios.
- `tests/TEST_RESULTS.md` — actual static/package checks and untested runtime limitations.

## Intentionally excluded
- NCDC PDFs and copyrighted textbooks/teacher books remain separately supplied project sources; they are not copied wholesale into the Skill.
- No proprietary or third-party figures, media or fonts are bundled.
- The BioPress workbook remains a separate project file. New CSV templates are interim register options; do not assume the current workbook already has corresponding sheets.
- The legacy sample manuscript is not included as approved learner content.

## Packaging
The ZIP contains exactly one top-level `curriculumpress-studio/` directory with canonical `SKILL.md`. The redundant lowercase `skill.md` copy has been removed.
