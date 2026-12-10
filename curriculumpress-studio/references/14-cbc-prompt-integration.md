# Adaptation of the user's CBC AI prompts

This module documents what was retained from the user's CBC AI Activity Architect v3 and CBC AI Lesson Notes Generator v4. The original prompts are not reproduced here. Their useful pedagogy is adapted to a broader textbook-publishing workflow.

## Activity Architect v3 — adapted capabilities

| Source capability | BioPress adaptation | Control |
|---|---|---|
| Verbatim curriculum metadata and KUSVA preservation | Preserve exact source fields in locked curriculum records | Human comparison with original NCDC PDF required |
| Misconceptions | Candidate misconception, diagnostic indicator and corrective response | Do not claim prevalence without evidence |
| Local materials | Uganda/East Africa examples and feasible local materials | Scientific and safety limits must be stated |
| Support/Core/Extension | Flexible pathways for the same LO | Optional; no permanent learner labels or fixed cognitive ladder |
| Teacher briefing | Teacher-only facilitation, expected responses and adaptations | Keep separate from student edition |
| Answer key/scoring guide | Teacher resource and analytic scoring support | Not automatically printed in learner book |
| Quick formative check | Brief checks at useful lesson points | Use only where they generate actionable evidence |

## Lesson Notes Generator v4 — adapted capabilities

| Source capability | BioPress adaptation | Control |
|---|---|---|
| Prerequisite knowledge | Whole-syllabus prior-learning and progression map | Visible recall is optional; syllabus inclusion is not mastery evidence |
| Sequence note | Explain proposed teaching-sequence changes | Does not alter official LO wording/order silently |
| Overall competency and target LOs | Exact topic competency and active LO anchor | Copy from source; human verification |
| Active learning/ICT | Natural checkpoints and syllabus ICT directives | Avoid forced blocks or activities with no relevance |
| Beyond-syllabus enrichment | Flag, justify, source and seek approval | Respect level and LO boundaries |
| Generic skills/cross-cutting issues | Map where genuinely relevant | No token/forced entries |
| Illustration prompt fields | Structured brief with ID, placement, caption, alt text, labels and constraints | Scientific review and rights clearance separate |
| User-provided assets | Inspect fit and use where suitable | Upload does not prove publication rights |
| Local context | Use Ugandan/East African examples | Verify facts and local claims |
| Footnotes/exclusions/ICT notes | Scope Directives register | Inspect full topic, not just LO column |

## Deliberately excluded rigidities

Do not import:
- Single-function scope locks or rejection/redirect text.
- One-activity-only or fixed number-of-LO caps.
- Forced Support/Core/Extension for every LO.
- Fixed A/B/C cognitive-demand ladders.
- Mandatory prerequisite/recall panels regardless of relevance.
- Rigid semantic blocks repeated in every section.
- Fixed output markers such as `[CBC_END]`.
- Arbitrary prompt-specific vocabulary restrictions that are not part of the approved house style. Rule 24 is authoritative for book wording and expressly requires “scores”, never “marks”, in learner/teacher materials.
- Product-specific CBC AI Tool advertising or mandatory Item Writer intake blocks.
- “Never ask for clarification” rules.
- No-image/no-URL rules that conflict with approved publication production.

## Design principle

Keep useful instructional methods. Remove tool-specific restrictions that would obstruct an author-led publishing workflow. NCDC sources and the author's approved decisions remain controlling.


## 6. Bundled specialist prompt snapshots

Four exact source prompts are bundled in prompts/ and mapped in prompts/PROMPT_LIBRARY.md. The upstream source of truth is cbcaiug/cbcaiug_canvas_firebase/backend/GAS/. They are conditional references: load only the prompt matching the requested work. The correct cross-level Scheme of Work file is uace-sow-no-bv.html; do not use the obsolete sow-no-bv.html alias. UCE and UACE lesson plans use separate files. Do not import standalone scope-lock/refusal/portfolio/UI rules or [CBC_END]/:::WAITING_FOR_APPROVAL::: markers into coursebook documents.
