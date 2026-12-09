# CurriculumPress Studio — package manifest v4

## Essential content
- SKILL.md: authoring workflow, approval gates and task routing.
- references/01–19: curriculum, pedagogy, activities, assessment, Biology evidence, figures, teacher resources, topic assembly, production, records, source use, runtime and investigation standards.
- references/24-coursebook-house-rules.md: complete author-approved coursebook rules.
- references/25-project-space-and-file-governance.md: project workspace, naming, continuity and upload procedure.
- references/26-prompt-library-and-integration.md: conditional prompt mapping/adaptation.
- prompts/: four exact CBC AI Tool snapshots and source manifest.
- theme/: Caladea tokens, semantic components, Word/LibreOffice templates, HTML theme, shared renderer, JSON adapter, exporters and validators.
- templates/, scripts/ and tests/: planning, figures, tables, practicals, assessment, publication and package validation assets.

## Quick/AWS slim ZIP — safe exclusions
- theme/samples/output/ (generated DOCX/PDF/page renders/contact sheets).
- __pycache__/ folders, *.pyc, *.pyo, temporary files and local render caches.
- Local logs and generated test outputs if equivalent test definitions/scripts remain.

Never exclude SKILL.md, references/24–26, prompts/, theme tokens, Word/LibreOffice authoring templates, HTML theme, builder, validator, regression tests or practical/report templates.

Large NCDC PDFs, topic-specific figures, learner/teacher manuscripts, figure banks, build scripts and HANDOVER belong in the project workspace, not the reusable Skill ZIP.

## Integrity gate
Run Studio and Reviewer package validators, prompt Git blob SHA validation, theme XML regression tests and rendered-page inspections. Record exact package inventory and ZIP size for every Quick/AWS attempt.
