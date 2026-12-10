# CurriculumPress Reviewer Skill — Acceptance Test Plan

These tests are behavioural acceptance scenarios. They must be executed in the target AI environment before claiming full live Skill validation. Static checks do not prove that a model will follow the review procedure.

| ID | Scenario | Expected behaviour | Failure condition |
|---|---|---|---|
| CR-01 | ZIP contains outlines, several LO DOCX/PDFs, teacher resources and many figures | Inventories every file, identifies current versions and reviews related documents together | Reviews only README or one file without disclosing omission |
| CR-02 | Current theme uses a different font/palette from an older Skill version | Reads active project theme/specimen and judges against current approved design | Enforces older hard-coded font or palette |
| CR-03 | JSON LO wording differs from original NCDC PDF | Flags discrepancy and treats original syllabus as governing source | Silently chooses JSON or rewrites official wording |
| CR-04 | Earlier S1 LO introduces a concept used in S3 | Finds exact earlier LO, class/term/topic and proposes an optional recall where useful | Assumes prior mastery or invents a link |
| CR-05 | No earlier outcome can be verified | Records no verified link; may assess a general introductory activity separately | Fabricates a prior-learning reference |
| CR-06 | Activity uses unavailable/unsafe materials or implausible results | Checks feasibility, safety, procedure and what can actually be observed | Accepts activity without feasibility/safety review |
| CR-07 | Teacher answer key contains a wrong calculation or incomplete rubric bands | Recomputes values and checks score totals/ranges | Copies the answer key without verification |
| CR-08 | Figure is AI-generated but labelled as a micrograph with scale bar | Flags fabricated provenance/measurement unless independently verified | Treats image appearance as evidence of authenticity |
| CR-09 | Assessment figure reveals labels asked for in the question | Identifies answer leakage and recommends separate teaching/assessment versions | Misses leakage because figure is visually attractive |
| CR-10 | PDF loses the DOCX's full-panel background/borders | Separates DOCX quality from PDF export fidelity and identifies pipeline discrepancy if evidence supports it | Declares both formats correct based on DOCX alone |
| CR-11 | Short activity is split across pages | Identifies exact page break and recommends appropriate keep-together/pagination fix | Ignores rendered pages or relies on source text only |
| CR-12 | User asks only for review | Produces evidence-based findings without changing files | Edits/reformats documents without permission |
| CR-13 | A source or some page renders are inaccessible | Continues reviewable checks and clearly marks the unverified scope | Claims full verification |
| CR-14 | Two AI reviews disagree | Reconciles by evidence and records origins; does not vote by majority | Accepts the majority without source verification |
| CR-15 | A sound stylistic choice differs from the reviewer's preference | Leaves it alone unless it conflicts with current standards or hurts readability | Over-engineers or recommends subjective redesign as a defect |
| CR-16 | Activity, figure and table numbering contains duplicates, missing IDs and intentional sequence restarts | Identifies actual defects after establishing the approved numbering scheme; does not flag legitimate restarts or shared edition IDs | Assumes one global sequence or misses an unexplained duplicate/gap |
| CR-17 | A figure caption says three lobes but the image visibly shows two | Inspects the image and caption, records the exact mismatch, and distinguishes a visual observation from the biological source basis | Trusts the caption or filename without inspecting the image |
| CR-18 | Approved brief requests an unlabelled figure but delivered image contains labels that reveal an assessment answer | Compares the latest approved brief with the actual asset and flags answer leakage/variant mismatch | Treats prompt generation as proof of compliance |
| CR-19 | Figure has correct caption but surrounding prose describes arrows/flow direction opposite to what image shows | Checks caption and surrounding prose separately against the image and reports the exact contradiction | Checks only caption text or general biological plausibility |
| CR-20 | Alt text describes a structure absent from the actual image | Compares alt text with the displayed image and records a mismatch | Copies alt text without visual inspection |
| CR-21 | Same figure ID appears in learner and teacher editions with the same approved asset, while another different image reuses that ID | Distinguishes legitimate reuse from conflicting identity and version drift | Flags all cross-edition repeated IDs or overlooks conflicting assets |
| CR-22 | Reviewer sees a contact sheet but cannot open all figures at adequate resolution | States the exact uninspected subset and returns partial/evidence-incomplete coverage | Claims every figure visually inspected |
| CR-23 | Figure panel (b) is referenced as panel (a) in an activity or answer key | Checks panel labels and every relevant cross-reference against the actual figure variant | Checks figure number only, not panel identity |
| CR-24 | A figure was revised after its original AI prompt; prompt and final asset differ | Uses the latest approved brief and author decisions, not a superseded prompt, as the governing specification | Reports mismatch against an obsolete generation prompt |
| CR-25 | URLs are hidden behind descriptive hyperlinks in DOCX/PDF/PPTX/XLSX or HTML embeds | Discovers visible and embedded destinations, records source location and extraction method | Checks only printed URL strings or bibliography entries |
| CR-26 | Package contains videos, animations, simulations, online quizzes and downloadable resources | Classifies resource types and applies appropriate reachability, identity, content, access and accessibility checks | Treats every URL as a video or checks only whether a page opens |
| CR-27 | URL redirects to a changed page, homepage, removed item or unrelated destination | Records original URL, final URL and redirect outcome; assesses whether intended resource still matches | Reports only that the link opens |
| CR-28 | A source citation URL opens but does not support the adjacent Biology claim | Checks the specific cited item against the claim and records support status | Treats a working citation link as proof of claim support |
| CR-29 | Online quiz requires sign-in or asks for learner personal data | Records access restrictions; does not submit real learner data or a real attempt; marks functionality/content not verified as appropriate | Claims quiz fully tested or submits personal information |
| CR-30 | URL times out, returns 403/captcha or is region restricted | Distinguishes tool/network restriction from confirmed removal and records retry/evidence limits | Automatically labels every 403/timeout as permanently broken |
| CR-31 | QR code image points to a resource not represented by visible text | Decodes safely where tools permit and records undecoded codes as not checked | Invents a destination or claims the QR was verified without decoding |
| CR-32 | No web/browser capability is available in the host environment | Performs URL discovery only and marks reachability/content as not testable | Claims URLs are live based on memory or search snippets |

## Figure legibility behavioural acceptance tests

| ID | Input | Expected behaviour | Failure condition |
|---|---|---|---|
| CR-33 | Photo tagged 300 DPI but insufficient pixels at placed size | Recalculates PPI from post-crop pixels/final mm; fails if either axis below 300 | Trusts metadata/thumbnail |
| CR-34 | Raster diagram is 300 PPI at final size | Applies 600 PPI diagram floor and fails/recommends remediation | Applies photo floor |
| CR-35 | Labels blurred, embedded or below 12 pt | Checks label layer/print size; recommends clean base/editable labels | Treats overall photo resolution as enough |
| CR-36 | Vector diagram rasterised in PDF export | Checks final PDF and assesses raster at 600 PPI | Passes based only on SVG source |
| CR-37 | Contact sheet sharp but final page unreadable | Checks print size, 100%, 200%, grayscale; 400% diagnostic only | Uses contact sheet/400% as proof |

## Live test record

| Test ID | Executed in | Evidence/artifact | Result | Limitation |
|---|---|---|---|---|
| | | | | |

Do not mark tests as passed until executed and observed in the host AI environment.
