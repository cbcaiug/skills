# CurriculumPress Skills — installation and Quick/AWS packaging

## 1. Pull the consolidated branch

Clone the repository, or fetch and check out the consolidation branch in an existing clone:

    git clone https://github.com/cbcaiug/skills.git
    cd skills
    git checkout feat/curriculumpress-skill-consolidation

For an existing clone:

    git fetch origin
    git checkout feat/curriculumpress-skill-consolidation
    git pull --ff-only

Keep both folders side by side: curriculumpress-studio/ and curriculumpress-reviewer/. Reviewer consumes shared Studio rules from the sibling folder; do not detach it from Studio.

## 2. Install the compact canonical theme bundle once

From the repository root, run:

    python3 curriculumpress-studio/scripts/install_theme_bundle.py

The installer verifies and expands the compact 47.8 KB XZ source archive, installs the canonical Caladea theme source, and regenerates the learner and teacher DOCX/DOTX masters. It also creates ODT/OTT and the PDF design specimen when LibreOffice is installed.

The installer runs the theme XML regression test. It does not bundle font files. Caladea should be installed in the active runtime. If Caladea is unavailable, use only the approved serif fallback, Liberation Serif, and record that substitution.

To install source without generating templates, run:

    python3 curriculumpress-studio/scripts/install_theme_bundle.py --skip-template-generation

## 3. Run package validation

From the repository root:

    python3 curriculumpress-studio/scripts/validate_skill.py
    python3 curriculumpress-studio/scripts/validate_prompt_library.py
    python3 curriculumpress-studio/scripts/static_scenario_checks.py
    python3 curriculumpress-studio/theme/tests/test_theme_xml.py
    python3 curriculumpress-reviewer/scripts/validate_skill_package.py

For an actual generated DOCX, also run the theme validator and render/inspect every page. These checks do not certify curriculum accuracy, scientific correctness, licensing, NCDC approval or publication readiness.

## 4. Create the Quick/AWS ZIP

For the first upload, include both Skill folders, all authoring/review references, four prompt files, templates, builders, validators and tests. Include the expanded theme files and regenerated Office/PDF masters. This first package tests the actual self-contained Skill rather than relying on an unresolved bootstrap.

### Safe exclusions after successful installation

These are reproducible, nonessential outputs:

- curriculumpress-studio/theme/samples/output/ (generated specimen DOCX/PDF/page renders/contact sheets);
- all __pycache__/ folders, *.pyc and *.pyo;
- temporary render files, local caches and transient logs;
- generated test output images where the underlying test definitions/scripts remain;
- curriculumpress-studio/tests/PHASE2_THEME_TEST_RESULTS.md (historical test result; tests remain);
- the bootstrap-only theme/distribution/2026-12-09-v2.2.0/part-*.b64 files and curriculumpress-studio/scripts/install_theme_bundle.py, but only after the theme source and all Word/LibreOffice/PDF templates have been successfully expanded and verified in the same checkout.

### Never exclude

Never remove either root SKILL.md, author-approved references 01–19 or 24–26, any Reviewer references/templates/validators, the four specialist prompt copies, coursebook planning/practical/figure/table/media templates, the theme tokens, semantic catalogue, HTML/CSS theme, canonical house_style_builder.py, JSON adapter, template generator, theme validator, XML tests or generated learner/teacher Office masters and PDF specimen.

Large NCDC source PDFs, topic-specific figures, manuscripts, figure banks, project registers and HANDOVER records belong in the project workspace, not the reusable Skill ZIP.

## 5. If Quick/AWS rejects the ZIP size

Do not remove rules, prompts, authoring templates, theme source or validation code. First exclude generated renders/caches from the safe-exclusion list. If still too large, remove the bootstrap bundle parts and installer only after installation has succeeded and all expanded theme files/templates are present. Recalculate the ZIP size after each exclusion and retain the exact exclusion list with the package test results.
