# CurriculumPress Studio — bundled specialist prompt library

Upstream repository: cbcaiug/cbcaiug_canvas_firebase
Upstream branch: main
Synchronization date: 2026-12-09
Policy: exact source snapshots for offline/Quick.AWS and local-IDE use. The app repository remains the upstream source of truth; changes are synchronized deliberately, never silently.

| Local file | Upstream path | Git blob SHA | Scope |
|---|---|---|---|
| item-writer.html | backend/GAS/item-writer.html | 9a42bfe334844aacd1203b0a7c7f43bd56eb5f27 | UCE/UACE scenario items and scoring guides |
| uace_lessonplans_ncdc.html | backend/GAS/uace_lessonplans_ncdc.html | 57ef75e90a4f99c142fed0a52a45345e5b718eee | UACE S5–S6 lesson plans only |
| uace-sow-no-bv.html | backend/GAS/uace-sow-no-bv.html | 08ef6241cab87f7c248581c01af06ca4be142360 | UCE and UACE Schemes of Work |
| lesson-plans-no-bv.html | backend/GAS/lesson-plans-no-bv.html | 45f4589a227eb501fc3e43d63a9ab3b041e9d231 | UCE S1–S4 lesson plans only |

Read references/26-prompt-library-and-integration.md before applying a prompt. The prompts are conditional references, not compulsory for every task.

## Integrity and synchronization
Run scripts/validate_prompt_library.py. It recomputes each local file’s Git blob SHA and checks it against this manifest. If a SHA differs, compare the whole source with the upstream file before replacing it. Update the source SHA and sync date deliberately, then rerun package validation.
