# Numbering, Cross-Reference and Illustration-to-Text Consistency Audit

## Purpose

This procedure makes two checks explicit and recordable: (1) numbering and references for activities, figures, tables, questions and related learning objects; and (2) whether every in-scope illustration actually matches its approved description, caption, surrounding text and accessibility description. It applies within one document, across related LOs, between learner and teacher editions, and across a complete book.

Do not treat an illustration as correct merely because it looks professional or because its caption and generation prompt appear plausible. Inspect the displayed asset. Do not treat numbering as correct merely because the first few items are sequential. Inspect the full in-scope sequence and its references.

## 1. Establish the governing conventions before checking

Read the current project instructions, approved outline, active authoring standard and current manuscript. Determine and record:
- which objects receive numbers or stable IDs (for example, Activities, Practicals, Figures, Tables, Questions, AoI tasks, case studies, equations or boxes);
- the exact numbering format and hierarchy (prefix, separator, leading zeros, chapter/topic/LO reference, sub-item style);
- where each sequence begins, restarts or continues;
- whether learner and teacher editions share IDs;
- how multi-panel figures, supplementary assets and unnumbered decorative images are identified;
- how in-text references are worded and formatted.

Do not invent a new numbering convention during a review. If no rule is documented, infer the apparent current convention only for the purpose of identifying inconsistencies, label that inference, and ask the author to approve a standard if the ambiguity materially affects publication.

## 2. Build a complete numbered-object inventory

For the requested scope, collect every numbered or explicitly referenced object from all relevant formats. Include at least:
- learner activities, class/group tasks, investigations and practicals;
- figures, diagrams, photographs, maps, charts and multi-panel illustrations;
- tables and data displays;
- questions, sub-questions, tasks, review items and self-assessment items;
- topic-level AoI tasks and teacher score guides;
- any other numbered object used in contents lists, cross-references or teacher instructions.

Record its displayed ID, title/caption, document, LO/section, page or locator, version/variant and any cross-references. Use `templates/object-numbering-register.csv` as a long-form register: one row per object occurrence in a particular document. This structure allows any number of LOs or editions without fixed LO_a/LO_b columns.

## 3. Check sequence, uniqueness and hierarchy

Within each sequence group, check:
- missing, duplicated or repeated IDs;
- unexpected gaps or jumps;
- sequence restarts at the wrong point or fails to restart where required;
- inconsistent prefixes, separators, punctuation, spacing, case or zero-padding;
- parent/child hierarchy (for example, question 3, parts (a)-(c), or figure 5.2 with panels (a) and (b));
- numbers used for two different objects;
- different numbers accidentally assigned to the same object in parallel editions;
- inconsistencies between displayed numbering and the navigation structures (contents, lists of figures/tables, question indexes and teacher-resource references).

Check the entire relevant sequence, not only a sample. Avoid false positives: the same approved object may legitimately keep one ID across the learner and teacher editions; a sequence may restart by topic or LO; gaps may be legitimate where content was removed or deliberately reserved. Verify the expected scope and convention before reporting a defect.

## 4. Resolve every cross-reference

Search the in-scope learner and teacher documents for references to each numbered object. Confirm that:
- the referenced ID exists in the correct edition and version;
- the reference points to the intended object, not merely an object with the same number;
- references in prose, activity instructions, assessment questions, captions, answer keys, score guides, contents pages and lists resolve correctly;
- no stale reference remains after an activity, question or figure was renumbered, split, merged, replaced or removed;
- no important object is orphaned from the text where it should be introduced or cited;
- panel references (a)/(b), table columns/rows, question subparts and teacher-only annotations point to the correct component.

A working hyperlink is not proof that its visible label or destination is conceptually correct. Check both.

## 5. Perform an illustration-to-text audit for every in-scope figure

Treat each figure as an individual review item. For a figure used in more than one place, check each material use and each materially different variant. For a publication-gate review, account for every figure in the release candidate.

For each figure, locate the latest approved figure brief/specification or illustration description, the actual source asset, its caption, nearby explanatory text, alt text and the rendered page. Compare the following dimensions independently:

### A. Approved brief versus actual illustration

