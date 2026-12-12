# Specialist prompt library and coursebook integration

The exact CBC AI Tool prompts are bundled under prompts/ for offline Quick/AWS and local IDE use. The upstream source of truth remains cbcaiug/cbcaiug_canvas_firebase/backend/GAS/. The manifest prompts/PROMPT_LIBRARY.md records source paths and Git blob SHAs.

## Exact prompt mapping
| Bundled file | Upstream path | Scope |
|---|---|---|
| item-writer.html | backend/GAS/item-writer.html | UCE/UACE scenario items and scoring guides; practical items require the source prompt’s Blueprint/materials basis |
| lesson-plans-no-bv.html | backend/GAS/lesson-plans-no-bv.html | UCE S1–S4 lesson plans only |
| uace_lessonplans_ncdc.html | backend/GAS/uace_lessonplans_ncdc.html | UACE S5–S6 lesson plans only |
| uace-sow-no-bv.html | backend/GAS/uace-sow-no-bv.html | UCE and UACE Schemes of Work |

The exact SoW filename is uace-sow-no-bv.html. Do not use the obsolete sow-no-bv.html alias.

## Conditional use
These are references, not mandatory prerequisites. Load only the prompt appropriate to the requested work. Routine learner notes do not require the lesson-plan or SoW prompts. A SoW is term-level, not per-LO. Sample lesson plans are optional and are produced only when requested or educationally useful.

For coursebook Item C, use the Item Writer’s scenario construction, metadata/response-time discipline, alignment and analytical scoring principles. When its scenario has been approved in the LO outline, draft the scoring guide in the same notes pass; do not copy the tool’s standalone approval marker. For a formal standalone assessment item, follow the original prompt’s own input, Blueprint, material, approval and output requirements.

Adapt the source prompts to book use. Do not import tool-specific scope locks, refusal/redirect text, product/UI rules, per-response limits or [CBC_END]/:::WAITING_FOR_APPROVAL::: markers. Keep Item C’s analytical guide distinct from the topic-level AoI holistic RACE grid. Rule 24 controls the exact book scoring format.
