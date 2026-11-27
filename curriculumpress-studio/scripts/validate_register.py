#!/usr/bin/env python3
"""Validate BioPress CSV register structure with Python standard library only."""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

SCHEMAS = {
    "prior-learning": {
        "required": ["link_id", "current_lo_id", "source_class", "source_term", "source_topic", "source_lo_id", "exact_source_lo", "relationship_type", "source_title", "verification_status", "author_decision"],
        "nonempty": ["link_id", "current_lo_id"],
    },
    "scope-directives": {
        "required": ["directive_id", "current_topic", "directive_type", "exact_or_source_faithful_text", "source_title", "verification_status", "planned_treatment"],
        "nonempty": ["directive_id", "current_topic", "directive_type"],
    },
    "claims": {
        "required": ["claim_id", "target_lo", "exact_claim", "source_title", "verification_status"],
        "nonempty": ["claim_id", "target_lo", "exact_claim"],
    },
    "figures": {
        "required": ["figure_id", "target_lo", "insertion_point", "draft_caption", "alt_text", "image_type", "scientific_review_status", "rights_review_status"],
        "nonempty": ["figure_id", "target_lo", "insertion_point", "draft_caption", "image_type"],
    },
    "tables": {
        "required": ["table_id", "target_lo", "caption", "insertion_anchor", "purpose", "data_type", "verification_status", "layout_recommendation"],
        "nonempty": ["table_id", "target_lo", "caption"],
    },
    "multimedia": {
        "required": ["resource_id", "target_lo", "title", "url", "platform", "verification_status", "offline_fallback"],
        "nonempty": ["resource_id", "target_lo", "title", "url"],
    },
    "assets": {
        "required": ["figure_id", "uploaded_filename", "file_format", "matched_to_brief", "scientific_review_status", "rights_review_status", "placement_mode"],
        "nonempty": ["figure_id", "uploaded_filename"],
    },
    "section-approvals": {
        "required": ["section_id", "lo_id", "outline_version", "outline_approval_status", "drafting_mode", "section_version", "author_review_status"],
        "nonempty": ["section_id", "lo_id", "outline_version"],
    },
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register_type", choices=sorted(SCHEMAS))
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()

    if not args.csv_file.is_file():
        print(f"ERROR: File not found: {args.csv_file}")
        return 2

    try:
        with args.csv_file.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        print(f"ERROR: Could not read CSV: {exc}")
        return 2

    schema = SCHEMAS[args.register_type]
    missing = [h for h in schema["required"] if h not in headers]
    if missing:
        print("FAIL: Missing required columns: " + ", ".join(missing))
        print("Required columns: " + ", ".join(schema["required"]))
        return 1

    problems = []
    seen_ids = set()
    id_col = schema["nonempty"][0]
    for idx, row in enumerate(rows, start=2):
        for col in schema["nonempty"]:
            if not (row.get(col) or "").strip():
                problems.append(f"row {idx}: empty required field {col}")
        value = (row.get(id_col) or "").strip()
        if value:
            if value in seen_ids:
                problems.append(f"row {idx}: duplicate {id_col} {value!r}")
            seen_ids.add(value)

    print(f"Register type: {args.register_type}")
    print(f"Rows inspected: {len(rows)}")
    print(f"Columns inspected: {len(headers)}")
    for p in problems:
        print("FAIL: " + p)
    if problems:
        print(f"\nValidation failed: {len(problems)} issue(s).")
        return 1
    print("PASS: Required register structure and key identifiers are present.")
    print("NOTE: This does not verify source wording, page locators, scientific truth, author approval or rights clearance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
