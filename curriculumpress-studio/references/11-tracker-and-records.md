# Tracker, registers and project records

## 1. Use the provided workbook as the project record

When the BioPress tracker is attached or available in Project Knowledge, inspect its sheets and use it as the current record. The v0.5 workbook contains these 19 tabs:

1. Dashboard
2. Workflow
3. Curriculum Map
4. Claims
5. Figures & Rights
6. Assessment
7. Issues
8. AI Log
9. Lists
10. Prior Learning
11. Opening Plan
12. Outline Plan
13. Scope Directives
14. Teaching Design
15. Misconceptions
16. Differentiation
17. Teacher Resources
18. Section Assembly
19. Prompt Modules

The workbook may evolve. Do not assume the v0.5 column structure is unchanged; inspect the actual workbook before editing.

## 2. Preserve workbook integrity

Before editing:
- Identify the active workbook version.
- Inspect sheet names, tables, formulas, data validation, named ranges and dashboard logic.
- Preserve formulas, formatting, merged ranges, filters, validations and IDs.
- Append or update existing records rather than duplicating them.
- Do not rewrite the entire workbook when a targeted update is sufficient.
- Never infer an author approval status from an AI-generated draft.
- Record the source/version and reviewer for each change.

If the workbook does not yet contain dedicated tables, asset-intake, multimedia or page-composition sheets, do not silently invent them. Use the CSV templates (`tables-and-data-register.csv`, `asset-intake-register.csv`, `multimedia-resource-register.csv`) as controlled interim registers, or propose a minimal workbook extension for author approval. If the environment lacks reliable spreadsheet editing capability, provide structured rows/CSV and explain how they map to the workbook. Do not pretend to have edited it.

## 3. Register purposes

- **Curriculum Map:** exact outcome text, source locator and human verification.
- **Prior Learning:** candidate links, relationship types, rationale, source and author decision.
- **Scope Directives:** footnotes, notes, exclusions, ICT, suggested activities and assessment guidance.
- **Opening Plan:** optional recall or alternative opening choice and rationale.
- **Outline Plan:** content blocks, figure placements, source needs and approvals.
- **Teaching Design:** exposition sequence, key-term timing, active-learning checkpoints, generic skills/cross-cutting links.
- **Misconceptions:** candidate ideas, diagnostic signs, response and evidence status.
- **Differentiation:** flexible pathways, scaffold, shared resources and expected evidence.
- **Teacher Resources:** facilitation, expected responses, safety and answers.
- **Claims:** scientific statement, exact source locator and subject verification.
- **Figures & Rights / Asset Intake:** figure brief, uploaded filename/version, asset-to-brief match, dimensions/orientation, placement mode, rights, scientific review and render status.
- **Tables & Data:** stable table ID, provisional/visible number, caption, purpose, source/data type, layout and cross-reference status.
- **Multimedia:** stable resource ID, exact URL, creator, duration/timestamp, accessibility, last verification, print QR/link mode and offline fallback.
- **Page Composition:** content anchor, layout mode, approximate page share, related asset/table/media IDs and pagination risks.
- **Assessment:** item/criterion, target LO, purpose, evidence and rubric bands.
- **Section Assembly:** draft/approval status and merge sequence.
- **Issues:** defects, severity, owner, decision and resolution.
- **AI Log:** tool/model, task, prompt/file version, output and human decision.
- **Workflow:** source lock, outline approval, drafting, review, production and publication gates.

## 4. Status discipline

Use controlled values where available. Suggested states include `Not started`, `Proposed`, `In progress`, `Awaiting author`, `Author approved`, `Awaiting subject review`, `Verified`, `Rights pending`, `Cleared`, `Rejected`, `Blocked`, `Complete`.

Do not count a task as complete because an AI produced an artifact. Completion requires the relevant evidence and approval.

## 5. CSV fallback templates

When workbook tools are unavailable, use the CSV templates in `../templates/`. Preserve unique IDs and UTF-8 encoding. Run `python scripts/validate_register.py --help` to check required fields. CSV validation checks structure only, not truth or source accuracy.

## 6. Dashboard caution

A dashboard is a summary, not the evidence itself. Check formula ranges and cached values before reporting counts. Make sure status counts exclude blank rows and stale/legacy records. Distinguish workflow completion from publication readiness.