Check whether the image contains the required subject, structures, stages, orientation, view, number/layout of panels, level of detail, proportions, labels or deliberately unlabelled regions. Check whether it respects stated exclusions and avoids extra details that alter the science or give away an assessment answer. If the image was manually revised after generation, compare it to the latest approved brief and documented author decisions, not an obsolete prompt.

### B. Caption versus actual illustration

Confirm that the caption identifies the actual subject and depicts the correct organism/species where specified, structure, process, stage, view, panel(s) and context. It must not claim that the figure shows a feature, direction, comparison, label or scale that is absent or incorrectly represented. Check singular/plural, left/right orientation and panel lettering. Ensure the caption belongs to that exact image and version.

### C. Surrounding explanation versus actual illustration

Read the paragraph(s) that introduce, explain and interpret the figure. Confirm that the image supports the described concept and that the prose does not state something contradicted by the image. Check that arrows, flow direction, spatial relationships, relative sizes, stages, colour conventions and visible structures are consistent with the written explanation. Flag images that could cause a learner to infer a false mechanism even when no explicit label is wrong.

### D. Labels, arrows, legends and callouts

Inspect every label and its leader line, arrowhead and target. Confirm that labels point to the correct structures, arrows show the intended direction, panel labels are in the right order, legend symbols are used correctly, colour meanings remain consistent and no invented or malformed words appear. Verify scale bars, units and magnification only when supported by source data. An AI-generated image is not evidence for a real scale or measurement.

### E. Alt text and accessibility description

Confirm that alt text describes the actual educationally relevant content without naming absent structures, reversing relationships or omitting information essential to understanding the image. Avoid redundant alt text that merely repeats a caption when the visual conveys important relationships not captured there. If the image is intentionally decorative, check the project's accessibility convention for marking it appropriately.

### F. Learner/teacher and assessment variants

Compare the precise figure variant used in each edition. Confirm that an unlabelled assessment version is not replaced by a labelled teaching version, that teacher annotations remain teacher-only, and that questions/answers refer to the same panel or version learners see. Identify if one edition contains an outdated or materially different image.

### G. Rendered use and production integrity

Inspect the image as placed on the page, not only as a standalone file. Check that cropping, scaling, compression, text wrapping, overlap, clipping, low resolution or a page break has not hidden or altered a relevant feature. Confirm caption adjacency and readable labels at the intended print size.

## 6. Record every figure check

Use `templates/figure-to-text-audit-register.csv`. Create a row for every figure occurrence or materially different variant in scope. Record the file/page, figure ID, source asset, approved brief, and a separate status for brief-to-image, caption-to-image, prose-to-image, labels/arrows/legend, scientific accuracy, alt text, assessment leakage and rendered quality. Use only `Pass`, `Issue`, `Not checked` or `Not applicable`; explain all `Issue` and `Not checked` results.

A figure receives an overall pass only when every applicable dimension has been inspected and supported. If the original image, approved brief, caption, surrounding text or rendered page is unavailable, do not infer a pass. Name the missing evidence and mark the affected check `Not checked`.

## 7. Visual inspection standards and honest limitations

- Inspect each figure at a resolution sufficient to read labels and distinguish structures.
- A contact sheet is for navigation and overview only; open each figure individually for scientific and caption matching.
- Inspect both source asset and its rendered placement when both exist. If only one is available, state the limitation.
- Text extraction, OCR, document XML, filenames and image-generation prompts cannot establish that a visual matches its caption or adjacent explanation.
- For image-heavy PDFs, inspect the actual page image. If the host cannot inspect every in-scope figure at adequate resolution, narrow the scope explicitly or return `Partially reviewed / evidence incomplete`; do not claim a full audit.
- If a biological feature is uncertain, verify it against an authoritative Biology source or refer it to a subject editor. Do not turn a visual impression into a confident scientific claim.

## 8. Report findings precisely

For each numbering or illustration mismatch, give the exact document, page, LO, object ID and, where applicable, panel/label. State the expected content or ID, what the artifact actually shows, the evidence inspected, why the difference matters and the smallest sufficient correction. Distinguish a verified error from an ambiguous brief, missing evidence or author decision. Where the same error recurs, group the finding but list every affected location.

Do not report harmless visual differences as errors merely because a reviewer prefers another style. The governing standard is the latest approved project brief, scientific accuracy, learner comprehension, accessibility and consistency across the relevant edition.
