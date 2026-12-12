#!/usr/bin/env python3
"""Install the bundled Caladea theme and regenerate the authoring templates.

Run from the repository root after cloning or pulling this Skills branch:
    python3 curriculumpress-studio/scripts/install_theme_bundle.py

The verified archive contains reusable theme source, tokens, references, builders,
fixtures and tests. It does not contain generated Office/PDF template binaries;
those are reproducibly created by create_templates.py. Caladea and LibreOffice
must be installed in the user's runtime. Font binaries are never bundled.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / "theme" / "distribution" / "2026-12-09-v2.2.0"
EXPECTED_SHA256 = "2afc9d6f8c8321d7cc5e7e0c145748549d295373e69d5012917046e0d3f1ff75"


def read_bundle() -> bytes:
    part_files = sorted(PARTS.glob("part-*.b64"))
    if len(part_files) != 8:
        raise RuntimeError(f"Expected eight bundle parts in {PARTS}; found {len(part_files)}")
    encoded = "".join(path.read_text(encoding="ascii").strip() for path in part_files)
    payload = base64.b64decode(encoded, validate=True)
    actual = hashlib.sha256(payload).hexdigest()
    if actual != EXPECTED_SHA256:
        raise RuntimeError(f"Theme bundle checksum mismatch: expected {EXPECTED_SHA256}, got {actual}")
    return payload


def safe_extract(payload: bytes) -> list[Path]:
    written: list[Path] = []
    root = ROOT.resolve()
    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:xz") as archive:
        for member in archive.getmembers():
            if not (member.isfile() or member.isdir()):
                raise RuntimeError(f"Unsupported archive member type: {member.name}")
            destination = (ROOT / member.name).resolve()
            if destination != root and root not in destination.parents:
                raise RuntimeError(f"Refusing archive path outside Studio root: {member.name}")
            if member.isdir():
                destination.mkdir(parents=True, exist_ok=True)
                continue
            source = archive.extractfile(member)
            if source is None:
                raise RuntimeError(f"Could not read archive member: {member.name}")
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(source.read())
            written.append(destination)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-template-generation", action="store_true", help="Install source only.")
    parser.add_argument("--skip-tests", action="store_true", help="Skip the XML regression test.")
    args = parser.parse_args()

    payload = read_bundle()
    written = safe_extract(payload)
    print(f"Installed {len(written)} theme source/test files from the verified v2.2.0 bundle.")

    if not args.skip_template_generation:
        generator = ROOT / "theme" / "scripts" / "create_templates.py"
        subprocess.run([sys.executable, str(generator)], cwd=ROOT, check=True)
        print("Regenerated learner/teacher authoring masters and available companion formats.")

    if not args.skip_tests:
        test = ROOT / "theme" / "tests" / "test_theme_xml.py"
        subprocess.run([sys.executable, str(test)], cwd=ROOT, check=True)

    print("Next run the Studio and Reviewer package validators and prompt SHA check.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
