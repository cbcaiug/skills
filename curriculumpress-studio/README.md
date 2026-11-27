# CurriculumPress Studio Skill v3

A reusable Agent Skill for collaborative Uganda NCDC-aligned secondary Biology textbook development.

## What's included

- Canonical `SKILL.md` with outline-first, author-approved, LO-by-LO workflow.
- 18 editorial/curriculum/assessment/illustration/multimedia references.
- Reusable Markdown and CSV planning templates/registers.
- `theme/`: complete Biology visual design system with semantic colour tokens, component catalogue, Word and LibreOffice templates, PDF design specimen, HTML/CSS theme, JSON-to-DOCX generator, export/render scripts and QA guidance.
- Static validators and worked outline example.

## Install globally for Codex/OpenCode-compatible agents

The global location used by the author is:

`~/.agents/skills/curriculumpress-studio/`

The Skill must remain one folder. `SKILL.md` belongs at the Skill root; `theme/` is a subfolder inside that same directory. Do not install the theme as a separate Skill.

For the simplest update, back up/rename the previous `curriculumpress-studio` folder and extract the complete v3 ZIP into `~/.agents/skills/`. See `INSTALL_GUIDE.md`.

## KDE Neon document production

- LibreOffice template: `theme/templates/libreoffice/BioPress_Authoring_Master.ott`
- Editable ODT: `theme/templates/libreoffice/BioPress_Authoring_Master.odt`
- Word template: `theme/templates/word/BioPress_Authoring_Master.dotx`
- Editable DOCX: `theme/templates/word/BioPress_Authoring_Master.docx`
- A4 working variants are provided alongside the provisional trim variants.
- Visual reference: `theme/templates/pdf/BioPress_Design_Specimen.pdf`

The 189 x 248 mm page profile is provisional until current NCDC and printer requirements are confirmed. Use the A4 working profile where trim size has not been confirmed.

## Important

The example content and design specimen demonstrate layout components. They are not approved NCDC learner content. The generator is a practical starter engine, not a full desktop-publishing application. Every final manuscript still requires subject, rights, editorial, rendering and publication checks.
