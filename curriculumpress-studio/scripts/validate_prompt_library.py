#!/usr/bin/env python3
"""Verify bundled CBC AI Tool prompt snapshots against their recorded Git blob SHAs."""
from hashlib import sha1
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "prompts/PROMPT_LIBRARY.md"
PROMPTS_DIR = ROOT / "prompts"

EXPECTED_SOURCES = {
    "item-writer.html": "backend/GAS/item-writer.html",
    "uace_lessonplans_ncdc.html": "backend/GAS/uace_lessonplans_ncdc.html",
    "uace-sow-no-bv.html": "backend/GAS/uace-sow-no-bv.html",
    "lesson-plans-no-bv.html": "backend/GAS/lesson-plans-no-bv.html",
}

manifest = MANIFEST.read_text(encoding="utf-8")
pattern = re.compile(
    r"^\|\s*([a-z0-9_-]+\.html)\s*\|\s*([^|]+?)\s*\|\s*([0-9a-f]{40})\s*\|\s*([^|]+?)\s*\|\s*$",
    re.MULTILINE,
)
entries = pattern.findall(manifest)
errors = []

if len(entries) != len(EXPECTED_SOURCES):
    errors.append(f"Expected {len(EXPECTED_SOURCES)} prompt entries; found {len(entries)}")

seen = set()
for filename, source_path, expected_sha, scope in entries:
    seen.add(filename)
    expected_source = EXPECTED_SOURCES.get(filename)
    if expected_source is None:
        errors.append(f"Unexpected prompt entry: {filename}")
        continue
    if source_path.strip() != expected_source:
        errors.append(f"{filename}: expected upstream path {expected_source}, found {source_path.strip()}")

    path = PROMPTS_DIR / filename
    if not path.is_file():
        errors.append(f"Missing bundled prompt: {filename}")
        continue

    data = path.read_bytes()
    git_header = b"blob " + str(len(data)).encode("ascii") + bytes([0])
    actual_sha = sha1(git_header + data).hexdigest()
    if actual_sha != expected_sha:
        errors.append(f"{filename}: expected {expected_sha}, got {actual_sha}")
    else:
        print(f"PASS: {filename} ({actual_sha})")

for filename in EXPECTED_SOURCES:
    if filename not in seen:
        errors.append(f"Manifest is missing prompt entry: {filename}")

if errors:
    print("FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("PASS: all four prompt snapshots, source paths and Git blob SHAs are valid.")
