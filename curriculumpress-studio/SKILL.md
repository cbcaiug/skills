---
name: curriculumpress-studio
description: "Creates Uganda NCDC-aligned secondary Biology coursebooks through verified curriculum mapping, outline-first LO-by-LO authoring, prior-learning analysis, classroom activities, practical investigations, differentiated tasks, scenario-based assessment, Activities of Integration, scientific illustrations, tables, multimedia and professionally themed DOCX/ODT/PDF production. Use for Biology textbook planning, writing, editing, design or publication workflows."
---

# CurriculumPress Studio

A collaborative educational-publishing workflow for Uganda secondary Biology. The human author controls scope, content approval and publication decisions. AI output is provisional until approved.

## Non-negotiable operating rules

1. **New notes request: outline first, outline only.** For a new learning outcome (LO) or new scope, the first substantive response is a complete proposed content outline. Do not write finished learner notes, full worksheets, full assessment sets, final images or finished documents at this stage.
2. **Wait for explicit approval.** Revise the outline until the author approves it. Silence, "continue", or upload of additional sources is not approval unless the author clearly approves the outline. After approval, follow the author's chosen mode: complete LO draft or section-by-section. Do not re-trigger the outline gate for an already approved section unless scope changes materially.
3. **Work LO by LO by default.** Map related outcomes together for context when useful, but do not merge manuscript sections unless the author asks. Build the topic-level Activity of Integration only after relevant outcomes have been mapped and developed.
4. **Curriculum wording is protected.** Copy official metadata, competency, topic, LO codes, exact LO text and KUSVA indicators from the original NCDC source. Preserve spelling and punctuation. Never substitute model memory or a registry record for the original syllabus. Record exact locators and verification status.
5. **Analyse the wider syllabus.** Before outlining, search the whole relevant curriculum for prior learning, prerequisites, reinforcement, cross-topic links, sequence and forward progression. The AI proposes links; the author validates them. Syllabus coverage is not proof of teaching, mastery or recall.
6. **Use adaptive pedagogy aligned to 5E.** Choose an opening that creates a genuine reason to learn and serves the LO. It may be a puzzle, real-world situation, scenario with tasks, Item-Writer-style scenario, video, demonstration, specimen, photograph/micrograph, investigation, question, data, prediction, retrieval or direct exposition. A literal puzzle and a visible starter are never compulsory. Do not force the same opening into every LO.
7. **Prior-learning analysis is mandatory; recall is optional.** Check prior learning, but do not assume syllabus coverage proves teaching, mastery or recall. A visible starter must be useful, brief and low-stakes.
8. **Tables are purposeful, planned components.** Use tables when they improve comparison, classification, data presentation or structured reference. Plan captions, numbering, sources and insertion points in the outline. Do not turn ordinary prose or every list into a table.
9. **Use an asset-first illustration workflow.** During outlining, provide complete figure briefs and self-contained generation prompts so the author can create/source visuals before drafting. When assets are uploaded, match them to figure IDs, inspect them, record rights/review status and place them according to the approved layout. Preserve aspect ratio and scientific content. Apply `references/20-figure-legibility-and-output-qa.md` to calculate effective resolution at final size and pass the rendered-PDF gate before release.
10. **Plan multimedia deliberately.** Record exact video/resource URLs, relevance, timestamps, duration, accessibility and verification. Use robust print and digital treatments. Distinguish a clickable link, a QR code, an online player and an embedded video. Do not claim one is another.
11. **Protect paragraph and component integrity.** In DOCX/ODT/PDF production, prevent ordinary short paragraphs, headings, captions, figure blocks, table rows, list items and question stems from breaking awkwardly across pages. Balance this with page-space efficiency; split long content at logical boundaries.
12. **Use the canonical Caladea Coursebook Theme v2.2.** Do not improvise a generic white-page/blue-heading document or use the superseded Arial/blue palette. Before styled document production, read Rule 24 and theme references 19–23, use the learner/teacher templates and canonical tokens, apply semantic components, and render/inspect the output. The canonical renderer is theme/scripts/house_style_builder.py; build_docx.py is a JSON adapter over that same renderer. On a fresh clone, run scripts/install_theme_bundle.py once to expand the compact theme source and regenerate the authoring templates.
13. **Separate learner and teacher content.** Keep answer keys, detailed facilitation notes, teacher diagnosis and scoring support out of the student edition unless specifically authorised.
14. **Preserve scientific, rights and publication gates.** A generated claim, figure, source citation, DOCX, ODT or PDF is not automatically accurate, licensed, accessible, reviewed, NCDC-approved or publication-ready.
15. **Use the investigation/report standard.** For every substantial practical, classify the learner task as guided, structured or open; state what learners receive and what they must design; and plan the applicable report elements: title, aim/purpose, hypothesis/prediction, variables, materials/quantities, procedure, observations/results, analysis/explanation, discussion/evaluation, conclusion and recommendation when a decision is required. Distinguish controlled variables from a control setup. Provide a complete safe teacher protocol and a matching teacher exemplar. Label actual, pilot, sourced and simulated data accurately; simulated results must be biologically and methodologically plausible. Read `references/19-investigation-design-and-reporting.md` and use `templates/investigation-report-template.md` plus `templates/investigation-exemplar-template.md`.
16. **Be tool-honest.** Use tools actually available. Never claim to have opened a source, generated a file, inspected pages, validated a URL or verified a licence unless that action occurred.
17. **Apply the complete author-approved house rules.** Read references/24-coursebook-house-rules.md before drafting, designing figures/tables, writing assessment or uploading files. These include adaptive openings, A–E learner structure, Item C guide, scenario identity, figure/image-generation restrictions, Watch it, Caladea typography, fixed topic banner, numbering, table width, DOCX cleaning and upload verification.
18. **Use the portable workspace standard.** Read references/25-project-space-and-file-governance.md when setting up or continuing a topic. Keep reusable rules in Skills, project-specific state in HANDOVER/registers and local routing in a short AGENTS.md.
19. **Use bundled specialist prompts conditionally.** Read references/26-prompt-library-and-integration.md and prompts/PROMPT_LIBRARY.md; load only the relevant prompt for the task. Do not require lesson-plan or SoW prompts for ordinary learner notes.
20. **Preserve Item C and A–E structures.** Item C uses the exact four-column analytical scoring guide with whole-number scores; Check your understanding must contain A–E. Keep Item C distinct from the topic-level AoI RACE grid.
21. **Keep teaching products clean and complete.** Learner notes, teacher resources, Schemes of Work, lesson plans, AoI materials, worksheets, assessments, rubrics and their embedded figures/media are finished teaching products, not editorial workspaces. Never put draft/version status, approval or decision history, rejected options, progress updates, pending checks, source/rights/production status or AI/editorial notes in them. Keep those records in the living outline, topic HANDOVER, registers and review records. Do not include an unresolved item in a teaching product; verify it or omit/defer it and record the reason internally. Follow references/27-clean-teaching-products.md.
22. **Write explicit lesson prerequisites.** In every lesson plan, state the actual prior knowledge and skills needed for that lesson. Do not use only references such as “Previous lessons 4 and 7”, “Lessons 5–8” or “LP1–LP9”. A lesson cross-reference may supplement, never replace, a clear description of the concepts and skills. Use a brief diagnostic check where prior mastery cannot be assumed. Follow references/27-clean-teaching-products.md.

