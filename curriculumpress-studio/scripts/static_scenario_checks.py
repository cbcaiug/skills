#!/usr/bin/env python3
"""Static presence checks for the consolidated CurriculumPress Studio rules."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
files = list((ROOT / "references").glob("*.md")) + list((ROOT / "theme/references").glob("*.md"))
all_text = "\n".join(p.read_text(encoding="utf-8").lower() for p in files)
all_text += "\n" + (ROOT / "SKILL.md").read_text(encoding="utf-8").lower()

checks = {
    "outline-first approval gate": ["outline first", "explicit approval"],
    "adaptive 5E opening choices": ["item-writer-style scenario", "video", "specimen", "direct exposition", "never compulsory"],
    "concept-first and definition-first flexibility": ["concept-first", "definition-first"],
    "purposeful table and width rules": ["147 mm", "column widths"],
    "asset-first prompts and rights": ["self-contained", "rights clearance"],
    "no programmatic living organism/apparatus drawings": ["never programmatically draw", "living organisms", "apparatus"],
    "author-side image generation": ["agent must not use its own image-generation tool", "author to run externally"],
    "Watch it media": ["watch it", "clickable thumbnail", "qr"],
    "Item C exact scoring guide": ["task | sample response | score | guidance", "whole-number scores"],
    "A-E learner sequence": ["a quick questions", "c read the scenario", "e how am i doing"],
    "complete house and workspace rules": ["references/24-coursebook-house-rules.md", "references/25-project-space-and-file-governance.md"],
    "conditional specialist prompt library": ["prompts/prompt_library.md", "uace-sow-no-bv.html"],
    "current Caladea theme": ["caladea", "147 mm"],
    "shared renderer direction": ["house_style_builder.py", "json interface"],
}
failed = []
for label, needles in checks.items():
    missing = [needle for needle in needles if needle.lower() not in all_text]
    if missing:
        failed.append((label, missing))
        print(f"FAIL: {label}: {missing}")
    else:
        print(f"PASS: {label}")
print(f"\nStatic instruction checks: {len(checks)-len(failed)}/{len(checks)} passed.")
print("This is a presence check, not a live model behaviour or rendered-page test.")
raise SystemExit(1 if failed else 0)
