# Static Package Checks

Static validation can verify package structure, frontmatter, file references, archive integrity and helper-script syntax. It cannot prove scientific accuracy, pedagogical quality or live Skill behaviour.

Before distribution:
- [ ] ZIP has one top-level `curriculumpress-reviewer/` folder.
- [ ] `SKILL.md` exists directly inside that folder and has valid YAML `name` and `description`.
- [ ] Every relative file referenced by `SKILL.md` exists.
- [ ] `references/12-numbering-and-illustration-to-text-consistency.md` is present and referenced by the main Skill.
- [ ] Object-numbering and figure-to-text audit CSV templates are present with headers.
- [ ] Main Skill output instructions require a numbering/illustration coverage summary.
- [ ] URL/resource verification reference and dedicated audit register are present and referenced by `SKILL.md`.
- [ ] URL extraction helper is syntax-checked and tested against plain text, DOCX, PDF annotations and an outer ZIP where supported.
- [ ] URL instructions distinguish offline discovery from live destination/content verification and disclose extraction limitations.
- [ ] Scripts compile/run and have clear usage instructions.
- [ ] Templates contain no project-specific confidential data.
- [ ] ZIP integrity test passes.
- [ ] New acceptance scenarios cover sequence gaps/duplicates, brief/caption/prose mismatches, alt text, variants, subfigures and honest visual-inspection limits.
- [ ] At least one folder and one ZIP inventory smoke test runs.
