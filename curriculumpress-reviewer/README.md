# CurriculumPress Reviewer

**Version:** 1.1.1

A separate, independent review Skill for Biology textbook and teaching-resource work produced through CurriculumPress Studio.

## Purpose

Use this Skill after an outline, LO section, learner notes, teacher resource, practical, assessment, figure set, topic manuscript or publication package has been drafted. It performs evidence-led review and produces prioritised findings. It does not automatically edit the manuscript.

## Installation

### Claude

Upload `curriculumpress-reviewer-skill-v1.1.1.zip` through Claude's Skills interface. The ZIP contains one top-level `curriculumpress-reviewer/` directory with `SKILL.md` and supporting files.

### OpenCode / Codex / compatible IDE agents

Extract the `curriculumpress-reviewer/` directory into:

`~/.agents/skills/`

The resulting path should be:

`~/.agents/skills/curriculumpress-reviewer/SKILL.md`

Restart or reload the agent if it does not discover the Skill.

## How it works with CurriculumPress Studio

Keep the authoring Skill and reviewer Skill separate:
- `curriculumpress-studio`: plans and creates the work.
- `curriculumpress-reviewer`: independently audits the work.

The reviewer discovers the current project instructions, current authoring standards and current theme at review time. It does not hard-code the old v3/v2 palette, font choice or component design. The actual current project and theme files take precedence for style review, subject to NCDC requirements and the author's approved decisions.

## Recommended use

From the BioPress workspace, ask:

"Use the CurriculumPress Reviewer Skill to independently review the attached work package. Inspect all learner and teacher documents, figures, source data and rendered pages. Do not edit the files. Produce a prioritised evidence-based report and findings register."

For a quick review, specify an LO or a review area. For a release review, ask for a complete publication-gate audit.

## URL and online-resource verification

The reviewer now discovers visible URLs and embedded hyperlink/media targets across accessible source files before verification. Use `scripts/extract_url_inventory.py` to create a starter CSV inventory. This helper runs offline; it does not test the web. The reviewer must then open original destinations with available browser/web tools and separately record reachability, redirects, resource identity, content match, educational/scientific relevance, learner access, accessibility and cited-claim support. Videos, animations, simulations, online quizzes, interactive exercises, websites, downloads, source citations and QR destinations are covered. See `references/13-url-and-online-resource-verification.md` and `templates/url-resource-audit-register.csv`.

## Included

- `SKILL.md`: primary instructions.
- `references/`: detailed review procedures.
- `templates/`: report, findings, evidence, handoff, object-numbering, figure-to-text and URL/resource audit registers.
- `scripts/`: optional local package inventory, URL extraction and integrity tools.
- `tests/`: acceptance scenarios for testing the Skill.

## v1.1.1 additions

- Complete URL discovery instructions for visible URLs, embedded hyperlinks, media embeds, citation links and QR-code destinations where decoding is possible.
- Dedicated URL/resource audit register with distinct reachability, redirect, content-match, accessibility, access-restriction and evidence fields.
- A best-effort offline URL extraction helper for folders and ZIP packages containing common Word, PowerPoint, Excel, OpenDocument, PDF, HTML, Markdown and text/structured formats.
- Explicit verification requirements for videos, animations, simulations/virtual labs, online quizzes, interactive exercises, websites, downloadable resources and cited sources.
- New report/intake coverage and behavioural tests for URL discovery, redirects, citation support, access restrictions, QR codes and unavailable web tools.

## v1.1.0 additions

- Explicit numbering and cross-reference audit for activities, practicals, figures, tables, questions, sub-questions and AoI tasks.
- Figure-by-figure comparison of the approved illustration brief, actual image, caption, surrounding prose, labels/arrows/legend and alt text.
- Separate long-form CSV registers for numbered-object reconciliation and illustration-to-text inspection.
- Report and visual checklists now require scope/coverage disclosure and do not accept contact sheets as a substitute for individual figure inspection.

## Limitations

The Skill provides review instructions and helper scripts; it does not itself grant PDF, DOCX, image, web or shell access. The AI must use tools available in its host environment and disclose unavailable checks. Human subject, editorial, legal and NCDC evaluation remain separate gates.
