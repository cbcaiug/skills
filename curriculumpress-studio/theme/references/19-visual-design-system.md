# 19 — Canonical visual design system

## 1. Authority and design intent

`../tokens/design-tokens.json` is the single source of truth for the current theme. `references/24-coursebook-house-rules.md` is the author-approved house-style authority. This module explains the visual system; it must not create a second palette, alternative page profile or conflicting typography specification.

The design is a Biology coursebook, not a generic business report. Use a white reading surface, Caladea typography, a fixed dark-green topic banner, orange rule, semantic pale panels, restrained colour and clear information hierarchy. A coloured heading by itself is not a semantic panel. Ordinary explanatory prose remains on white.

## 2. Typography

- Body: **Caladea 12 pt**.
- Figure labels: **Caladea 12 pt at final printed width**.
- H1: Caladea 16 pt, bold, Biology green, with a 1 pt bottom rule.
- H2: Caladea 13 pt, dark green.
- Captions: Caladea 10 pt; figure caption text muted, caption number green/bold. Table captions green/bold.
- Small ancillary text: use token sizes; do not reduce learner-facing body text to force content onto a page.
- Caladea must be checked in the active rendering environment. If unavailable, use only an approved, metrically suitable serif fallback (currently Liberation Serif), record the substitution and flag it for review. Never silently substitute Arial, Liberation Sans or another sans-serif. Do not bundle font binaries in the Skill ZIP.

## 3. Page profile and text column

The author-approved coursebook profile is 189 × 248 mm, with margins L 21.2 mm, R 21.0 mm, T 19.0 mm, B 22.0 mm. This yields a 146.8 mm text column. The 147 mm maximum is an upper bound, not a target to exceed. The profile remains subject to confirmation against current NCDC specifications and the printer before publication lock.

An optional A4 working-proof profile is 210 × 297 mm with margins L/R 31.6 mm and T/B 25 mm, retaining the 146.8 mm text column. It is available for requested JSON-generated proofs only; no separate A4 master is shipped, and A4 is not a substitute for the intended book trim.

Both profiles live in `../tokens/design-tokens.json`. The builder reads them; do not hard-code alternative dimensions in document scripts.

## 4. Colour roles

Use the exact token values; hex values below omit the `#` only for compact display.

| Role | Token | Value | Use |
|---|---|---|---|
| Biology green | `biology_green` | `1E5B3C` | Topic banner, H1, competency/outcome/key definition panels, standard table headers |
| Dark green | `dark_green` | `123D28` | H2 and deep hierarchy |
| Orange rule/application | `orange_rule` / `application_amber` | `B26A00` | Banner bottom rule, Stop and think, Look closely, application/challenge headings as tokenised |
| Learning blue | `learning_teal` | `2B6A9E` | Activity, Read the scenario, Watch it and investigation identity |
| Ink | `ink` | `263238` | Body copy on white and pale backgrounds |
| Muted | `muted` | `555555` | Ancillary text and teacher/help surfaces |
| Panel tints | token-specific | `EAF3EC`, `EAF2F9`, `FFF4DD`, `F0EDF8`, `FCEBE9`, `F3F3F3` | Pale semantic backgrounds only |
| Table alternate | `table_alternate` | `F7FAF8` | Alternating body rows |
| Table border | `border` | `BFC9C2` | Fine table/cell borders |

Red/blue arrow conventions in Rule 24 are figure-specific and must be accompanied by labels/keys or line differences so grayscale reproduction remains understandable. Never rely on colour alone.

## 5. Topic banner

The banner contains the eyebrow `BIOLOGY · SENIOR [N] · TERM [N]`, one fixed, single-line topic title, and an italic LO-specific subtitle. Use Biology green `1E5B3C`, white title text, pale eyebrow text and the orange `B26A00` bottom rule.

The topic title is decided before the first LO and reused character-for-character across every LO in that topic. Do not insert a manual line break into the fixed topic title. A long LO subtitle may use deliberate line breaks. Neither title nor subtitle may be auto-hyphenated.

## 6. Panels and semantic treatments

Panel titles use the H2 style: Caladea 13 pt bold. Full panels have a pale body tint, a prominent **3 pt left accent border** (Word `w:sz=24` eighths of a point), a matching component title, dark body text and internal padding. The full body—including nested paragraphs, lists, subheadings, tables, figures and links—must remain inside the panel container. Short panels should not split across pages.

There are three distinct visual treatments:

1. **Full-body panel:** tinted body plus 3 pt left rule and coloured title.
2. **White reading surface with accent rule:** white body with a coloured left rule and label; used for components whose token explicitly specifies a white surface.
3. **Title band over white surface:** coloured heading/title band followed by a white body; used for practical/investigation presentation.

Use token-defined semantic components. Do not put ordinary paragraphs inside coloured boxes merely to decorate the page. Do not use a saturated full-page fill except for the banner or an explicitly planned section opener.

## 7. Tables and figures

Tables have a green header row with white text, pale alternating rows, fine borders, explicit fixed column widths and a total width no greater than 146.8 mm (never above 147 mm). Repeat header rows and prevent individual rows from splitting. The builder must reject over-width tables rather than silently clipping or shrinking content.

Figures preserve aspect ratio and meaningful content. Keep the figure with its caption; use Caladea 12 pt labels; no hyphenation in figure captions. Apply every figure-specific rule in Rule 24, including author-generated unlabelled bases, no programmatic drawing of organisms/apparatus, correct label dots/leader lines, inset limits, alt text, rights and page-fit calculation.

## 8. Accessibility and print

- Colour is never the only signal; retain text labels, shapes, line styles or captions.
- Check contrast and grayscale reproduction.
- Supply meaningful alternative text for every image.
- Use semantic headings and real table header rows.
- Preserve searchable text and readable links in PDF.
- Render and inspect every page; a successful DOCX/PDF export is not proof of layout quality.

## 9. Token maintenance

When a design decision changes, update `../tokens/design-tokens.json` first, then align this reference, the component catalogue, builder tests and templates. Search for stale values elsewhere in `theme/`. Do not maintain separate hard-coded palettes in Word scripts, JSON adapters or CSS.
