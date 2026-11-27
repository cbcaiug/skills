# Curriculum fidelity, source extraction and progression intelligence

## Contents
- Authority hierarchy
- Exact extraction
- Whole-syllabus search
- Relationship taxonomy
- Scope directives
- Verification and uncertainty

## 1. Authority hierarchy

1. **Original NCDC syllabus PDF:** official curriculum metadata, exact outcomes, topic/competency, sequence, period allocation, suggested learning and assessment guidance, notes, footnotes, exclusions and ICT guidance.
2. **NCDC textbook specifications and evaluation guidelines:** publishing and evaluation guidance. Verify exact clauses and current status from the documents; distinguish mandatory wording, evaluation criteria, recommendations and outdated/provisional requirements.
3. **Curriculum Registry and structured APIs:** discovery and cross-reference aids. Verify text/version/page against the original syllabus PDF.
4. **Lawfully accessible Biology textbooks and teacher books:** explanations, teaching approaches, examples, diagrams and practical ideas. They do not override NCDC or scientific evidence.
5. **Authoritative scientific sources:** specialist textbooks, peer-reviewed sources, universities, scientific organisations, official agencies and relevant standards.
6. **Model knowledge:** only a fallback for general explanation, never a substitute for official curriculum wording or scientific source verification.

If sources conflict, preserve both records, show exact discrepancy and ask the author. Do not silently reconcile.

## 2. Exact curriculum extraction

Copy the following exactly from the source: subject, class/level, term, theme, topic number/title, competency, learning outcome code and wording, KUSVA indicator, suggested activity text when quoted, notes, exclusions and ICT instructions.

Retain original spelling and punctuation inside exact quotations even where they differ from British English used in authored prose. Never drop `(k)`, `(u)`, `(s)`, `(v)` or `(a)` indicators when present.

For each extracted field, capture:
- Source title and edition/year.
- Actual filename or stable URL.
- Printed page and PDF page (record both if different).
- Exact section/table/column where relevant.
- Access or inspection date.
- Extraction method (visual, parsed text, registry/API, OCR, manual transcription).
- Human verification status.

A registry or OCR result is a candidate transcription. A human must compare it with the original source page before it is labelled author-verified. If the PDF cannot be opened, mark the value unverified and do not claim character-for-character validation.

## 3. Extract more than the LO column

Inspect the complete relevant topic and nearby sequence. Capture:
- Topic competency and every relevant LO.
- Topic and programme/term sequence.
- Period allocation.
- Suggested teaching/learning activities.
- Sample assessment strategies.
- Notes and footnotes.
- Exclusions and scope limitations.
- ICT support and digital-resource instructions.
- Cross-cutting/generic skills guidance where stated.
- Any topic-wide instruction that affects only some LOs.

Maintain a Scope Directives register. A topic-wide directive is not automatically relevant to every LO; document the applicability decision and rationale.

## 4. Search the whole relevant curriculum

Before proposing an LO outline, search across the complete relevant syllabus scope, not only the current topic. For Uganda Lower Secondary Biology the default scan is S1–S4; for A-Level, use the applicable S5–S6 syllabus and any explicit prior-learning links. Expand beyond this only when the author requests it or a relevant source supports it.

Search both terms and concepts. Consider synonyms, underlying processes, biological structures, skills and contexts. Use authorised Curriculum Registry data to discover candidate links, then verify against original syllabus material.

Do not state that the full syllabus was searched unless all relevant source files/sections were actually available and inspected. Record search limitations.

## 5. Relationship taxonomy

Use distinct labels:

- **Direct prerequisite:** earlier learning needed to understand the present LO.
- **Supporting prerequisite:** helps understanding but is not essential.
- **Previously introduced / prior exposure:** concept has appeared earlier; it may need retrieval or brief extension.
- **Reinforcement / retrieval:** earlier learning worth reactivating, but not necessarily a formal prerequisite.
- **Contextual / analogy:** familiar knowledge that can provide an entry point, not a prerequisite.
- **Same-course sequence:** an earlier LO in the same unit or sequence.
- **Process / conceptual link:** a related biological process that clarifies or must be distinguished from the current idea.
- **Cross-topic application:** current LO applies knowledge developed in another topic.
- **Forward progression:** a later outcome extends the concept. This is not prior knowledge and must not be used as a prerequisite or taught prematurely.

For every link record: link ID, current LO, source class/term/topic, exact previous LO wording and ID, source edition, printed/PDF locator, relationship type, scientific/curricular rationale, planned use, confidence/evidence, verification status and author decision.

## 6. AI proposes; author decides

The AI can recommend, rank and explain candidate links. The author approves, revises or rejects each link. Do not infer that learners encountered or mastered earlier content merely because the syllabus intended it to be taught. A recall activity should remain possible without old notes and should not assume mastery.

## 7. Provenance tags

Use tags in planning and registers:
- `[NCDC]` — exact or source-faithful curriculum material.
- `[AUTHOR-PROPOSED]` — supplied or directed by author.
- `[AI-PROPOSED]` — generated suggestion awaiting review.
- `[NEW ACTIVITY]` — newly designed learning activity.
- `[ENRICHMENT]` — useful material beyond the essential LO scope.

Do not display internal tags in a clean student edition. Preserve them in the editorial audit trail.

## 8. Uncertainty handling

Use explicit status values such as `Not accessed`, `Extracted - unverified`, `Author verified`, `Conflicting source`, `Pending author decision`, `Rejected`. Never convert uncertainty into a confident statement. A missing locator is not a licence to invent one.
