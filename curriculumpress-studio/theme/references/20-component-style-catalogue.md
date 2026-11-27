# Component style catalogue

Use `../tokens/design-tokens.json` for the definitive mappings.

| Component | Background | Accent | Use |
|---|---|---|---|
| Chapter opener | Deep green | Green | Chapter number/title, optional hero image |
| Competency | Pale green | Green | Competency panel |
| Learning outcomes | Pale green | Green | Verbatim LOs and codes |
| Core explanation | White | Green headings | Main reading text |
| Key definition | Light grey | Teal | Short definition; keep term and meaning together |
| Key vocabulary | White/light grey | Teal | Term labels, glossary links |
| Getting Started / Recall | Pale teal | Teal | Optional, verified prior-learning retrieval |
| Explore | Pale teal | Teal | Observation/inquiry opener |
| Think and Predict | White | Teal side rule | Short prediction prompt |
| Pair / Group activity | Pale teal | Teal | Collaborative learner task |
| Individual activity | White | Teal accent | Individual task |
| Practical investigation | White | Teal title band | Aim, materials, method, observations, analysis |
| Safety | Pale red | Red | Cautions and risk controls |
| Low-cost alternative | Light grey/pale teal | Teal | Resource adaptation and limitations |
| Worked example | Pale blue | Blue | Stepwise worked example |
| Misconception | Pale amber | Amber | Misconception, diagnostic clue and correction |
| Biology in Context | Pale amber | Amber | Local/real-world application |
| Scenario | Pale amber or pale blue | Amber/blue | Evidence-rich problem context |
| Differentiation A | Pale green | Green | Support/scaffold path |
| Differentiation B | Pale teal | Teal | Core pathway |
| Differentiation C | Pale amber | Amber | Extension/challenge pathway |
| Stop and Think | White | Teal side rule | Pause question |
| Check understanding | Pale blue | Blue | Formative questions |
| Self-assessment / reflection | Pale blue | Blue | Learner reflection/checklist |
| Topic summary | Pale green | Green | End-of-topic key points |
| Activity of Integration | Amber banner + pale amber scenario | Amber | Topic-level integration task |
| Score guide | White, blue header table | Blue | Teacher resource unless learner edition deliberately includes it |
| Beyond-syllabus | Pale purple | Purple | Optional extension with justification |
| Teacher-only | Pale slate | Slate | Teacher guidance, answer keys, facilitation |
| Video resource | Pale teal | Teal | Link/QR and offline alternative |
| Standard comparison table | White with green header | Green | Structural/process comparisons |
| Data/assessment table | White with blue header | Blue | Experimental or assessment data |
| Figure | White | Neutral border | Illustration with ID, caption and scale note |
| References | White | Green heading | APA or selected reference style |

## Implementation note
In `build_docx.py` a component is a `panel` (legacy alias `callout`). Its entire body is nested inside the shaded/bordered table cell via a `blocks` array; supported children are `paragraph`, `heading`, `list`, `table`, `figure`, `link` and `spacer`. The panel variant (full tint, white-with-rule, title band or chapter fill) is derived from the component's `style` token, never hardcoded per document. `validate_theme.py` inspects the resulting DOCX XML and cross-checks the JSON so a shaded title with a detached body fails validation.

## Avoid
- Styling only the panel title while leaving the body on a white page (this is a FAILED theme application).
- Every paragraph inside a coloured panel.
- Large saturated backgrounds on ordinary reading pages.
- Different colours for the same semantic component.
- Tiny coloured text on saturated fills.
- Decorative colour without instructional meaning.
