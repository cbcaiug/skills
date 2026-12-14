# 20 — Semantic component style catalogue

`../tokens/design-tokens.json` contains the definitive component mapping. The following catalogue explains their instructional purpose and expected presentation. It preserves the older BioPress component breadth but maps it onto the author-approved Caladea/green-orange house design.

| Component | Primary presentation | Purpose / use |
|---|---|---|
| Chapter/topic opener | Green banner, fixed topic title, LO subtitle, orange bottom rule | Topic identity; same fixed title across all LOs |
| Competency | Pale green full panel | Exact topic competency |
| Learning outcomes | Pale green full panel | Exact LO wording and codes |
| Core explanation | White reading surface; green headings | Main coherent exposition; do not colour-box every paragraph |
| Key definition / definition | Pale green full panel | Essential term with precise meaning |
| Key vocabulary / glossary | Pale green full panel or glossary layout | Technical terms and definitions |
| Recall / Getting started | Pale blue full panel | Optional retrieval where meaningful; never compulsory |
| Explore | Pale blue full panel | Observation, scenario, evidence or inquiry entry |
| Think and Predict | White surface with accent rule | Prediction before explanation/investigation |
| Pair activity | Pale blue full panel | Structured paired learning |
| Group activity | Pale blue full panel | Collaborative task with identifiable evidence |
| Individual activity | White surface with accent rule | Independent application or reflection |
| Practical investigation | Blue title band over white procedure surface | Aim, variables, materials, method, observations/results, analysis and safety |
| Observations | Pale green full panel | Evidence/observations, clearly distinguished from interpretations |
| Safety | Pale red full panel | Hazards, controls, safe disposal and protective steps |
| Low-cost alternative | Pale grey full panel | Feasible alternative plus its scientific limitations |
| Worked example | Pale blue full panel | Guided solution/reasoning |
| Misconception | Pale amber full panel | Candidate misconception, diagnostic clue and corrective explanation |
| Biology in Context | Pale amber full panel | Verified local/East African or wider real-world application |
| Scenario / Read the scenario | Pale blue full panel | Self-contained stimulus and learner task(s) |
| Support | Pale grey full panel | Scaffolding without lowering the LO |
| Core pathway | Pale blue full panel | Main task at intended LO demand |
| Extension / Challenge | Pale purple full panel | Optional transfer/depth appropriate to the LO |
| Check understanding / Assessment | Pale blue full panel or table | Formative/summative evidence matched to LO |
| Self-assessment / Reflection / Stop and think | Pale amber or blue/white treatment per token | Learner reflection and next-step judgement |
| Topic summary | Pale green full panel | Integrated key ideas, not a disconnected fact list |
| Beyond syllabus / Enrichment | Pale purple full panel | Explicitly identified, sourced and approved extension |
| Activity of Integration | Pale amber full panel | Topic-level integrated task; teacher RACE grid kept separate |
| Score guide | Pale blue full panel or green-header table | Teacher-facing assessment guidance, unless inclusion is approved |
| Teacher only | Pale grey full panel | Facilitation, answers, misconceptions and teacher protocols |
| Video / Watch it | Pale blue full panel | Clickable thumbnail, author-supplied clickable QR, title/channel/duration/link and viewing purpose |
| Standard comparison table | White body, green header | Comparison/classification/reference |
| Assessment/data table | White body, green or token-specific header | Measurements, processed data and assessment evidence |
| Figure/caption | White surface, green figure number and muted caption | Scientific figure with alt text and rights/accuracy checks |
| References | White reading surface; green heading | Clickable references in the chosen reference style |

## Component implementation

- A full-panel component is a **whole-body container**, not a decorated heading. All nested paragraphs, lists, subheadings, tables, figures and links stay inside the shaded/bordered cell.
- Use the 3 pt accent left border and token colour/background. Keep short panels together; allow long panels to split only at logical points when explicitly configured.
- White-rule components use a white body and accent rule. Practical components use a coloured title band with a white procedure surface.
- Preserve all older semantic components that remain useful. Do not collapse distinct meanings into one generic “callout” style merely to reduce code.
- Component titles are human-readable, not internal token names. Ensure heading hierarchy remains logical for screen readers and document navigation.
- A component is optional unless the LO, assessment guidance or author-approved outline makes it relevant. Do not force a recall box, puzzle, table, video, practical, differentiation pathway or scenario into every LO.

## Avoid

- A coloured title with the body detached below it.
- Every paragraph inside a coloured panel.
- A panel with no meaningful instructional purpose.
- A different colour for the same semantic component between documents.
- Colour-only distinctions, saturated page backgrounds, tiny text or shrinking a table to conceal overflow.
- Labelling a thumbnail/link/QR as an embedded player.


## Panel title typography

Panel titles use the H2 hierarchy: Caladea 13 pt bold. H1 remains 16 pt bold. Body text and figure labels remain Caladea 12 pt. A tinted title is not a substitute for a whole-body panel; all nested body content remains inside the semantic container.
