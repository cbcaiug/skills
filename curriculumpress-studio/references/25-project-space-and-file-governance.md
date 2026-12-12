# Project workspace, file placement and continuity

This standard is portable across Quick/AWS workspaces, local IDE agents and ordinary filesystems. Preserve an established project layout if it already fulfils these functions.

## Responsibility boundaries
- Skills contain reusable authoring, review, design and publishing rules.
- Project AGENTS.md is a short local adapter: Skills to use, project-specific sources, local exceptions and links to the current space map. Do not duplicate reusable Skill rules there.
- README_Space_map.md explains where sources, prompts, production tools and topic outputs live.
- HANDOVER.md records current state, approvals, numbering, used scenario names/districts, decisions, source gaps, open items and next actions—not a second house-rules file.
- Topic/LO outlines are living editorial records.
- Reviewer reports/registers are separate and non-destructive.

## Recommended structure
Biology Coursebook Project/
- 00 Project rules (start here): AGENTS.md; README_Space_map.md
- 01 NCDC curriculum documents: official syllabi/publishing references; Syllabus data (JSON)/UCE S1-S4 and UACE S5-S6
- 02 Prompts
- 03 Production tools: HANDOVER.md; shared tools/standards; Topic N.N build scripts and figures
- S[class] T[term] Topic N.N Title/: LO N.N(a), LO N.N(b) ...; Reviews; Sources and excerpts

Use one LO folder per outcome. Keep topic build scripts, source assets and the full-size labelled figure-bank DOCX under 03 Production tools/Topic N.N build scripts and figures. Keep large project assets/manuscripts out of the reusable Skill ZIP.

## Standard LO file names
- S[class]_T[term]_[topic][lo]_Outline.md
- S[class]_T[term]_[topic][lo]_Learner_Notes.docx
- S[class]_T[term]_[topic][lo]_Teacher_Resource.docx
- S[class]_T[term]_[topic][lo]_Asset_Register.csv
Add multimedia/practical registers when applicable. Use version suffixes when parallel approved versions need to coexist; never silently overwrite an approved file. Report every created/changed path.

## Continuity and production order
Before the first LO, record the fixed topic banner title, numbering baselines for activities/figures/learner tables/teacher tables, figure/resource IDs, scenario names/districts, and build-script/figure-bank paths. Number continuously across LOs. Check exact and near-repeated scenario names/districts against the full HANDOVER/register before each new scenario.

For each LO: inspect official syllabus and applicable companion guidance; read HANDOVER/space map/current outline; prepare and approve outline; prepare/source and check figures; draft learner notes; complete matching teacher resource before next LO; update outline/registers; run relevant numbering/source/science/layout/CSV/upload checks; run Reviewer only when requested.

Keep NCDC originals separate from extracted data. Store source excerpts with exact page/section locators and dates. Screen external AI outline claims one by one against the actual syllabus/current draft and scientific sources; accept/reject/modify with reasons. Check media content, level, rights/licence and accessibility—not just URL reachability.

For DOCX upload, clean hidden web-extension/add-in parts, upload, download, verify it opens and compare hashes. A successful upload is not verified until the round trip passes.
