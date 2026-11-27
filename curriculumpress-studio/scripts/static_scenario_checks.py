#!/usr/bin/env python3
"""Static presence checks for CurriculumPress operating and theme instructions.
Not a live LLM behaviour test or a visual QA test.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
files = list((ROOT / "references").glob("*.md")) + list((ROOT / "theme/references").glob("*.md"))
all_text = "\n".join(p.read_text(encoding="utf-8").lower() for p in files)
all_text += "\n" + (ROOT / "SKILL.md").read_text(encoding="utf-8").lower()

checks = {
    "outline-only first response and approval": ["outline first, outline only", "wait for explicit approval"],
    "lo-by-lo drafting default": ["work lo by lo by default", "do not merge manuscript sections"],
    "prior-learning and progression intelligence": ["analyse the wider syllabus", "forward progression", "syllabus coverage is not proof"],
    "optional recall, mandatory analysis": ["recall is conditional", "displayed starter/recall task is optional"],
    "concept-first and definition-first flexibility": ["concepts, not a formula", "definition-first"],
    "differentiation without fixed learner labels": ["support", "core", "extension", "permanent learner labels"],
    "purposeful table planning": ["tables are purposeful", "table/data plan"],
    "asset-first illustration workflow": ["asset-first illustration workflow", "self-contained generation prompts", "preserve aspect ratio"],
    "multimedia validation and offline fallback": ["exact video/resource urls", "offline fallback", "do not claim one is another"],
    "paragraph/page integrity": ["ordinary short paragraphs", "split long content at logical boundaries", "keep a figure and caption together"],
    "learner/teacher separation": ["separate learner and teacher content", "teacher-only"],
    "visual theme is mandatory": ["use the canonical biopress visual theme", "do not improvise a generic"],
    "semantic palette exists": ["biology green", "learning teal", "application amber", "assessment blue", "safety red", "enrichment purple"],
    "all key components styled": ["getting started", "practical investigation", "activity of integration", "teacher-only", "video resource"],
    "multiple page composition modes": ["full-page", "half-page", "side-by-side", "inline", "multi-panel"],
    "templates for Word and LibreOffice": ["dotx", "ott", "odt", "docx", "pdf"],
    "production scripts referenced": ["build_docx.py", "export_formats.sh", "render_and_inspect.sh"],
}

failed = []
for name, needles in checks.items():
    missing = [needle for needle in needles if needle.lower() not in all_text]
    if missing:
        failed.append((name, missing))
        print(f"FAIL: {name}: missing cues {missing}")
    else:
        print(f"PASS: {name}")

print(f"\nStatic instruction checks: {len(checks) - len(failed)}/{len(checks)} passed.")
print("These checks test presence of instructions and files, not runtime model behaviour or page-render quality.")
raise SystemExit(1 if failed else 0)
