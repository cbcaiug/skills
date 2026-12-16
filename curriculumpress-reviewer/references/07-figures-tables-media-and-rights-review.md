# Figures, Tables, Multimedia and Rights Review

## 1. Inspect every in-scope visual in context

Review the original image asset and the rendered page where it appears. When the source is a PDF, scan or image-heavy page, inspect the relevant full-page source image at sufficient resolution and zoom; use enlarged crops for detail while retaining page context. Do not rely only on filenames, alt text, captions, image-generation prompts, OCR, extracted text or a contact sheet. For every material figure, check:
- scientific accuracy of anatomy, morphology, structures and relationships;
- correct orientation, relative positioning, scale and connectivity;
- labels, leader lines, arrows, arrowheads and direction of movement;
- legends and colour coding, consistently applied within the book;
- scale bars and magnification claims;
- legibility at normal print size;
- clipping, cropping, distortion, stretching and visual artefacts;
- consistency with the text, questions and teacher answers;
- caption accuracy, figure numbering and in-text references.

For the full comparison protocol, including figure-brief/caption/prose/alt-text matching and the required audit record, follow `12-numbering-and-illustration-to-text-consistency.md`.

## 2. Figure resolution and final-output legibility is a separate mandatory check

For every in-scope figure independently follow `15-figure-legibility-and-output-qa.md`. Inspect actual source and final placed size; thumbnail, metadata DPI, register assertion or DOCX-only view is insufficient. Record asset class, crop-adjusted pixels, placed dimensions, effective PPI both axes, final-PDF print-size/100%/200%/grayscale outcome and vector-preservation status. Not verified is not pass.

## 3. Illustration-to-text consistency is a separate check

A figure can be biologically plausible and still be wrong for the passage in which it appears. Explicitly compare four distinct things:
1. **Approved brief/specification → actual image:** required structures, organism, view, orientation, number of panels, labels or deliberately absent labels, process stages, scale and exclusions. Use the latest author-approved brief, not an obsolete generation prompt.
2. **Caption → actual image:** caption names the correct organism, structure, process, view, stage and panel(s). It must not claim the image contains details that are absent, or describe a different image/version.
3. **Surrounding prose → actual image:** the illustration supports the explanation and does not contradict the text, imply an incorrect causal relationship, omit a structure needed to understand the passage or visually give a misleading emphasis.
4. **Alt text/annotations → actual image:** alternative text, labels, panel lettering, arrows, legends and callouts describe the displayed asset accurately.

For every figure, record a clear pass/issue/not-checked result for the applicable comparisons. A figure passes only when the comparison is actually supported by inspection. Do not infer a pass from an approved caption or from the fact that the illustration was generated from a prompt.

Examples of issues to detect include a caption describing a three-lobed structure while the image shows two; a figure brief requesting an unlabelled learner diagram while the delivered image contains answer-revealing labels; an arrow showing gas or fluid movement in the opposite direction to the prose; a leaf diagram implying gas exchange through an epidermis without showing the relevant stomata; and an alt description that names structures absent from the image. These examples illustrate the checking method; verify each biological conclusion against the appropriate scientific source.

## 4. Image authenticity and generated visuals

Never describe an AI-generated or illustrative image as a real photograph, specimen, photomicrograph, micrograph or observation. A generated image must not carry fabricated magnification, scale bars, specimen provenance or measurement data. If a real micrograph is required, verify its actual source and scale information.

Check whether a generated visual contains:
- anatomically impossible or missing structures;
- invented labels or malformed text;
- impossible tissue/cell arrangements;
- inconsistent number or placement of organs/structures;
- contradictory arrows or colour codes;
- accidental joining of structures that are separate in reality;
- artefacts that imply incorrect biology.

A beautiful image is not proof of biological accuracy.

## 5. Visuals used in assessment

Check whether labels, highlighted features, colour differences or callouts give learners the answer. Teaching figures may be labelled; assessment figures may need an unlabelled version. Ensure the question accurately describes which version is supplied. Compare the learner and teacher versions separately: a teacher-only annotated image must not accidentally replace the learner's assessment image, and the answer key must refer to the exact learner version.

## 6. Figure and table registers

Check unique IDs, numbering sequence, captions, insertion points, source/creator, licence, attribution, date checked, alt text, scientific review status and links to the relevant LO. Check the same figure is not assigned conflicting IDs or captions across documents. Check table IDs and captions separately from figure IDs. A repeated use of the same approved figure in learner and teacher editions may legitimately share an ID; distinguish that from two different assets incorrectly sharing one ID.

For all figures in a figure review or publication-gate scope, use `templates/figure-to-text-audit-register.csv` to document each asset/use or each materially different variant. Do not leave an in-scope figure unaccounted for.

## 7. Tables and data

Verify every table's values, units, headings, calculations, rounding, footnotes, source, row/column alignment and reference in the prose. Confirm a table is more useful than prose or a diagram for the information. Avoid overcrowded columns and unexplained abbreviations. For assessment tables, ensure supplied values are sufficient and do not contradict the answer key.

## 8. Multimedia and URLs

URL discovery and verification are mandatory for any in-scope package that contains external links, citations or QR codes. Follow `references/13-url-and-online-resource-verification.md`. Discover URLs across all accessible files, including embedded hyperlinks and media targets, not only visible video links or bibliography entries. Use `templates/url-resource-audit-register.csv` to record each occurrence and its verification result.

The audit covers videos, animations, simulations/virtual labs, online quizzes and interactive exercises, websites/articles, downloadable resources, datasets, external source citations, media embeds and QR-code destinations. Check the original destination, redirects, identity, actual resource match, educational/scientific relevance, learner access requirements, accessibility and availability of an offline alternative where relevant. A working URL alone is not proof that the content is suitable or that a cited claim is supported.

Do not claim a video has been watched if only its URL, title, thumbnail or metadata was inspected. Do not claim an interactive activity was tested if only its landing page opened. If access is blocked or the available tools cannot inspect the resource, label the relevant check unverified and state exactly why. Rights/permission checks remain separate; a publicly accessible URL does not establish reuse permission.

## 9. Rights and provenance

Check each borrowed image, substantial text excerpt, photograph, chart, video and other third-party asset has a recorded source and appropriate permission/licence for the intended use, including commercial publication if applicable. A search result or freely viewable web page is not evidence of reuse permission. Distinguish public domain, CC0, CC BY, CC BY-SA, NC, ND, stock licences and permission-required material. Do not provide legal clearance; flag uncertain rights for publisher/legal review.

## 10. Media consistency

Check colour legends, symbol meanings, gas colours, line styles, fonts, image style and caption conventions across all LOs in the topic. A convention may differ between projects if the approved design standard says so, but it must be internally consistent and explicitly explained. Do not impose an assumed universal colour (for example, gas colours) without checking the project's legend and scientific context.
