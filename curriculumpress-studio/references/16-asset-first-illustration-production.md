# Asset-first illustration production and placement

## 1. Objective

Plan figures early enough for the author to generate or source them before manuscript production. The approved outline should contain self-contained figure briefs and image prompts, not vague placeholders such as “insert diagram here”. The author may upload the resulting assets and have them matched, checked and placed during document assembly.

## 2. Asset-first workflow

1. **Outline:** identify every visual that materially supports the LO. Assign a stable figure ID and define purpose, caption, placement anchor and proposed layout.
2. **Prompt/source brief:** provide a complete standalone generation prompt or a precise search/source specification. Include all structures, spatial relations, visual conventions, excluded inaccuracies and print constraints.
3. **Author asset preparation:** author generates or sources the asset and names it with its stable ID where practical (e.g. `FIG-S3-T3-9.2-001_nephron.png`).
4. **Asset intake:** inspect uploaded files; match them to figure IDs. If a match is ambiguous, ask rather than guessing. Record filename, dimensions, format, colour mode, orientation, resolution evidence, source/creator, licence, prompt/version and review state.
5. **Content and rights review:** compare the asset against the approved figure brief and scientific source. A technically clear image can still be biologically wrong or uncleared for publication.
6. **Placement:** insert the approved asset into the correct manuscript anchor using the planned layout mode. Preserve aspect ratio and meaningful content.
7. **Render QA:** inspect at final page size, including labels, line weights, contrast, caption, surrounding text and page breaks.
8. **Register update:** record actual asset filename/version and statuses. Do not mark scientific or rights review complete merely because the file was placed.

Use `../templates/figure-brief-template.md`, `../templates/asset-intake-register.csv` and the existing figure/rights register.

## 3. Required figure-brief fields

Every figure brief needs a stable ID, target LO, insertion anchor, educational purpose, caption, alt text, image type, style, orientation/aspect ratio, proposed final size, subject/components, composition, labels, arrows/scale bars, palette, scientific constraints, prohibited implications, scale note, source/AI route, standalone prompt, rights route and review state.

The prompt must be usable without chat history. State:
- What must be shown and what must not be shown.
- Anatomical/spatial relationships and relative positions.
- Whether the image is realistic, schematic, simplified or not to scale.
- Portrait/landscape orientation and target ratio.
- Background, visual style, colour and contrast.
- For an AI-generated coursebook base, labels, arrows, numbers and annotations must be omitted; specify the exact label list separately for later verified placement.
- Empty space needed for labels or annotations.
- LO and educational function.
- Any species, sex, life stage, tissue or experimental conditions that matter.

For complex scientific figures, prefer unlabelled base artwork and add exact labels/arrows later as editable vector/text elements. If the author explicitly requests labelled generation, still inspect every label.

## 4. Layout modes and selection

Choose a layout for the educational purpose, content complexity, page geometry and final print readability. These are design options, not mandatory patterns:

- **Full-page / near-full-page:** complex anatomy, large ecological scene, detailed process or multi-part plate requiring close inspection.
- **Half-page / half-width:** one structure, organism, specimen or process with moderate detail.
- **Side-by-side:** diagram on one side and explanatory text/activity on the other; use a stable two-column or borderless-table layout rather than fragile floating anchors where possible.
- **Inline:** small supporting figure placed near the relevant sentence or paragraph.
- **Sequential panels:** multiple stages or comparison panels; number panels (A, B, C) and explain them in caption/text.
- **Full-width landscape:** broad processes, food webs, cycles, ecological transects or wide comparisons.
- **Inset/detail crop:** only where the crop does not hide context; label the inset and retain a full-context reference where necessary.

The outline should recommend approximate page share or width (e.g. full page, 1/2 page, 1/3 column) and orientation. Final physical dimensions depend on confirmed trim size, margins, gutter and printer requirements. Do not promise exact page placement before the manuscript is laid out.

## 5. Asset matching and image handling

- Match by figure ID/filename or explicit user mapping. Never assign an image to a figure solely because its filename seems similar if the content is ambiguous.
- Inspect the visual itself when vision tools are available. Do not infer contents from filename alone.
- Check dimensions and effective resolution at final placed size. Apply `20-figure-legibility-and-output-qa.md`: 300 effective PPI on both axes for continuous-tone raster photographs; 600 effective PPI on both axes for raster line art, diagrams, charts, maps, screenshots and text-heavy visuals. These are CurriculumPress internal floors, not NCDC or universal printer rules. Vector artwork must remain vector through final PDF export.
- Prefer SVG/PDF/vector formats for diagrams when supported by the production pipeline; PNG/TIFF for crisp raster diagrams; high-quality JPEG for photographs when appropriate.
- Preserve aspect ratio. Resize proportionally. Never stretch cells, organs, organisms or scale bars.
- Do not crop labels, scale bars, legends, organisms, anatomical structures, contextual clues or meaningful margins. Crop only with author approval and a documented reason.
- Correct EXIF orientation or an objectively wrong scan orientation only when no scientific content is altered. Ask before rotating a labelled diagram when rotation changes reading direction or relationships.
- Do not enlarge low-resolution assets beyond what remains legible. Request a higher-resolution source or choose a smaller placement.
- Keep the original uploaded asset unchanged. Work on a copy or derived version and retain the original filename/version in the register.
- Avoid unnecessary image recompression and repeated resampling.

## 6. Rights and scientific review

User-provided assets are not automatically licensed for commercial publication. Complete the rights register for every external image. Check figure-level acknowledgements and third-party content.

AI-generated artwork is not automatically exclusive, public domain or commercially cleared. Record provider/model if known, date, prompt, edits and applicable terms. Do not imitate a copyrighted textbook figure closely.

Every substantive scientific illustration must be checked by a Biology subject reviewer for structures, proportions, labels, relationships, direction, life stage, scale and caption. A generated diagram is never a genuine photograph or micrograph.

## 7. DOCX placement rules

Use inline images in anchored paragraphs as the stable default. For side-by-side image/text layouts, prefer accessible borderless tables or supported column layouts, not unconstrained floating images with text wrapping. Keep image and caption together. Add meaningful alt text. Do not rely on the picture alone for essential explanatory content.

If the requested layout cannot be produced with available tools, explain the limitation and provide a clear placeholder/placement instruction; do not claim the asset was embedded.

## 8. Release gate

Release requires approved brief/asset match, scientific and rights review, caption/alt text, both PPI axes meeting floor or verified vector preservation, labels/lines legible at print size, final-PDF inspection at 100% and 200%, grayscale check and rendered-page inspection. Apply `20-figure-legibility-and-output-qa.md`; missing measurements/final output are not verified, not pass.


## 9. Author-side AI image generation and code restrictions

Do not call the agent runtime's own image-generation tool to create a coursebook base image of laboratory apparatus, organisms, organs, tissues, cells or cell structures. Instead provide a standalone science-accurate prompt for the author to run in their chosen image tool. The prompt must request an unlabelled image with no embedded text, arrows, numbers or annotations and high-contrast print-safe rendering. The unlabelled result is the only base asset; labelled/reference alternatives are interpretive aids only and must be scientifically inspected before use.

Never substitute a programmatically drawn matplotlib/PIL/SVG depiction for real apparatus or a living thing. Programmatic overlays may add labels, leader lines, small filled round dots, crop masks and borders to an approved image base. Abstract/non-representational diagrams, graphs and flowcharts remain permitted. Ask about borderline cases rather than assuming.
