# Installation and use

## Claude custom Skill

1. Upload `curriculumpress-reviewer-skill-v1.1.1.zip` using Claude's Skills interface.
2. Enable the Skill.
3. In the Claude Project where source documents are stored, attach the actual manuscript package and request an independent review.
4. Keep the authoring Skill enabled too if useful; the reviewer Skill remains a separate capability.

The archive contains one top-level folder named `curriculumpress-reviewer/`, with `SKILL.md` inside it.

## Update an existing installation (Linux / KDE Neon)

From the directory containing the downloaded ZIP, preserve the current installation and extract the new folder:

```bash
cd ~/Downloads
cp -a ~/.agents/skills/curriculumpress-reviewer ~/.agents/skills/curriculumpress-reviewer-backup-v1.1.0-20261126
unzip -o curriculumpress-reviewer-skill-v1.1.1.zip -d ~/.agents/skills/
```

The archive contains the `curriculumpress-reviewer/` folder. The existing installation is replaced by the v1.1.1 files; the backup remains available for rollback. Reload the agent/IDE after updating. Adjust the ZIP location if the browser saved it somewhere other than `~/Downloads`.

## OpenCode / Codex / other `.agents/skills` consumers

For a first-time install, extract the ZIP into `~/.agents/skills/` so its top-level folder lands at:

`~/.agents/skills/curriculumpress-reviewer/`

```bash
mkdir -p ~/.agents/skills
unzip -o ~/Downloads/curriculumpress-reviewer-skill-v1.1.1.zip -d ~/.agents/skills/
```

Expected entry point:

`~/.agents/skills/curriculumpress-reviewer/SKILL.md`

Restart/reload the agent if required by the host.

## BioPress workspace

Run the reviewer from the project root when possible, e.g. `~/cbcaiug/projects/BioPress`. It should inspect `AGENTS.md`, project instructions, source folders, the current `curriculumpress-studio/` copy, and the active global Skill if accessible. If reviewing a standalone ZIP from another location, extract to a temporary working copy; do not modify the archive or source package.

## Verify the updated package

From a terminal:

```bash
python3 ~/.agents/skills/curriculumpress-reviewer/scripts/validate_skill_package.py
```

The reviewer should now have these audit templates:
- `templates/object-numbering-register.csv`
- `templates/figure-to-text-audit-register.csv`
- `templates/url-resource-audit-register.csv`

To discover visible and embedded URLs in a supplied folder or ZIP (offline extraction only):

```bash
python3 ~/.agents/skills/curriculumpress-reviewer/scripts/extract_url_inventory.py /path/to/review-package --output /path/to/review-output/url-resource-audit-register.csv
```

The URL verification procedure is in `references/13-url-and-online-resource-verification.md`. The extractor does not connect to the internet or validate content; the reviewer needs available browser/web tools for those checks. It may need supplementation for scanned pages, image-only links and QR codes.

## Example requests

**One LO:**

"Use CurriculumPress Reviewer to review LO 5.1(a) learner notes and teacher resource. Inspect the actual DOCX, PDF, figures, outline and source references. Do not edit. Give me prioritised findings with exact page/figure/question locations."

**Whole topic:**

"Independently audit Topic 5.1 (LO a–f) as a connected topic. Check all learner notes, teacher resources, figures, assessments, period allocation, terminology and cross-LO consistency. Do not edit."

**Visual-only:**

"Review only the DOCX/PDF visual production and theme fidelity. First inspect the current approved theme and tokens. Render every supplied PDF page. Compare DOCX and PDF. Do not assess or change Biology content."

**Reconcile two AI reports:**

"Compare these two independent reports against the original manuscript and source evidence. Merge duplicates, resolve supported disagreements, identify unresolved human decisions and create a correction register. Do not vote by majority or edit the manuscript."
