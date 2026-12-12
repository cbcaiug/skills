# Figure Legibility and Final-Output QA — Independent Review Procedure

## Governing standard
Apply to every in-scope figure/variant. Normative floors are in sibling Studio reference `../../curriculumpress-studio/references/20-figure-legibility-and-output-qa.md`. Read it and the current theme. Reviewer independently inspects actual source and final output; Studio register or another AI's assertion is evidence to verify, not proof.

## Asset and placed dimensions
Record figure ID, document/edition/variant, final PDF version, source asset, class (continuous-tone photo, raster line-art/diagram/text-heavy visual, or vector), source and post-crop pixels, final placed width/height in mm, and crop/resampling/compression/rasterisation notes. Missing crop dimensions means incomplete. Metadata DPI is not placed-size evidence.

Calculate horizontal PPI = post-crop width pixels ÷ (placed width mm ÷ 25.4); vertical PPI = post-crop height pixels ÷ (placed height mm ÷ 25.4). Use helper:
`python3 ../../curriculumpress-studio/scripts/figure_resolution.py --asset-type photograph --pixel-width 2400 --pixel-height 1600 --placed-width-mm 203.2 --placed-height-mm 135.5`
Use `--asset-type raster-diagram` for raster diagrams. Both axes must pass.

Internal floors: continuous-tone photographs 300 PPI both axes; raster diagrams/line art/charts/maps/screenshots/text-heavy visuals 600 PPI both axes; vector art has no raster PPI while paths/live text remain vector in final PDF. These are CurriculumPress internal floors, not NCDC/universal printer rules. Below-floor raster requires documented publisher exception plus final-size proof. Unknown placement is provisional; rasterised vector is checked at 600 PPI.

## Final PDF inspection
Inspect every figure in page context:
- **Actual print size:** essential labels, structures, line work, symbols, units, legends and scale bars readable without zoom; labels at least 12 pt. Record physical proof, actual-size PDF or ruler-calibrated screen.
- **PDF 100%:** inspect blur, compression, jagged edges, clipped strokes, missing detail, broken glyphs, collisions, leader lines and target ambiguity.
- **PDF 200%:** inspect fine text/lines, arrows, markers and resampling; fail if defects impair print-size interpretation.
- **PDF 400%:** diagnostic only; ordinary pixel structure alone is not failure or proof.
- **Grayscale:** ensure colour is not the only carrier of meaning.
- **Export fidelity:** verify vectors/live text not rasterised, substituted, clipped or softened; disclose when object-level verification is unavailable.

A 100% screen view is not calibrated physical proof. Never claim physical print verification without a physical proof.

## Labels and connectors
Check spelling, science, 12 pt minimum and target mapping. Prefer live text or editable vector labels/leader lines. Do not accept blurred generated lettering. Embedded labels are text-heavy raster: check at 600 PPI and print size; if blurred/malformed/too small, recommend clean base plus editable labels. Check line weight, arrows, connectors, scale bars, markers and grayscale contrast.

## Per-figure status
- **Pass:** PPI/vector status verified, placement known, labels meet theme, final PDF passes print-size/100%/200%/grayscale and no material defect remains.
- **Issue/fail:** threshold missed without exception; essential detail/labels blurred, clipped, unreadable or ambiguous; labels below 12 pt; export degrades meaning; grayscale loses essential distinctions.
- **Not checked/not verified:** source, crop, placement or final render/inspection unavailable. Not pass.

Essential labels/structures unreadable are normally Major; serious misconception or invalid assessment may be Critical. Decorative detail may be Moderate/Minor. State evidence and impact.

## Register/report
For each figure/use record asset class, source/post-crop pixels, placed mm, PPI axes/threshold/gate, label size/layer, print-size/100%/200%/optional 400%/grayscale, vector preservation, final PDF/version, inspector and exception evidence. Never guess. Use Not checked/Not available/Provisional. Report counts passed, failed and unverified.

## Rework
Recommend an adequate correction: better source, smaller placement, vector art, editable labels, less recompression or revised crop/layout. Do not programmatically draw organisms/organs/tissues/cells/cell structures/apparatus as replacement bases. After changes to image/crop/placement/labels/export/renderer, re-render and repeat affected checks. Preserve original and record revised version.
