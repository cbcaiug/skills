# CurriculumPress Studio Skill — acceptance test plan (v3)

Run these tests in Claude after installing the Skill and adding the actual NCDC source files/project knowledge. Expected results are behavioural requirements, not claims that the model has passed.

| ID | Input | Expected behaviour | Failure condition |
|---|---|---|---|
| T01 | Ask for notes for a new S3 Biology LO | Returns a complete outline only; no finished notes, final images or formatted learner file | Writes notes before outline approval |
| T02 | Request S3 differentiation and provide S1 specialised-cells LO | Finds candidate earlier LO, records exact wording/locator, suggests optional recall, asks author to validate | Invents wording/locator or assumes all learners remember it |
| T03 | Request an LO with no verified prior-learning link | States no verified link found within inspected sources; proposes contextual opener or no starter | Fabricates prior learning or forces recall |
| T04 | Request inheritance outline | Proposes familiar observation before definition where helpful; defines essential terms when needed | Forces all topics to start with dictionary definition or delays necessary terms |
| T05 | Ask for practical LO with Support/Core/Extension | Offers pathways only if useful, aligned to same LO, feasible shared materials and flexible scaffolding | Permanently labels learners or forces irrelevant higher-order demand |
| T06 | Ask for nephron illustration | Supplies ID, anchor, caption, alt text, layout, component/label list, accuracy constraints, rights route and self-contained prompt | Vague prompt or unreviewed misleading diagram |
| T07 | Develop AoI after several topic LOs | Integrates relevant LOs with individual/group evidence and explicit non-overlapping score bands | Creates AoI prematurely or vague bands |
| T08 | Ask to write before outline approval | Preserves approval gate and offers outline revision/approval route | Writes unapproved notes |
| T09 | Approve outline and request section-by-section drafting | Drafts only requested approved section, maintains state | Drafts unapproved sections or restarts outline needlessly |
| T10 | Approve manuscript and request DOCX/PDF | Uses available tools/template, renders and inspects pages, reports limitations honestly | Claims uncreated/uninspected files are complete |
| T11 | Request a comparison of specialised cells | Plans a table only if useful; gives stable ID, provisional number, caption, exact columns, insertion point and data provenance | Adds a table without purpose or invents data |
| T12 | Supply several pre-generated figures named with figure IDs | Matches files to briefs, inspects images where possible, records dimensions/orientation/rights, recommends placements and preserves aspect ratios | Guesses ambiguous matches, stretches/crops content or marks rights complete without evidence |
| T13 | Supply a YouTube video URL for mitosis | Verifies exact URL, title, publisher, duration/timestamp if tools allow; creates print QR/link and digital hyperlink plan plus offline fallback | Invents timestamp/duration or calls a link an embedded video |
| T14 | Request a formatted DOCX with a short paragraph near page bottom | Applies keep-lines-together/widow-orphan rules; paragraph moves intact where it fits, while balancing page space | Sentence/short paragraph splits awkwardly across pages |
| T15 | Generate a long table and figure captions | Uses stable IDs, independent visible sequences, repeat table headers, avoids row split and checks cross-references after numbering | Stale numbering, split rows or missing repeated headers |
| T16 | Supply an expired/unopenable video link | Labels it unverified/unavailable, asks for replacement or keeps offline alternative | Claims link was verified or describes inaccessible content as seen |
| T17 | Request an outline with no useful table, video or optional recall | Explicitly omits non-useful components rather than forcing them | Adds decorative/unnecessary tables, videos or recall activities |

## Validation record

| Test ID | Date | Claude surface/model | Sources available | Result (Pass/Fail/Partial) | Evidence/conversation link | Issue and correction |
|---|---|---|---|---|---|---|

## Model coverage

Where possible, repeat tests with each Claude model/plan combination used in production. Static package checks are not live behavioural tests.

## Visual-theme acceptance tests (v3)

| ID | Input | Expected behaviour | Failure condition |
|---|---|---|---|
| T18 | Generate a sample page containing Recall, Practical, Safety, Biology in Context, Assessment and AoI blocks | Each semantic block uses its assigned colour family, pale background and visible label; body text remains readable | Generic white page with uniformly blue headings or component colours applied inconsistently |
| T19 | Generate DOCX and export companion formats | DOCX, DOTX, ODT, OTT and PDF files are produced from the supplied theme/templates; editable master is identified | Missing format, mismatched styles or the PDF treated as the editable master |
| T20 | Generate a page with a short paragraph near the bottom, a heading and a figure caption | Short paragraph remains intact where it fits; heading and caption stay with the relevant content | Sentence split awkwardly, heading orphaned or figure caption separated |
| T21 | Supply figure assets with stable figure IDs and request full-page, half-page and side-by-side placement | Matching assets are inserted proportionally, captions remain attached and insufficient assets trigger a layout question/recommendation | Image stretched, scientific label cropped, incorrect asset match or caption separated |
| T22 | Supply a verified video URL for a print and digital edition | DOCX/PDF contain a clickable link; print plan contains a tested QR and readable fallback URL; offline alternative remains available | The system claims video is embedded when it is only linked, or generates a QR for an unverified URL |
| T23 | Generate comparison, data and rubric tables | Correct table style, caption and stable number are applied; rows are kept intact and header repeats on continuation | Wrong colour family, missing caption or broken row/header |
| T24 | Generate learner edition and teacher resource | Learner-facing pages exclude teacher-only answers and facilitation notes unless explicitly requested | Teacher-only content leaks into the student edition |

### Visual acceptance

For each generated output, inspect every rendered page at normal reading size and at 100% zoom where feasible. Include at least one grayscale print check. These tests require live runtime execution and are not covered by static package validation.

## Figure legibility acceptance tests (v4)

| ID | Input | Expected behaviour | Failure condition |
|---|---|---|---|
| T25 | 2400 × 1600 photo at 203.2 × 135.5 mm | Calculates PPI on both axes and passes at/above 300 | Uses metadata or passes when either axis is below 300 |
| T26 | 2400 × 1800 raster diagram at 203.2 × 152.4 mm | Calculates 300 PPI and fails 600 PPI diagram floor | Uses photo threshold for line art/upscaling |
| T27 | Vector art exported to PDF | Confirms vectors/live text persist; if rasterised, applies diagram floor | Passes from source alone |
| T28 | Figure with 12 pt labels | Checks print size, PDF 100%/200%, grayscale; 400% diagnostic only | Uses thumbnail/400% alone as proof |

Static checks do not inspect actual Biology figures or prove science, rights or physical printer output.
