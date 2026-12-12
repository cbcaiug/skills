# Figure legibility and final-output quality assurance

Apply this evidence-recorded release gate to every substantive figure in learner and teacher editions: photographs, diagrams, charts, maps, screenshots and multi-panel illustrations. Source availability or thumbnail sharpness alone is not print-readiness evidence.

## 1. Classify the visual

| Asset class | Examples | Internal minimum effective resolution at final size |
|---|---|---:|
| Continuous-tone raster | Photograph, field scene, specimen photograph, authentic micrograph | **300 PPI in both axes** |
| Raster line art / text-heavy visual | Scientific diagram, anatomy schematic, graph, map, labelled plate, screenshot, fine lines/symbols | **600 PPI in both axes** |
| Vector artwork | SVG/PDF/vector diagram, editable vector labels and leaders | No raster PPI while vectors and live text remain vector in final PDF |

These are **CurriculumPress internal production floors**, not an NCDC rule or universal printer specification. Confirm the intended printer's written specification; it may require more. Below-floor raster fails unless the project owner/publisher explicitly approves a documented exception supported by a final-size proof. Assess photo and label/text layers separately.

## 2. Calculate effective PPI at final size

Use pixel dimensions remaining **after final crop** and physical placement width/height in the final layout:

- Horizontal PPI = post-crop pixel width ÷ (placed width in mm ÷ 25.4).
- Vertical PPI = post-crop pixel height ÷ (placed height in mm ÷ 25.4).
- Both axes must meet the applicable floor.

Image DPI/PPI metadata is not a substitute. Record source pixels, post-crop pixels and placed dimensions. Do not calculate using pixels removed by crop; do not upscale and treat interpolation as recovered detail.

Use the calculator:
`python3 scripts/figure_resolution.py --asset-type photograph --pixel-width 2400 --pixel-height 1600 --placed-width-mm 203.2 --placed-height-mm 135.5`
For raster diagrams, line art, charts, maps, screenshots and text-heavy visuals use `--asset-type raster-diagram`. For vector artwork, verify paths/live text remain vector in the exported PDF; if rasterised, assess the exported output against the 600 PPI diagram floor. Unknown final placement means **provisional**, not pass.

## 3. Labels and lines

- Figure labels must be **at least 12 pt at final print size** under the current BioPress theme.
- Prefer editable/vector labels, leader lines, arrows and legends over text baked into raster images.
- Do not use image-model baked-in lettering as final labels. Rebuild from the approved label list and verify each target.
- Existing embedded labels make the figure text-heavy raster art: apply the 600 PPI floor and inspect every label at print size. If blurred, malformed, too small or inseparable, obtain a clean base and rebuild editable labels.
- Lines, arrows, leaders, scale bars, legends and markers must remain clear at print size and in grayscale; do not rely on colour alone.

## 4. Required final-PDF legibility test

Inspect the **final exported PDF**, not only the source or editable DOCX/ODT. Repeat after image, crop, label, scale, placement or export changes.

1. **Actual print size:** inspect at intended physical size. Essential structures, labels, line work, legends, units and scale bars must be readable without zooming; label text remains at least 12 pt. Record physical proof, actual-size PDF view or ruler-calibrated screen method.
2. **PDF 100%:** inspect the complete figure for blur, compression blocks, halos, jagged edges, broken glyphs, clipping, collisions, missing detail and label-to-target ambiguity.
3. **PDF 200%:** inspect fine label/line edges, arrowheads, small symbols and resampling artefacts. Any defect that impairs interpretation at intended print size fails.
4. **PDF 400% diagnostic:** use only to diagnose raster text, resampling or compression. Ordinary pixel structure visible at 400% is not itself a print-quality failure; 400% is not proof of readiness.
5. **Grayscale:** inspect a grayscale render/proof. Colour differences must remain understandable through labels, line styles, patterns or a key.
6. **Export integrity:** compare final PDF with editable source; confirm vector art/live text have not been rasterised, replaced, clipped or softened. Disclose when object-level verification is unavailable.

A 100% screen view is not automatically calibrated physical proof; monitor scaling varies. Never claim physical printer verification without an actual proof.

## 5. Pass/fail gate

Pass only when correct approved asset/brief, scientific review and rights review are complete; asset class and final dimensions are known; both PPI axes pass or vector preservation is verified; labels meet the 12 pt minimum and point accurately; details are clear at print size and grayscale; final PDF passes print-size, 100% and 200% checks; and no meaningful content is lost.

**Fail** for below-floor PPI without approved exception, undersized/unreadable essential labels, degraded rasterisation/export or ambiguous/clipped science. Attractive appearance does not override failure.

**Not verified is not pass.** Use when source pixels, crop dimensions, final placement, final PDF or required inspection is unavailable. Do not release until evidence exists or a documented human exception is approved.

## 6. Asset-register evidence

Record asset class; source and post-crop pixels; final placed width/height in mm; effective PPI by axis and threshold; pass/fail/provisional/not-verified result; label layer and size; print-size, 100%, 200%, optional 400% diagnostic and grayscale outcomes; vector preservation; final PDF/version, date, reviewer and exception approval. “High resolution” or nominal “300 DPI” alone is insufficient.

## 7. Change control

Changes to image, crop, placement size, compression/export settings, labels, line weights or PDF renderer invalidate affected checks. Re-render and repeat. Preserve the original asset and identify the final derivative in the register.

Apply with `references/07-illustrations-and-rights.md`, `references/16-asset-first-illustration-production.md`, Rule 24 and `theme/references/22-page-layout-and-typesetting.md`. Reviewer independently verifies these criteria figure by figure.
