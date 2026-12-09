#!/usr/bin/env python3
"""Static checks for the CurriculumPress Reviewer Skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
required = [
    "SKILL.md", "README.md", "INSTALL.md",
    "references/01-review-method-and-scope.md",
    "references/02-curriculum-and-progression-review.md",
    "references/03-biology-science-and-claims-review.md",
    "references/04-pedagogy-exposition-and-prior-knowledge.md",
    "references/05-activities-practicals-and-feasibility.md",
    "references/06-assessment-answers-and-integration-review.md",
    "references/07-figures-tables-media-and-rights-review.md",
    "references/08-cross-document-language-and-editorial-review.md",
    "references/09-design-production-and-pagination-review.md",
    "references/10-publication-gates-and-human-handoff.md",
    "references/11-efficient-review-and-token-budget.md",
    "references/12-numbering-and-illustration-to-text-consistency.md",
    "references/13-url-and-online-resource-verification.md",
    "references/14-investigation-report-and-results-review.md",
    "references/15-figure-legibility-and-output-qa.md",
    "templates/master-review-checklist.md",
    "templates/review-intake-template.md",
    "templates/human-review-handoff.md",
    "templates/review-cycle.md",
    "templates/visual-review-checklist.md",
    "templates/cross-document-consistency.csv",
    "templates/finding-template.md",
    "templates/review-report-template.md",
    "templates/findings-register.csv",
    "templates/source-evidence-register.csv",
    "templates/quick-review-prompt.md",
    "templates/object-numbering-register.csv",
    "templates/figure-to-text-audit-register.csv",
    "templates/url-resource-audit-register.csv",
    "scripts/inventory_review_package.py",
    "scripts/extract_url_inventory.py",
    "tests/TEST_PLAN.md", "tests/test_url_extraction.py",
]
for rel in required:
    if not (ROOT / rel).is_file():
        errors.append(f"Missing required file: {rel}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").exists() else ""
if not skill.startswith("---\n"):
    errors.append("SKILL.md must start with YAML frontmatter")
else:
    end = skill.find("\n---\n", 4)
    if end < 0:
        errors.append("YAML frontmatter closing delimiter not found")
    else:
        fm = skill[4:end]
        name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
        desc = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not name:
            errors.append("YAML frontmatter missing name")
        elif name.group(1) != "curriculumpress-reviewer":
            errors.append(f"Unexpected Skill name: {name.group(1)}")
        if not desc:
            errors.append("YAML frontmatter missing description")
        elif len(desc.group(1)) > 1024:
            errors.append("Skill description exceeds 1024 characters")

for rel in re.findall(r"`((?:references|templates|scripts|tests)/[^`]+)`", skill):
    if not (ROOT / rel).exists():
        errors.append(f"SKILL.md references a missing path: {rel}")

# Verify that both audit registers have their expected minimum schema.
import csv
register_columns = {
    "templates/object-numbering-register.csv": {
        "Object_Type", "Sequence_Group", "Canonical_ID", "Document", "Observed_ID",
        "In_Text_Reference_Locations", "Reference_Target_Check", "Sequence_Uniqueness_Check"
    },
    "templates/figure-to-text-audit-register.csv": {
        "Figure_ID", "Document", "Asset_Path_or_Identifier", "Approved_Brief_or_Description",
        "Caption_Text", "Brief_to_Image", "Caption_to_Image", "Prose_to_Image",
        "Labels_Arrows_Legend", "Alt_Text_Match", "Rendered_Quality", "Inspection_Status",
        "Asset_Type", "Post_Crop_Pixel_Width", "Post_Crop_Pixel_Height", "Placed_Width_mm", "Placed_Height_mm", "Effective_PPI_X", "Effective_PPI_Y", "Resolution_Threshold_PPI", "Resolution_Gate", "Label_Size_pt", "Print_Size_Check", "PDF_100_Percent_Check", "PDF_200_Percent_Check", "PDF_400_Percent_Diagnostic", "Grayscale_Check", "Vector_Preservation_Check"
    },
    "templates/url-resource-audit-register.csv": {
        "URL_ID", "Occurrence_ID", "Source_File", "Location_or_Page", "Original_URL",
        "Extraction_Method", "Resource_Type", "Reachability_Status", "Content_Match_Status",
        "Date_Checked", "Evidence_or_Tool_Result"
    },
}
for rel, required_columns in register_columns.items():
    path = ROOT / rel
    if path.is_file():
        try:
            with path.open(encoding="utf-8-sig", newline="") as handle:
                headers = next(csv.reader(handle))
            missing = required_columns.difference(headers)
            if missing:
                errors.append(f"{rel} is missing required columns: {', '.join(sorted(missing))}")
        except Exception as exc:
            errors.append(f"Could not parse {rel}: {exc}")

if "12-numbering-and-illustration-to-text-consistency.md" not in skill:
    errors.append("SKILL.md does not explicitly route reviewers to reference 12")
if "figure-to-text-audit-register.csv" not in skill or "object-numbering-register.csv" not in skill:
    errors.append("SKILL.md does not name both new audit registers")
if "illustration-to-text audit coverage" not in skill.lower():
    errors.append("SKILL.md output instructions do not require an illustration/numbering coverage summary")
if "13-url-and-online-resource-verification.md" not in skill:
    errors.append("SKILL.md does not route reviewers to the URL verification procedure")
if "url-resource-audit-register.csv" not in skill:
    errors.append("SKILL.md does not name the URL/resource audit register")
if "extract_url_inventory.py" not in skill:
    errors.append("SKILL.md does not route reviewers to the URL extraction helper")
if "URL occurrences discovered" not in skill:
    errors.append("SKILL.md output instructions do not require URL discovery/verification coverage")

# Cross-skill dependencies: Reviewer consumes Studio rules rather than copying them.
studio_root = ROOT.parent / "curriculumpress-studio"
for rel in (
    "SKILL.md",
    "references/24-coursebook-house-rules.md",
    "references/25-project-space-and-file-governance.md",
    "references/26-prompt-library-and-integration.md",
    "prompts/PROMPT_LIBRARY.md",
    "prompts/item-writer.html",
    "prompts/lesson-plans-no-bv.html",
    "prompts/uace_lessonplans_ncdc.html",
    "prompts/uace-sow-no-bv.html",
    "theme/tokens/design-tokens.json",
    "theme/references/19-visual-design-system.md",
    "theme/references/20-component-style-catalogue.md",
    "references/20-figure-legibility-and-output-qa.md",
    "scripts/figure_resolution.py",
    "theme/references/22-page-layout-and-typesetting.md",
):
    if not (studio_root / rel).is_file():
        errors.append(f"Missing sibling Studio dependency: {rel}")

if "15-figure-legibility-and-output-qa.md" not in skill:
    errors.append("SKILL.md does not route figure reviews to reference 15")
if "20-figure-legibility-and-output-qa.md" not in skill:
    errors.append("SKILL.md does not identify Studio reference 20")
if "15-figure-legibility-and-output-qa.md" not in (ROOT / "references/07-figures-tables-media-and-rights-review.md").read_text(encoding="utf-8"):
    errors.append("Figure review reference 07 does not route to the procedure")
if "Effective_PPI_X" not in (ROOT / "templates/figure-to-text-audit-register.csv").read_text(encoding="utf-8"):
    errors.append("Figure audit register lacks PPI fields")
if "14-investigation-report-and-results-review.md" not in skill:
    errors.append("SKILL.md does not route practical-result review to reference 14")
if "Shared Studio standards (authoritative source)" not in skill:
    errors.append("SKILL.md does not identify the sibling Studio rules as authoritative")
if "Caladea 12 pt" in skill or "189 × 248 mm" in skill or "146.8 mm" in skill:
    errors.append("SKILL.md duplicates theme tokens/house-style values; route to current Studio theme instead")
if "Do not report absence of a literal puzzle as a defect" not in skill:
    errors.append("SKILL.md does not recognise adaptive openings")

if errors:
    print("FAIL")
    for item in errors:
        print("-", item)
    sys.exit(1)
print("PASS: required Reviewer files, frontmatter, relative references and sibling Studio dependencies")