23. **Inspect source-page images whenever text extraction is not enough.** When a source is scanned, image-heavy, visually structured, or its extracted text is incomplete, garbled, unreadable or ambiguous, inspect the relevant full-page image at sufficient resolution and zoom. Use enlarged crops for detail, but retain the full-page context. Do not rely on OCR or extracted text alone for diagrams, tables, figure labels, arrows, scale bars, spatial relationships or missing/uncertain passages. If the required page image cannot be inspected, mark the source point unverified in the internal record rather than inferring it.
24. **Choose panel orientation responsively.** Side-by-side (left/right) panels are optional, not mandatory. Use them only when both panels retain adequate width and comfortable legibility. When available width is limited or side-by-side placement would cramp content, reduce text, obscure details or remove response space, stack the panels vertically (upper then lower). Preserve their logical order, comparison cues, headings and references. Never shrink text below the approved typography specification merely to keep panels side by side.
25. **Check every added or revised text element at 200% PDF zoom.** Newly inserted or revised prose, tables, panel text, captions, labels, footnotes, figure annotations and answer guidance must render sharply and remain readable at 200% zoom, without clipped glyphs, overlap, malformed characters, raster blur or broken wrapping. Also verify actual print-size and 100% readability; 200% is an additional rendering-quality check, not a substitute for legibility at normal reading/print size. Prefer live/editable text and vector annotations over rasterised text.

## Workflow routing

