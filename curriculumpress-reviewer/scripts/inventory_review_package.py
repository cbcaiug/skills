#!/usr/bin/env python3
"""Inventory a review folder or ZIP without modifying it.

Usage:
  python3 inventory_review_package.py /path/to/package
  python3 inventory_review_package.py /path/to/package.zip --output inventory.md

Uses only the Python standard library. It lists document and image assets, checks
ZIP integrity (including DOCX/XLSX/ODT/EPUB containers), and optionally calls
pdfinfo when available. It does not claim to inspect document content or images.
"""
from __future__ import annotations
import argparse
import shutil
import subprocess
import zipfile
from pathlib import Path
from datetime import datetime

INVENTORY_REPORTS = {"SKILL_FOLDER_INVENTORY.md", "ZIP_INVENTORY.md"}

EXT_GROUPS = {
    "PDF": {".pdf"},
    "Word": {".docx", ".doc", ".docm", ".dotx", ".dotm"},
    "LibreOffice": {".odt", ".ott", ".ods", ".odp"},
    "Text/structured": {".md", ".txt", ".json", ".csv", ".xml", ".html", ".htm"},
    "Spreadsheets": {".xlsx", ".xls", ".xlsm", ".ods"},
    "Images": {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".gif", ".svg"},
    "Media": {".mp4", ".mov", ".mp3", ".wav", ".webm"},
}


def fmt_size(n: int) -> str:
    units = ["B", "KB", "MB", "GB"]
    value = float(n)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{n} B"


def check_zip(path: Path) -> str:
    try:
        with zipfile.ZipFile(path) as zf:
            bad = zf.testzip()
            return "OK" if bad is None else f"CORRUPT member: {bad}"
    except zipfile.BadZipFile:
        return "Not a ZIP container / not applicable"
    except Exception as exc:
        return f"CHECK ERROR: {exc}"


def pdf_info(path: Path) -> str:
    exe = shutil.which("pdfinfo")
    if not exe:
        return "pdfinfo unavailable; metadata not checked"
    try:
        result = subprocess.run([exe, str(path)], capture_output=True, text=True, timeout=15, check=False)
        if result.returncode != 0:
            return "pdfinfo failed: " + (result.stderr.strip() or "unknown error")
        wanted = []
        for line in result.stdout.splitlines():
            if any(line.startswith(k + ":") for k in ("Pages", "Page size", "File size", "PDF version", "Producer", "Creator")):
                wanted.append(line.strip())
        return "; ".join(wanted) if wanted else "Metadata returned, but selected fields absent"
    except Exception as exc:
        return f"pdfinfo check error: {exc}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", type=Path)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    target = args.target.expanduser().resolve()
    if not target.exists():
        ap.error(f"Target does not exist: {target}")

    records = []
    if target.is_dir():
        files = sorted(p for p in target.rglob("*") if p.is_file() and p.name not in INVENTORY_REPORTS)
        base = target
        source_kind = "Directory"
    elif target.suffix.lower() == ".zip":
        source_kind = "ZIP archive"
        files = []
        try:
            with zipfile.ZipFile(target) as zf:
                bad = zf.testzip()
                zip_status = "OK" if bad is None else f"CORRUPT: {bad}"
                for info in zf.infolist():
                    if not info.is_dir() and Path(info.filename).name not in INVENTORY_REPORTS:
                        records.append((info.filename, info.file_size, Path(info.filename).suffix.lower(), zip_status, ""))
        except Exception as exc:
            ap.error(f"Cannot inspect ZIP: {exc}")
        base = None
    else:
        files = [target]
        base = target.parent
        source_kind = "Single file"

    for p in files:
        rel = str(p.relative_to(base)) if base and p != target else p.name
        records.append((rel, p.stat().st_size, p.suffix.lower(), check_zip(p), pdf_info(p) if p.suffix.lower() == ".pdf" else ""))

    lines = [
        "# Review Package Inventory",
        "",
        f"- Target: `{target}`",
        f"- Type: {source_kind}",
        f"- Generated: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Files inventoried: {len(records)}",
        "",
        "| File | Size | Type group | Container integrity | PDF metadata (if available) |",
        "|---|---:|---|---|---|",
    ]
    for name, size, ext, integrity, meta in records:
        group = next((g for g, exts in EXT_GROUPS.items() if ext in exts), "Other")
        clean = lambda s: str(s).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| `{clean(name)}` | {fmt_size(size)} | {group} | {clean(integrity)} | {clean(meta)} |")
    lines += ["", "> Inventory report files are excluded from the manifest to avoid self-referential entries. This inventory checks file presence and container integrity only. It does not read document content, inspect figures, verify scientific claims, assess rights or visually review pages.", ""]
    output = "\n".join(lines)
    if args.output:
        out = args.output.expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(output, encoding="utf-8")
        print(f"Wrote {out}")
    else:
        print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
