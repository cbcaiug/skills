#!/usr/bin/env python3
"""Validate CurriculumPress Studio package structure, links, prompts and theme alignment.

This is a package-integrity check. It does not certify curriculum, Biology,
rights, visual quality, NCDC approval or live agent behaviour.
"""
from __future__ import annotations

import ast
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_MD = ROOT / "SKILL.md"


def main() -> int:
    failures: list[str] = []
    if not SKILL_MD.is_file():
        print("FAIL: canonical SKILL.md is missing")
        return 1

    skill = SKILL_MD.read_text(encoding="utf-8")
    if not skill.startswith("---\n"):
        failures.append("SKILL.md must begin with YAML frontmatter")
        front = ""
    else:
        parts = skill.split("---", 2)
        front = parts[1] if len(parts) >= 3 else ""
        if len(parts) < 3:
            failures.append("YAML frontmatter closing delimiter is missing")

    name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
    desc = re.search(r"^description:\s*(.*?)\s*$", front, re.M)
    if not name or name.group(1) != "curriculumpress-studio":
        failures.append("Skill frontmatter name must be curriculumpress-studio")
    if not desc or not desc.group(1).strip().strip('"').strip("'") or len(desc.group(1)) > 1024:
        failures.append("Skill description is missing or exceeds 1,024 characters")

    for dirname in ("references", "templates", "examples", "scripts", "tests", "theme", "prompts"):
        if not (ROOT / dirname).is_dir():
            failures.append(f"required directory missing: {dirname}/")

    md_files = list(ROOT.rglob("*.md"))
    link_count = 0
    for md_file in md_files:
        md_text = md_file.read_text(encoding="utf-8")
        for raw in re.findall(r"\]\(([^)]+)\)", md_text):
            target = raw.split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_count += 1
            candidate = (md_file.parent / target).resolve()
            if ROOT.resolve() not in candidate.parents and candidate != ROOT.resolve():
                failures.append(f"local link escapes Skill folder in {md_file.relative_to(ROOT)}: {raw}")
            elif not candidate.exists():
                failures.append(f"broken local link in {md_file.relative_to(ROOT)}: {raw}")

    required_files = [
        "references/01-workflow-and-approval.md",
        "references/02-curriculum-and-progression.md",
        "references/03-pedagogy-and-exposition.md",
        "references/05-assessment-and-integration.md",
        "references/07-illustrations-and-rights.md",
        "references/10-document-production-and-qa.md",
        "references/16-asset-first-illustration-production.md",
        "references/20-figure-legibility-and-output-qa.md",
        "references/17-multimedia-and-digital-resources.md",
        "references/18-page-composition-and-pagination.md",
        "references/19-investigation-design-and-reporting.md",
        "references/24-coursebook-house-rules.md",
        "references/25-project-space-and-file-governance.md",
        "references/26-prompt-library-and-integration.md",
        "prompts/PROMPT_LIBRARY.md",
        "prompts/item-writer.html",
        "prompts/lesson-plans-no-bv.html",
        "prompts/uace_lessonplans_ncdc.html",
        "prompts/uace-sow-no-bv.html",
        "scripts/install_theme_bundle.py",
        "scripts/validate_prompt_library.py",
        "scripts/static_scenario_checks.py",
        "scripts/figure_resolution.py",
        "INSTALL_GUIDE.md",
        "PACKAGE_MANIFEST.md",
        "templates/lo-outline-template.md",
        "templates/table-plan-template.md",
        "templates/page-composition-plan-template.md",
        "templates/asset-intake-register.csv",
        "templates/multimedia-resource-register.csv",
        "scripts/validate_register.py",
        "tests/test_figure_resolution.py",
        "theme/README.md",
        "theme/tokens/design-tokens.json",
        "theme/references/19-visual-design-system.md",
        "theme/references/20-component-style-catalogue.md",
        "theme/references/21-document-templates-and-formats.md",
        "theme/references/22-page-layout-and-typesetting.md",
        "theme/references/23-template-engine-and-automation.md",
        "theme/templates/html/BioPress_Sample_Page.html",
        "theme/templates/html/BioPress_Theme.css",
        "theme/scripts/house_style_builder.py",
        "theme/scripts/build_docx.py",
        "theme/scripts/create_templates.py",
        "theme/scripts/validate_theme.py",
        "theme/tests/test_theme_xml.py",
        "theme/scripts/export_formats.sh",
        "theme/scripts/render_and_inspect.sh",
    ]
    for rel in required_files:
        if not (ROOT / rel).is_file():
            failures.append(f"required file missing: {rel}")

    qa_path = ROOT / "references/20-figure-legibility-and-output-qa.md"
    if qa_path.is_file():
        qa_text = qa_path.read_text(encoding="utf-8").lower()
        for phrase in ("300 ppi", "600 ppi", "actual print size", "100%", "200%", "400%", "12 pt", "post-crop", "not verified"):
            if phrase not in qa_text:
                failures.append(f"figure QA standard missing term: {phrase}")
    asset_register = ROOT / "templates/asset-intake-register.csv"
    if asset_register.is_file():
        with asset_register.open(encoding="utf-8-sig", newline="") as handle:
            headers = set(next(csv.reader(handle)))
        required_figure_columns = {"asset_type","post_crop_pixel_width","post_crop_pixel_height","placed_width_mm","placed_height_mm","effective_ppi_x","effective_ppi_y","resolution_threshold_ppi","resolution_gate","print_size_check","pdf_100_percent_check","pdf_200_percent_check","grayscale_check"}
        missing = required_figure_columns.difference(headers)
        if missing:
            failures.append("asset-intake-register.csv missing figure-QA fields: " + ", ".join(sorted(missing)))

    # These files are generated by the installer and required before packaging/upload.
    generated_files = [
        "theme/templates/word/BioPress_Authoring_Master.docx",
        "theme/templates/word/BioPress_Authoring_Master.dotx",
        "theme/templates/word/BioPress_Teacher_Resource_Master.docx",
        "theme/templates/word/BioPress_Teacher_Resource_Master.dotx",
        "theme/templates/libreoffice/BioPress_Authoring_Master.odt",
        "theme/templates/libreoffice/BioPress_Authoring_Master.ott",
        "theme/templates/libreoffice/BioPress_Teacher_Resource_Master.odt",
        "theme/templates/libreoffice/BioPress_Teacher_Resource_Master.ott",
        "theme/templates/pdf/BioPress_Design_Specimen.pdf",
    ]
    missing_generated = [rel for rel in generated_files if not (ROOT / rel).is_file()]
    if missing_generated:
        failures.append(
            "generated authoring templates are missing; run scripts/install_theme_bundle.py first: "
            + ", ".join(missing_generated)
        )

    try:
        tokens = json.loads((ROOT / "theme/tokens/design-tokens.json").read_text(encoding="utf-8"))
        fonts = tokens.get("fonts", {})
        if fonts.get("body") != "Caladea" or fonts.get("heading") != "Caladea":
            failures.append("theme tokens must define Caladea as body and heading font")
        if fonts.get("body_size_pt") != 12 or fonts.get("figure_label_size_pt") != 12:
            failures.append("theme tokens must define 12 pt body and figure labels")
        profile = tokens.get("page_profiles", {}).get("book_189x248", {})
        if profile.get("width_mm") != 189 or profile.get("height_mm") != 248:
            failures.append("theme tokens must define the 189 x 248 mm book profile")
        if profile.get("text_width_mm") != 146.8:
            failures.append("book profile must retain a 146.8 mm printable text column")
        table_rules = tokens.get("table_rules", {})
        if table_rules.get("preferred_width_mm") != 146.8 or table_rules.get("maximum_width_mm") != 147.0:
            failures.append("theme tokens must enforce 146.8 mm preferred / 147 mm maximum table width")
        figure_rules = tokens.get("figure_rules", {})
        if not figure_rules.get("alt_text_required"):
            failures.append("theme tokens must require figure alt text")
        if not figure_rules.get("living_organism_or_apparatus_base_must_not_be_code_drawn"):
            failures.append("theme tokens must preserve the no-code-drawn living organism/apparatus rule")
        if not figure_rules.get("agent_must_not_generate_figure_base"):
            failures.append("theme tokens must preserve author-side image generation for figure bases")
        components = tokens.get("semantic_components", {})
        for key in ("competency", "learning_outcomes", "practical", "safety", "aoi", "teacher_only", "video_resource", "glossary"):
            if key not in components:
                failures.append(f"theme tokens missing semantic component: {key}")
    except Exception as exc:
        failures.append(f"design-tokens.json could not be validated: {exc}")

    try:
        manifest = (ROOT / "prompts/PROMPT_LIBRARY.md").read_text(encoding="utf-8")
        entries = re.findall(r"\|\s*([a-z0-9_-]+\.html)\s*\|\s*([^|]+)\|\s*([0-9a-f]{40})\s*\|", manifest)
        if len(entries) != 4:
            failures.append(f"prompt manifest must contain exactly four snapshots; found {len(entries)}")
    except Exception as exc:
        failures.append(f"could not parse prompt manifest: {exc}")

    py_files = list((ROOT / "scripts").glob("*.py")) + list((ROOT / "theme/scripts").glob("*.py")) + list((ROOT / "theme/tests").glob("*.py")) + list((ROOT / "tests").glob("*.py"))
    for script in py_files:
        try:
            ast.parse(script.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            failures.append(f"Python syntax error in {script.relative_to(ROOT)}: {exc}")

    print(f"Skill root: {ROOT}")
    print(f"SKILL.md lines: {len(skill.splitlines())}")
    print(f"Markdown files inspected: {len(md_files)}")
    print(f"Local Markdown links checked: {link_count}")
    print(f"Python scripts syntax-checked: {len(py_files)}")
    for failure in failures:
        print("FAIL: " + failure)
    if failures:
        print(f"\nValidation failed: {len(failures)} issue(s).")
        return 1
    print("PASS: Studio structure, prompts, Caladea theme, templates, local references and Python syntax are valid.")
    print("NOTE: This does not certify curriculum, scientific accuracy, rights, rendered quality, printer compliance or live agent behaviour.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