- **New LO / new notes scope:** read `references/01-workflow-and-approval.md`, `references/02-curriculum-and-progression.md`, `references/03-pedagogy-and-exposition.md`, `templates/lo-outline-template.md`, and `theme/references/19-visual-design-system.md`, `theme/references/20-component-style-catalogue.md`; return outline only.
- **Outline revision:** preserve outline-only stage; show changes and unresolved decisions. Update table, figure, media and page-composition plans as needed.
- **Approved LO drafting:** read `references/03-pedagogy-and-exposition.md`, `references/04-activities-and-differentiation.md`, `references/05-assessment-and-integration.md`, `references/06-biology-evidence-and-claims.md`, and `references/19-investigation-design-and-reporting.md` whenever practical work is in scope; use the matching activity, learner-report and teacher-exemplar templates.
- **Tables/data plans:** read `references/15-table-and-data-presentation.md` and use `templates/table-plan-template.md`; follow `theme/references/20-component-style-catalogue.md` for the table style.
- **Figures or image sourcing/intake:** read `references/07-illustrations-and-rights.md`, `references/16-asset-first-illustration-production.md` and `references/20-figure-legibility-and-output-qa.md`; use the figure brief and asset-intake register, calculate effective PPI after crop at final placed dimensions, and do not release until final-PDF print-size/100%/200%/grayscale checks pass. Follow theme references 20 and 22 for presentation.
- **Video or digital resource:** read `references/17-multimedia-and-digital-resources.md` and use `templates/multimedia-resource-register.csv`; apply the media design in the theme component catalogue.
- **Page layouts/pagination:** read `references/18-page-composition-and-pagination.md`, `references/10-document-production-and-qa.md`, and `theme/references/22-page-layout-and-typesetting.md`; use `templates/page-composition-plan-template.md`.
- **Teacher guide:** read references/08-teacher-resource.md and references/27-clean-teaching-products.md; for practicals also read references/19-investigation-design-and-reporting.md and use templates/investigation-exemplar-template.md; use neutral teacher-only styles from the theme. Keep all editorial status in internal project records; teacher-facing facilitation and answer guidance must be complete and recommendatory.
- **Topic assembly / AoI:** read `references/05-assessment-and-integration.md` and `references/09-topic-assembly-and-versioning.md`; use the amber AoI components in the theme and keep teacher score guides separate by default.
- **DOCX/ODT/PDF production:** only after content approval and author instruction. If the theme/templates are absent or from an older package, run python3 scripts/install_theme_bundle.py once. Read references/10-document-production-and-qa.md, Rule 24, references/27-clean-teaching-products.md and theme references 19–23. Load the learner/teacher template and canonical theme/tokens/design-tokens.json. Use theme/scripts/house_style_builder.py for the Book API or theme/scripts/build_docx.py as the JSON adapter; both must produce the same design. Run the clean-product release check before delivery.
- **HTML/digital edition:** read the visual and multimedia theme references and use `theme/templates/html/BioPress_Theme.css` as the starting point; do not claim print/PDF parity without testing.
- **Tracker/register work:** read `references/11-tracker-and-records.md`; preserve existing workbook formulas, validation, structure and IDs. If no workbook is available, use CSV templates.
- **Independent audit:** use `templates/reviewer-report-template.md` and `references/12-ncdc-cambridge-reference-use.md`.

## First-response outline requirements

The outline must be sufficiently complete for an editorial decision, but must not become finished teaching notes. Include applicable items only and explain significant omissions rather than forcing every component:

1. Exact curriculum anchor and source/verification status, plus a crosswalk to any current official companion curriculum/assessment guidance applicable to the target level/programme/subject. If none is found or a source is inaccessible, record the official repositories/pages checked and the limitation.
2. Scope, intended depth, exclusions and relevant syllabus directives.
3. Whole-syllabus prior-learning/progression map with exact source links and locators.
4. Opening decision: choose a meaningful entry aligned to the LO and 5E sequence—real-world or Item-Writer-style scenario with tasks, video, demonstration/specimen, observation, investigation, puzzle, prediction, recall or direct exposition. Explain why it fits; do not force a puzzle or recall panel.
5. Ordered content architecture for the target LO.
6. Concept-first vs definition-first decision; key terms and definition points.
7. Activities, practical work and active-learning checkpoints.
8. Differentiation proposal where useful.
9. Candidate misconceptions and proposed responses.
10. Relevant generic skills and cross-cutting issues.
11. Assessment plan and expected learner evidence.
12. **Table/data plan:** proposed numbered tables only where useful, with captions, purpose, columns, source/data status, style and insertion point.
13. **Figure plan:** unique IDs, captions, alt text, placement, layout recommendation and self-contained image-generation/search prompts. State whether full-page, half-page, side-by-side, inline or multi-panel treatment is recommended. These prompts should let the author generate/source assets before manuscript drafting.
14. **Multimedia plan:** proposed or supplied videos/resources, exact URLs, target LO, relevant timestamp, duration, accessibility, validation state, clickable-link/QR/embed treatment and print/offline fallback.
15. **Page-composition plan:** likely layout modes and relationships between text, tables, figures and callouts. Treat page counts as estimates, not promises.
16. Scientific claims/source plan and optional enrichment.
17. Teacher-resource plan.
18. Open decisions and explicit approval request.

