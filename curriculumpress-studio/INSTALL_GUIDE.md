# Install / update CurriculumPress Studio v3

## Recommended: replace the old Skill folder with the complete v3 folder

This keeps the Skill instructions, references, templates, design tokens and scripts together.

1. Close or reload your IDE agents after the update.
2. Back up the old folder by renaming it:

```bash
mv ~/.agents/skills/curriculumpress-studio ~/.agents/skills/curriculumpress-studio-v2-backup
```

3. Extract the complete `CurriculumPress_Studio_Skill_v3.zip` into `~/.agents/skills/`.
4. Confirm the final structure is:

```text
~/.agents/skills/
└── curriculumpress-studio/
    ├── SKILL.md
    ├── references/
    ├── templates/
    ├── scripts/
    ├── examples/
    ├── tests/
    └── theme/
        ├── README.md
        ├── tokens/
        ├── references/
        ├── templates/
        └── scripts/
```

Do not put `theme/` beside `curriculumpress-studio/`. It belongs inside the Skill folder.

## Alternative: add the standalone theme ZIP to an existing v2 folder

If you intentionally want to keep v2 and add only the visual theme:

1. Extract `CurriculumPress_Biology_Theme_v1.zip` into the existing `~/.agents/skills/curriculumpress-studio/` folder. The result must be `~/.agents/skills/curriculumpress-studio/theme/`.
2. Replace the existing root `SKILL.md` with the separately supplied v3 `SKILL.md`.
3. Replace `references/10-document-production-and-qa.md` with the v3 copy included in the full v3 ZIP.
4. Keep the rest of the existing v2 references/templates/scripts.

The recommended route remains installing the complete v3 ZIP so all components stay version-aligned.

## Verify the installation

From a terminal:

```bash
python3 ~/.agents/skills/curriculumpress-studio/scripts/validate_skill.py
python3 ~/.agents/skills/curriculumpress-studio/theme/scripts/validate_theme.py
```

For a document build test:

```bash
cd ~/.agents/skills/curriculumpress-studio
python3 theme/scripts/build_docx.py --input theme/samples/example-content.json --output /tmp/biopress-theme-test.docx
```

If a command fails because a dependency is missing, the theme's `references/23-template-engine-and-automation.md` explains the required tools. `python-docx` is required for the builder; LibreOffice is required for ODT/OTT/DOTX/PDF export; QR generation has an optional `qrcode[pil]` dependency.
