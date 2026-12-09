#!/usr/bin/env python3
"""Validate CurriculumPress Skill package structure and local references.

This checks package integrity only. It cannot verify curriculum, Biology,
rights, rendered quality or live agent behaviour.
"""
from __future__ import annotations
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_MD = ROOT / "SKILL.md"


def main() -> int:
    failures: list[str] = []
    warnings: list[str] = []
    if not SKILL_MD.is_file():
        print("FAIL: canonical SKILL.md is missing at the Skill root")
        return 1

    text = SKILL_MD.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        failures.append("SKILL.md must begin with YAML frontmatter")
        front = ""
    else:
        parts = text.split("---", 2)
        front = parts[1] if len(parts) >= 3 else ""
        if len(parts) < 3:
            failures.append("YAML frontmatter closing delimiter is missing")

    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
    desc_match = re.search(r"^description:\s*(.*?)\s*$", front, re.M)
    if not name_match:
        failures.append("frontmatter name is missing or not lowercase kebab-case")
    else:
        name = name_match.group(1)
        if len(name) > 64:
            failures.append("frontmatter name exceeds 64 characters")
        if name != ROOT.name:
            failures.append(f"Skill folder name ({ROOT.name}) does not match frontmatter name ({name})")
    if not desc_match:
        failures.append("frontmatter description is missing")
    else:
        desc = desc_match.group(1).strip().strip('"').strip("'")
        if not desc or len(desc) > 1024:
            failures.append("frontmatter description is empty or exceeds 1,024 characters")
        if "<" in desc or ">" in desc:
            failures.append("frontmatter description contains XML-like angle brackets")

    for dirname in ("references", "templates", "examples", "scripts", "tests", "theme"):
        if not (ROOT / dirname).is_dir():
            failures.append(f"required directory missing: {dirname}/")

    link_count = 0
    md_files = list(ROOT.rglob("*.md"))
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
        "references/10-document-production-and-qa.md",
        "references/15-table-and-data-presentation.md",
        "references/16-asset-first-illustration-production.md",
        "references/17-multimedia-and-digital-resources.md",
        "references/18-page-composition-and-pagination.md",
        "references/24-coursebook-house-rules.md",
        "references/25-project-space-and-file-governance.md",
        "references/26-prompt-library-and-integration.md",
        "prompts/PROMPT_LIBRARY.md",
        "prompts/item-writer.html",
        "prompts/lesson-plans-no-bv.html",
        "prompts/uace_lessonplans_ncdc.html",
        "prompts/uace-sow-no-bv.html",
        "scripts/validate_prompt_library.py",
        "templates/lo-outline-template.md",
        "templates/table-plan-template.md",
        "templates/page-composition-plan-template.md",
        "templates/asset-intake-register.csv",
        "templates/multimedia-resource-register.csv",
        "scripts/validate_register.py",
        "theme/tokens/design-tokens.json",
        "theme/references/19-visual-design-system.md",
        "theme/references/20-component-style-catalogue.md",
        "theme/references/21-document-templates-and-formats.md",
        "theme/references/22-page-layout-and-typesetting.md",
        "theme/references/23-template-engine-and-automation.md",
        "theme/templates/word/BioPress_Authoring_Master.docx",
        "theme/templates/word/BioPress_Authoring_Master.dotx",
        "theme/templates/libreoffice/BioPress_Authoring_Master.odt",
        "theme/templates/libreoffice/BioPress_Authoring_Master.ott",
        "theme/templates/pdf/BioPress_Design_Specimen.pdf",
        "theme/scripts/build_docx.py",
        "theme/scripts/export_formats.sh",
        "theme/scripts/render_and_inspect.sh",
        "theme/scripts/validate_theme.py",
    ]
    for rel in required_files:
        if not (ROOT / rel).is_file():
            failures.append(f"required file missing: {rel}")

    try:
        tokens = json.loads((ROOT / "theme/tokens/design-tokens.json").read_text(encoding="utf-8"))
        for key in ("colours", "fonts", "semantic_components", "layout_modes", "page_profiles"):
            if key not in tokens:
                failures.append(f"design tokens missing key: {key}")
        for key in ("recall", "practical", "safety", "aoi", "assessment", "teacher_only", "video_resource"):
            if key not in tokens.get("semantic_components", {}):
                failures.append(f"design tokens missing component: {key}")
    except Exception as exc:
        failures.append(f"design-tokens.json could not be parsed: {exc}")

    py_files = list((ROOT / "scripts").glob("*.py")) + list((ROOT / "theme/scripts").glob("*.py"))
    for script in py_files:
        try:
            ast.parse(script.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            failures.append(f"Python syntax error in {script.relative_to(ROOT)}: {exc}")

    print(f"Skill root: {ROOT}")
    print(f"SKILL.md lines: {len(text.splitlines())}")
    print(f"Markdown files inspected: {len(md_files)}")
    print(f"Local Markdown links checked: {link_count}")
    print(f"Python scripts syntax-checked: {len(py_files)}")
    for warning in warnings:
        print("WARNING: " + warning)
    for failure in failures:
        print("FAIL: " + failure)
    if failures:
        print(f"\nValidation failed: {len(failures)} issue(s).")
        return 1
    print("PASS: Skill structure, frontmatter, local references, theme assets and Python syntax are valid.")
    print("NOTE: This does not certify curriculum, scientific accuracy, rights, rendered layout, printer compliance or live agent behaviour.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