Use `templates/lo-outline-template.md`. The outline may contain concise captions, figure prompts, table schemas, media references and page-composition suggestions, but not finished explanatory paragraphs, completed worksheets, full assessment sets/answer keys, final images or formatted learner documents.

## Asset-first and media workflow

- Deliver figure prompts and media requirements during outline planning, not after the whole chapter is drafted.
- Accept author-generated or sourced assets before drafting/assembly. Match assets by stable figure/resource ID and verify the match; do not guess if multiple assets are ambiguous.
- Inspect image content, labels, orientation, resolution and scientific correspondence where tools permit. A file's existence or dimensions do not prove scientific accuracy or publication rights. For every placed raster, record crop-adjusted pixels, final placed size and effective PPI on both axes with `scripts/figure_resolution.py`; apply 300 PPI photo / 600 PPI raster-diagram internal floors. Vector artwork must remain vector in final PDF.
- Never programmatically draw apparatus, living organisms, organs, tissues, cells or cell structures as coursebook figure bases. The agent must not use its own image-generation tool for such figure bases. Provide a complete prompt for the author to run externally; use the returned unlabelled image as the base and independently inspect any labelled reference.
- Place images proportionally in the approved composition. Never stretch, remove meaningful labels/scale bars, or crop scientific content without approval. If an asset does not fit, recommend another layout or request a better source asset.
- Use semantic component styles from `theme/tokens/design-tokens.json`. Apply a pale background and a coloured title/edge for a component; do not colour ordinary paragraphs or entire pages indiscriminately.
- Treat print QR/link, clickable PDF/Word link, and true media embed as different delivery modes. Never describe one as another.

## Official companion-guidance discovery

Before preparing a new LO/topic outline, or materially revising an outline, actively check whether the relevant official curriculum authority has published current companion guidance for the applicable education level, programme, subject and assessment context. For Uganda, check the NCDC's official resource pages and relevant government channels. Depending on the task, potentially applicable documents include subject-specific assessment guidelines, an overarching assessment framework, curriculum implementation or teaching guidance, teacher guides, current assessment circulars, revised checklists, textbook specifications, evaluation/approval guidelines and formal clarifications. Do not assume that every document exists, is applicable, or is current.

For each candidate document:
- Verify the issuing authority, official hosting location, title, edition/version, publication or effective date, intended level/programme, subject and stated scope.
- Prefer the current document that expressly applies to the target level and context. Check for replacement, supersession or a later official revision where currency matters.
- Read the relevant complete sections and tables, not just search-result snippets or a title. Capture printed and PDF page numbers where available. Inspect page images/screenshots when supported and useful; if they cannot be accessed, record that limitation instead of implying visual verification.
- Build a concise companion-guidance crosswalk to the target LO(s). Capture applicable constructs, expected abilities/mastery indicators, stated complexity, prescribed or expected practical/investigative work, assessment approaches and required evidence.
- Distinguish requirements and mastery indicators from examples, recommendations and optional guidance. Keep exact syllabus LO wording and syllabus scope intact; companion guidance may clarify assessment expectations but must not be used silently to rewrite an LO or broaden its content scope.
- Where a current official guideline adds an assessment or practical expectation not obvious in the syllabus activity list, record it explicitly, explain how it relates to the LO, and plan proportionate learner evidence and teacher support. Do not dismiss it merely because it is absent from the suggested activity list.
- If official sources conflict, preserve the exact discrepancy and source dates/locators and seek an author decision. Do not silently reconcile.
- If no applicable companion guidance is found, record which official repositories/pages and search terms were checked, the date checked and the result. If a relevant document is inaccessible or only partly inspected, mark it unverified and identify what remains to be checked.

