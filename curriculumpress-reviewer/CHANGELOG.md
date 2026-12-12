# Changelog

## v1.2.0 - 10 December 2026

### Added
- `references/15-figure-legibility-and-output-qa.md`: independent per-figure audit of post-crop pixels, effective PPI, 12 pt labels, vector preservation and final PDF.
- Figure register fields for asset type, pixels, final placement, PPI by axis, resolution gate, labels and rendered checks.
- Behavioural scenarios CR-33 to CR-37 for resolution, blurred labels, rasterised vectors and page legibility.

### Changed
- Skill, references 07/09, checklists and validator require evidence-backed figure-legibility review.
- Reviewer uses Studio reference 20 as normative production standard and verifies it independently.

### Boundaries
- Source DPI metadata is not effective PPI at placed size.
- 300 PPI photographs and 600 PPI raster diagrams are internal CurriculumPress floors, not universal printer or NCDC rules.
- Missing dimensions/final PDF are not verified, never pass.


## v1.1.1 - 26 November 2026

### Added
- `references/13-url-and-online-resource-verification.md`: a complete URL discovery and verification procedure covering visible URLs, embedded hyperlinks, media embeds, citations and QR-code destinations where decoding is possible.
- `templates/url-resource-audit-register.csv`: one row per URL occurrence, with separate fields for original/final URL, redirects, reachability, content match, inspection method, access restrictions, accessibility, check date and evidence.
- `scripts/extract_url_inventory.py`: best-effort offline extraction of URL occurrences from folders and ZIP packages containing common Word, Excel, PowerPoint, OpenDocument, PDF, HTML, Markdown and text/structured formats.
- New intake and report fields for URL discovery totals, unique destinations, actually inspected content, citation-support checks, redirects, restrictions and untested URLs.
- Eight new behavioural scenarios (CR-25 to CR-32) covering embedded hyperlinks, mixed online resource types, redirects, citation support, gated quizzes, anti-bot/network failures, QR codes and lack of web access.

### Changed
- `SKILL.md`: URL discovery is now an explicit part of initial package inspection. All in-scope web resources and source URLs route to the dedicated verification procedure and register. The report must distinguish URLs discovered, destinations opened and actual content inspected.
- `references/07-figures-tables-media-and-rights-review.md`: multimedia/URL review now covers all common online learning-resource types and delegates to the dedicated URL procedure.
- `templates/master-review-checklist.md`: requires discovery of visible and embedded URLs and separate checks for reachability, resource identity, content, access and accessibility.
- `templates/review-intake-template.md` and `templates/review-report-template.md`: capture URL inventory and verification coverage.
- `templates/quick-review-prompt.md`: includes URL discovery and resource verification instructions.
- `scripts/validate_skill_package.py`: validates the URL procedure, extractor and register schema.
- `README.md` and `INSTALL.md`: document URL workflow, tool boundaries and extractor usage.
- `tests/STATIC_CHECKS.md`: adds URL resource/package checks.

### Clarified boundaries
- URL extraction is an offline discovery step and does not contact the internet.
- A reachable URL is not proof that the intended resource is present, suitable, accurate, accessible, current or licensed.
- Web/browser checks are performed only when tools are available. If they are unavailable, the reviewer must mark verification as not testable rather than infer that a URL works.
- The URL extractor is best-effort. Scanned pages, QR codes, image-only links, legacy binary formats and unsupported containers may require visual/manual inspection or conversion. Extraction warnings must be disclosed.
- No phased-review lifecycle, phase selection, checkpointing or final phase ZIP orchestration is introduced in this version. Those remain design-discussion items.

## v1.1.0 - 26 November 2026

