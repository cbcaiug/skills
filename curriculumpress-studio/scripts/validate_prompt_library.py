#!/usr/bin/env python3
"""Verify bundled prompt snapshots against their recorded Git blob SHAs."""
from hashlib import sha1
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
manifest = (ROOT / "prompts/PROMPT_LIBRARY.md").read_text(encoding="utf-8")
entries = re.findall(
    r"^\|\s*`?([a-z0-9_-]+\.html)`?\s*\|\s*`?([^|]+?)`?\s*\|\s*`?([0-9a-f]{40})`?\s*\|",
    manifest,
    re.MULTILINE,
)
    r"^\|\s*`?([a-z0-9_-]+\.html)`?\s*\|\s*`?([^|]+?)`?\s*\|\s*`?([0-9a-f]{40})`?\s*\|",
    manifest,
    re.MULTILINE,
)
errors = []
if len(entries) != 4:
    errors.append(f"Expected four prompt entries; found {len(entries)}")
for filename, _source, expected in entries:
    path = ROOT / "prompts" / filename
    if not path.is_file():
        errors.append(f"Missing bundled prompt: {filename}")
        continue
    data = path.read_bytes()
    actual = sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()
    if actual != expected:
        errors.append(f"{filename}: expected {expected}, got {actual}")
    else:
        print(f"PASS: {filename} ({actual})")
if errors:
    print("FAIL")
    for error in errors:
        print("-", error)
    raise SystemExit(1)
print("PASS: four prompt snapshots match upstream Git blob SHAs.")