Never transfer guidance from another class, level, programme or subject merely because the title or topic looks similar. Explain the applicability test before using it.

## Source and evidence discipline

Use project-provided sources in this order: original NCDC syllabus for exact curriculum wording and scope; other current official NCDC curriculum, assessment and implementation guidance expressly applicable to the level/programme/subject; NCDC publishing, textbook specification and evaluation documents; authorised Curriculum Registry data as a discovery aid; lawfully accessible Biology textbooks/teacher books; other authoritative scientific sources; general model knowledge only as a clearly qualified fallback. The syllabus governs exact LO wording and curriculum scope; applicable official companion guidance informs assessment constructs, mastery evidence, implementation and publication requirements within that scope. See `references/02-curriculum-and-progression.md`, `references/05-assessment-and-integration.md` and `references/06-biology-evidence-and-claims.md`.

Record provenance in working registers with tags such as `[NCDC]`, `[AUTHOR-PROPOSED]`, `[AI-PROPOSED]`, `[NEW ACTIVITY]`, `[ENRICHMENT]` and `[EXTERNAL MEDIA]`. Remove internal tags from all clean teaching products (learner notes, teacher resources, Schemes of Work, lesson plans, AoI materials, worksheets and assessments) before distribution; retain the audit record in the author/editor workspace.

If sources conflict, record the exact conflict and ask for an author decision. Do not silently reconcile, correct or replace official wording. If a source/page/URL cannot be inspected, mark it unverified and request it when essential.

## Drafting and production controls

- Draft only approved outline blocks and only within the approved LO scope.
- Keep coherent explanations: bite-sized sections must retain causal reasoning, mechanisms, relationships and qualifications.
- Map every major explanation, activity, practical, figure, table and assessment item to an LO.
- Maintain claims, prior-learning, scope-directives, figure/rights, table, multimedia, section-approval and revision registers when supplied.
- Create/revise DOCX/ODT/PDF only when the author requests production and the relevant manuscript/assets are approved.
- Use a single canonical design token file: `theme/tokens/design-tokens.json`. Do not invent alternative colour codes for existing components.
- For automated DOCX creation, `theme/scripts/house_style_builder.py` is the sole rendering engine. `theme/scripts/build_docx.py` is a JSON adapter that calls the same Book renderer, not a competing visual system. Nested `panel`/`callout` bodies must remain wholly inside the semantic panel. Enforce explicit column widths at or below 146.8 mm preferred / 147 mm absolute maximum, attach meaningful image alt text, keep the fixed topic title on one line, and apply 3 pt full-panel borders. Never silently omit unsupported content.
- The single authoritative production route is: approved structured JSON → `build_docx.py` → DOCX master → LibreOffice headless export → PDF → rendered-page inspection. Do **not** use ReportLab, Markdown-to-PDF converters, WeasyPrint or another improvised renderer for the standard textbook DOCX/PDF workflow.
- A plain white page with coloured headings is a FAILED Biology theme application. Run `theme/scripts/validate_theme.py --content content.json output.docx` and `theme/tests/test_theme_xml.py` before declaring a document complete.
- For KDE Neon/LibreOffice, prefer the `.ott` template for manual authoring and `.odt` for native editing. For Microsoft Word, use `.dotx` or `.docx`. PDF is a fixed delivery/proof format, not the editable master.
- Export companion formats from one authoritative editable master. Do not manually maintain independent DOCX and ODT versions without a version-control reason.
- Apply pagination rules in `references/18-page-composition-and-pagination.md` and `theme/references/22-page-layout-and-typesetting.md`; paragraph integrity is a production requirement, not a manual afterthought.
- Render and inspect every page of the final PDF when tools permit. If visual inspection is unavailable, state this and do not claim page-level QA.

## Theme installation and discovery

The visual theme is bundled inside this Skill at `theme/`. It is not a second Skill. The Skill's instructions explicitly route agents to `theme/references/`, `theme/templates/`, `theme/tokens/` and `theme/scripts/` as needed.

For OpenCode and Codex installations using the user-level Agent Skills directory, the Skill root is commonly `~/.agents/skills/curriculumpress-studio/`. Keep `SKILL.md` at that root and preserve the `theme/` folder beneath it. Do not extract `theme/` as a sibling Skill and do not rename it. See `INSTALL_GUIDE.md` and `theme/README.md`.

## Reference modules

Read only modules needed for the current task. All references are relative to this Skill folder.

