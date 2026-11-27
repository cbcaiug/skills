#!/usr/bin/env python3
"""Smoke test for the offline URL extractor. No network requests are made."""
from __future__ import annotations
import csv
import io
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "extract_url_inventory.py"


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        package = base / "sample"
        package.mkdir()
        (package / "notes.md").write_text(
            "Read [the quiz](https://example.org/quiz) and https://example.org/article.",
            encoding="utf-8",
        )
        (package / "repeat.txt").write_text(
            "The same quiz is also assigned here: https://example.org/quiz",
            encoding="utf-8",
        )
        (package / "resource.html").write_text(
            '<a href="https://example.org/page">resource</a><iframe src="https://video.example.org/embed/1"></iframe>',
            encoding="utf-8",
        )
        # Minimal DOCX-like OOXML package with a hidden external hyperlink target.
        docx = io.BytesIO()
        with zipfile.ZipFile(docx, "w") as z:
            z.writestr("word/document.xml", '<w:document xmlns:w="w" xmlns:r="r"><w:body><w:p><w:hyperlink r:id="rId1"><w:r><w:t>Open learning activity</w:t></w:r></w:hyperlink></w:p></w:body></w:document>')
            z.writestr("word/_rels/document.xml.rels", '<Relationships><Relationship Id="rId1" Target="https://example.org/hidden" TargetMode="External"/></Relationships>')
        (package / "sample.docx").write_bytes(docx.getvalue())

        # PDF text URL and annotation, when pypdf is available.
        pdf_created = False
        try:
            from pypdf import PdfWriter
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            writer.add_uri(0, "https://example.org/pdf-link", (10, 10, 100, 30))
            pdf_mem = io.BytesIO()
            writer.write(pdf_mem)
            # This page has no text, but the annotation should still be extracted.
            (package / "sample.pdf").write_bytes(pdf_mem.getvalue())
            pdf_created = True
        except Exception:
            pass

        archive = base / "sample-review.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
            for p in package.rglob("*"):
                if p.is_file():
                    z.write(p, p.relative_to(package).as_posix())

        def extract(target: Path, out: Path) -> list[dict]:
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), str(target), "--output", str(out)],
                capture_output=True, text=True, check=False,
            )
            if proc.returncode != 0:
                print(proc.stdout)
                print(proc.stderr, file=sys.stderr)
                raise RuntimeError(f"Extraction failed for {target}")
            with out.open(encoding="utf-8-sig", newline="") as f:
                return list(csv.DictReader(f))

        rows = extract(archive, base / "url-register-from-zip.csv")
        folder_rows = extract(package, base / "url-register-from-folder.csv")
        urls = {r["Original_URL"] for r in rows}
        expected = {
            "https://example.org/quiz", "https://example.org/article",
            "https://example.org/page", "https://video.example.org/embed/1",
            "https://example.org/hidden",
        }
        if pdf_created:
            expected.add("https://example.org/pdf-link")
        if not expected.issubset(urls):
            print("Missing expected URLs:", sorted(expected - urls), file=sys.stderr)
            print("Found:", sorted(urls), file=sys.stderr)
            return 1
        if not all(r["Occurrence_ID"] and r["URL_ID"] for r in rows):
            print("Missing stable occurrence/resource IDs", file=sys.stderr)
            return 1
        repeated = [r for r in rows if r["Original_URL"] == "https://example.org/quiz"]
        if len(repeated) != 2 or len({r["URL_ID"] for r in repeated}) != 1 or len({r["Occurrence_ID"] for r in repeated}) != 2:
            print("Repeated URL occurrences were not mapped to one resource ID and separate occurrence IDs", file=sys.stderr)
            return 1
        if {r["Original_URL"] for r in folder_rows} != urls:
            print("Folder and ZIP extraction results differ", file=sys.stderr)
            return 1
        print(f"PASS: extracted {len(rows)} URL occurrences from ZIP and folder test packages")
        if pdf_created:
            print("PASS: extracted PDF hyperlink annotation using pypdf")
        else:
            print("NOTE: pypdf unavailable; PDF annotation test was skipped")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