### Added
- `references/12-numbering-and-illustration-to-text-consistency.md`: a dedicated, repeatable procedure for auditing numbering and cross-references, plus figure-by-figure comparison of approved briefs, actual images, captions, surrounding explanations, labels, arrows, legends, alt text, assessment variants and rendered placement.
- `templates/object-numbering-register.csv`: long-form, document-neutral register for activity, practical, figure, table, question, sub-question, AoI and other numbered-object occurrences.
- `templates/figure-to-text-audit-register.csv`: per-figure/per-variant record for every relevant matching and visual-inspection dimension.
- New report coverage table to disclose in-scope totals, individual checks, issues and unverified items for numbering and illustration matching.
- Nine new behavioural acceptance scenarios (CR-16 to CR-24) for numbering, caption/image mismatch, brief compliance, prose/image contradiction, alt text, cross-edition variants, inspection limits and subfigure references.

### Changed
- `SKILL.md`: updated the Skill description, review sequence, file/register guidance and mandatory behaviour. It now explicitly requires numbering checks and figure-by-figure illustration-to-text checks for the relevant scope. Publication-gate reviews must account for every in-scope figure individually.
- `references/07-figures-tables-media-and-rights-review.md`: clarified that scientific figure correctness and illustration-to-text consistency are separate checks; added direct checks for approved brief, caption, surrounding prose, alt text, edition variants and figure-use records.
- `references/08-cross-document-language-and-editorial-review.md`: expanded numbering and reference reconciliation across learner/teacher documents and added safeguards against false positives from legitimate sequence restarts or shared figure IDs.
- `templates/master-review-checklist.md`: added explicit checks for brief/image, caption/image, prose/image, labels/arrows/legend, alt text and learner/teacher variants; strengthened numbering/cross-reference coverage.
- `templates/visual-review-checklist.md`: requires individual figure inspection and explicit caption/prose/brief/alt-text matching, plus numbering checks.
- `templates/quick-review-prompt.md`: directs reviewers to perform the new checks rather than simply saying to review illustrations.
- `templates/review-report-template.md`: adds a coverage table to distinguish inspected items from unverified items.
- `templates/review-intake-template.md`: captures the number of in-scope numbered objects and figures, whether approved figure briefs are available, and whether the visual audit register is complete.
- `scripts/validate_skill_package.py`: validates the new reference/register files and checks the minimum required audit-register columns and main Skill routing/output requirements.
- `scripts/inventory_review_package.py`: excludes its own inventory report files from manifests to avoid stale self-referential size entries when the package is rebuilt.
- `README.md`: documents the v1.1.0 numbering and illustration-audit features.
- `tests/TEST_PLAN.md` and `tests/STATIC_CHECKS.md`: add acceptance and package-integrity expectations for the new audit workflow.

### Preserved
- All original v1.0.0 review areas, severity definitions, verdicts, non-destructive review rules, project-theme discovery behaviour, existing templates and helper scripts remain in the package.
- No authoring-theme files or production templates are changed. The reviewer continues to follow the current approved BioPress theme rather than hard-coding an older font or palette.

### Review and inspection boundaries
- The new CSV registers support systematic recording; they do not automatically prove that an image is scientifically correct or that its caption is accurate. The reviewer must inspect the evidence and record the actual method.
- A contact sheet, OCR, extracted text or DOCX XML alone is not sufficient for claiming an illustration-to-text visual audit.
- Static package validation does not constitute live behavioural testing in Claude, Codex or OpenCode, scientific review of a textbook, rights clearance or publication approval.

## v1.0.0

- Initial independent review Skill for CurriculumPress/BioPress work.
- Added curriculum fidelity and whole-syllabus progression review.
- Added Biology scientific-claim, calculation and figure-content checks.
- Added pedagogy, prior-learning, activity, practical, assessment and answer-key review.
- Added figure/table/multimedia provenance and rights checks.
- Added cross-document consistency, language, design, pagination and DOCX/PDF export review.
- Added human handoff, multi-AI reconciliation and non-destructive correction protocol.
- Added resource-aware review cadence to limit repeated source ingestion and over-engineering.
- Added review templates, registers and a standard-library package inventory helper.