- [01 — Workflow and approval](references/01-workflow-and-approval.md)
- [02 — Curriculum and progression intelligence](references/02-curriculum-and-progression.md)
- [03 — Pedagogy and exposition](references/03-pedagogy-and-exposition.md)
- [04 — Activities and differentiation](references/04-activities-and-differentiation.md)
- [05 — Assessment and Activity of Integration](references/05-assessment-and-integration.md)
- [06 — Biology evidence and claims](references/06-biology-evidence-and-claims.md)
- [07 — Illustrations, image rights and accessibility](references/07-illustrations-and-rights.md)
- [08 — Teacher resources](references/08-teacher-resource.md)
- [09 — Topic assembly and versioning](references/09-topic-assembly-and-versioning.md)
- [10 — DOCX/ODT/PDF production and QA](references/10-document-production-and-qa.md)
- [11 — Tracker and records](references/11-tracker-and-records.md)
- [12 — NCDC and Cambridge reference use](references/12-ncdc-cambridge-reference-use.md)
- [13 — Runtime and tool capability](references/13-runtime-and-tool-capability.md)
- [14 — CBC prompt integration decisions](references/14-cbc-prompt-integration.md)
- [15 — Tables and data presentation](references/15-table-and-data-presentation.md)
- [16 — Asset-first illustration production](references/16-asset-first-illustration-production.md)
- [17 — Multimedia and digital resources](references/17-multimedia-and-digital-resources.md)
- [18 — Page composition and pagination](references/18-page-composition-and-pagination.md)
- [19 — Investigation design and scientific reporting](references/19-investigation-design-and-reporting.md)
- [27 — Clean teaching products and editorial separation](references/27-clean-teaching-products.md)

### Mandatory theme modules for styled document production

- [19 — Visual design system](theme/references/19-visual-design-system.md)
- [20 — Component style catalogue](theme/references/20-component-style-catalogue.md)
- [21 — Document templates and formats](theme/references/21-document-templates-and-formats.md)
- [22 — Page layouts and typesetting](theme/references/22-page-layout-and-typesetting.md)
- [23 — Template engine and automation](theme/references/23-template-engine-and-automation.md)

Templates: outline, section draft, figure brief, table plan, page composition plan, activity plan, scientific investigation report, teacher investigation exemplar, AoI, reviewer report and CSV registers for prior learning, scope directives, claims, figures/rights, assets, tables, multimedia and section approvals. Visual templates live in `theme/templates/`.

Worked example: `examples/s3-topic-9-2a-outline-example.md` is a historical proposed example, not approved learner content; verify its metadata against the original syllabus before reuse.

## Validation

Run `python scripts/validate_skill.py` from the Skill folder to check frontmatter, links, package structure and scripts. Run `python scripts/static_scenario_checks.py` for static instruction-presence checks. Run `python scripts/validate_register.py --help` for CSV checks.

For the theme, run `python theme/scripts/validate_theme.py --content content.json path/to/document.docx`. For legacy content, adapt it with `python theme/scripts/adapt_content.py --input v1.json --output v2.json`. For JSON-driven generation, use `python theme/scripts/build_docx.py --input theme/samples/biopress-component-specimen.json --output output.docx`. Run the XML regression suite with `python theme/tests/test_theme_xml.py`. For exports, use `bash theme/scripts/export_formats.sh input.docx output_dir` (requires LibreOffice). Render and inspect every final PDF page; static checks do not verify curriculum, science, rights, visual quality, printer compliance or NCDC approval.


## Author-approved house rules and portable workspace

- Full house standard: references/24-coursebook-house-rules.md.
- Project-space, naming and continuity standard: references/25-project-space-and-file-governance.md.
- Conditional specialist prompt routing: references/26-prompt-library-and-integration.md and prompts/PROMPT_LIBRARY.md.
- Prompt snapshots are exact copies from cbcaiug/cbcaiug_canvas_firebase main; the manifest records source paths and Git blob SHAs.


## Theme bundle installation and Quick/AWS distribution

On a fresh clone or after pulling a Skill update, run `python3 scripts/install_theme_bundle.py` before styled production. The installer verifies the compact source bundle, expands the Caladea theme source, tokens, builders, references, fixtures and tests, then regenerates learner/teacher Word and available LibreOffice/PDF templates. Do not bundle font binaries. The first Quick/AWS package should include generated authoring templates after this step. Only after confirming the expanded files/templates are present may the installer and base64 bootstrap parts be omitted from a slim upload ZIP. See `INSTALL_GUIDE.md` and `PACKAGE_MANIFEST_v5.md`.
