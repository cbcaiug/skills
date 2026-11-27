#!/usr/bin/env python3
"""Extract visible and embedded web URLs from a review folder or ZIP.

Usage:
  python3 extract_url_inventory.py /path/to/review-package --output urls.csv
  python3 extract_url_inventory.py /path/to/review-package.zip --output urls.csv

This is an offline discovery helper. It DOES NOT open URLs or verify whether a
resource works, is current, relevant, accurate, accessible or licensed. Those
checks require the reviewer's available browser/web tools and human judgement.

Formats supported on a best-effort basis:
  - DOCX/DOCM/DOTX: visible text, hyperlink relationships and Word field URLs
  - XLSX/XLSM: visible cell text and external hyperlink relationships
  - PPTX/PPTM: slide/notes text and external hyperlink relationships
  - ODT/ODS/ODP: visible text and xlink:href targets
  - PDF: text URLs and hyperlink annotations when pypdf is installed
  - HTML/HTM: href/src/action/embed targets and visible text
  - Markdown, TXT, CSV, JSON, XML and other readable text formats
  - ZIP review packages containing the supported formats above

Legacy binary Office formats, scanned text in images and QR-code destinations
may require separate conversion, visual inspection or QR decoding. Any extraction
limitations must be disclosed in the review report.
"""
from __future__ import annotations

import argparse
import csv
import io
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath
from typing import Iterable
from urllib.parse import urlsplit, urlunsplit
import xml.etree.ElementTree as ET

HEADERS = [
    "URL_ID", "Occurrence_ID", "Source_File", "Location_or_Page",
    "Link_Text_or_Context", "Original_URL", "Extraction_Method",
    "Resource_Type", "Intended_Use_or_Cited_Claim", "Associated_LO_or_Section",
    "Expected_Title_or_Description", "Final_URL_After_Redirect", "Redirect_Notes",
    "Reachability_Status", "HTTP_Status_or_Tool_Result", "Content_Match_Status",
    "Content_Inspection_Method", "Scientific_or_Curricular_Check",
    "Accessibility_Status", "Access_Restrictions", "Date_Checked",
    "Evidence_or_Tool_Result", "Recommended_Action", "Notes",
]
URL_RE = re.compile(r"(?i)(?:https?://|www\.)[^\s<>\"'`]+")
TRAILING = ".,;:!?)]}»’\""
TEXT_EXTS = {
    ".txt", ".md", ".markdown", ".csv", ".tsv", ".json", ".jsonl",
    ".xml", ".html", ".htm", ".xhtml", ".svg", ".yaml", ".yml",
    ".rst", ".tex", ".rtf", ".ini", ".css", ".js", ".mjs", ".ts",
}
OFFICE_ZIP_EXTS = {".docx", ".docm", ".dotx", ".dotm", ".xlsx", ".xlsm", ".xltx", ".pptx", ".pptm", ".potx", ".odt", ".ods", ".odp"}


def clean_url(raw: str) -> str:
    value = raw.strip().rstrip(TRAILING)
    if value.lower().startswith("www."):
        value = "https://" + value
    # Common document punctuation accidentally attached to a URL.
    while value and value[-1] in ".,;:!?":
        value = value[:-1]
    return value


def is_web_url(value: str) -> bool:
    try:
        parts = urlsplit(value)
        return parts.scheme.lower() in {"http", "https"} and bool(parts.netloc)
    except Exception:
        return False


def url_key(value: str) -> str:
    try:
        p = urlsplit(value)
        # Preserve path/query case; lowercase only scheme and host.
        netloc = p.netloc.lower()
        return urlunsplit((p.scheme.lower(), netloc, p.path, p.query, ""))
    except Exception:
        return value


def text_context(text: str, start: int, end: int, radius: int = 75) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    return re.sub(r"\s+", " ", text[left:right]).strip()


def decode_text(data: bytes) -> str:
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def scan_text(text: str, source: str, locator: str, method: str) -> list[dict]:
    out = []
    for match in URL_RE.finditer(text):
        url = clean_url(match.group(0))
        if is_web_url(url):
            out.append({
                "source": source, "locator": locator,
                "label": text_context(text, match.start(), match.end()),
                "url": url, "method": method,
            })
    return out


def xml_text(root: ET.Element) -> str:
    return " ".join(t.strip() for t in root.itertext() if t and t.strip())


def parse_xml(data: bytes):
    try:
        return ET.fromstring(data)
    except Exception:
        return None


def office_zip_links(ext: str, data: bytes, source: str) -> tuple[list[dict], list[str]]:
    found: list[dict] = []
    warnings: list[str] = []
    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
    except Exception as exc:
        return [], [f"{source}: could not read Office/ODF container ({exc})"]

    names = zf.namelist()
    # Visible text plus literal URLs in XML parts.
    for name in names:
        if not name.lower().endswith((".xml", ".rels")):
            continue
        try:
            raw = zf.read(name)
        except Exception:
            continue
        decoded = decode_text(raw)
        # Relationship-part URLs are handled below with their relationship IDs;
        # scanning the raw XML as text as well would create duplicate rows.
        if not name.endswith(".rels"):
            found.extend(scan_text(decoded, source, name, "visible text/XML or field text"))
        root = parse_xml(raw)
        if root is None:
            continue
        # ODF external targets and some office link targets are xlink:href attributes.
        for elem in root.iter():
            for attr, value in elem.attrib.items():
                if not value:
                    continue
                if attr.endswith("}href") or attr.lower() in {"href", "target", "src", "action"}:
                    url = clean_url(value)
                    if is_web_url(url):
                        label = re.sub(r"\s+", " ", xml_text(elem)).strip()
                        found.append({
                            "source": source, "locator": name,
                            "label": label[:500], "url": url,
                            "method": "embedded XML hyperlink/media target",
                        })
        # OOXML .rels relationship targets can contain hyperlinks even when the
        # visible text is not itself a URL.
        if name.endswith(".rels"):
            # Convert e.g. word/_rels/document.xml.rels -> word/document.xml
            rel_path = PurePosixPath(name)
            source_part = str(rel_path.parent.parent / rel_path.name.removesuffix(".rels"))
            source_root = parse_xml(zf.read(source_part)) if source_part in names else None
            for elem in root.iter():
                target = elem.attrib.get("Target", "")
                mode = elem.attrib.get("TargetMode", "")
                url = clean_url(target)
                if mode.lower() == "external" and is_web_url(url):
                    rid = elem.attrib.get("Id", "")
                    label = ""
                    if source_root is not None and rid:
                        for candidate in source_root.iter():
                            if any(attr.endswith("}id") and value == rid for attr, value in candidate.attrib.items()):
                                label = re.sub(r"\s+", " ", xml_text(candidate)).strip()
                                if label:
                                    break
                    found.append({
                        "source": source, "locator": source_part + (f" [{rid}]" if rid else ""),
                        "label": label[:500], "url": url,
                        "method": "embedded OOXML external relationship",
                    })
    zf.close()
    return found, warnings


def pdf_links(data: bytes, source: str) -> tuple[list[dict], list[str]]:
    found: list[dict] = []
    warnings: list[str] = []
    try:
        from pypdf import PdfReader  # type: ignore
        reader = PdfReader(io.BytesIO(data))
        for i, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if not text.strip():
                warnings.append(f"{source}: PDF page {i} yielded no extractable text; visually inspect for scanned URLs/QR codes")
            found.extend(scan_text(text, source, f"PDF page {i}", "PDF visible text"))
            for annot_ref in page.get("/Annots", []) or []:
                try:
                    annot = annot_ref.get_object()
                    action = annot.get("/A")
                    if action:
                        action = action.get_object()
                        uri = str(action.get("/URI", ""))
                        url = clean_url(uri)
                        if is_web_url(url):
                            found.append({
                                "source": source, "locator": f"PDF page {i} hyperlink annotation",
                                "label": "", "url": url,
                                "method": "PDF embedded link annotation",
                            })
                except Exception:
                    continue
        return found, warnings
    except ImportError:
        warnings.append(f"{source}: pypdf unavailable; PDF hyperlink annotations may not have been extracted")
    except Exception as exc:
        warnings.append(f"{source}: PDF parsing was incomplete ({exc})")
    # Best-effort visible-text fallback. Does not discover PDF link annotations.
    try:
        import subprocess, tempfile
        with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
            tmp.write(data)
            tmp.flush()
            proc = subprocess.run(["pdftotext", "-layout", tmp.name, "-"], capture_output=True, text=True, timeout=30)
            if proc.returncode == 0:
                found.extend(scan_text(proc.stdout, source, "PDF extracted text; page locator unavailable", "pdftotext"))
            else:
                warnings.append(f"{source}: pdftotext failed to extract PDF text")
    except FileNotFoundError:
        warnings.append(f"{source}: neither pypdf nor pdftotext was available for PDF URL extraction")
    except Exception as exc:
        warnings.append(f"{source}: PDF text fallback failed ({exc})")
    return found, warnings


def html_links(text: str, source: str, locator: str) -> list[dict]:
    # Exclude tags/attributes from visible-text scanning so href/src URLs are
    # not double-counted as both visible text and embedded destinations.
    visible = re.sub(r"(?is)<(script|style)\b[^>]*>.*?</\1\s*>", " ", text)
    visible = re.sub(r"(?s)<[^>]+>", " ", visible)
    found = scan_text(visible, source, locator, "HTML visible text")
    # Parse common URL-bearing attributes without requiring BeautifulSoup.
    attr_re = re.compile(r"(?is)\b(href|src|action|data|poster|cite)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))")
    for m in attr_re.finditer(text):
        raw = next((g for g in m.groups()[1:] if g is not None), "")
        url = clean_url(raw)
        if is_web_url(url):
            found.append({
                "source": source, "locator": locator,
                "label": text_context(text, m.start(), m.end()), "url": url,
                "method": f"HTML {m.group(1).lower()} attribute",
            })
    return found


def collect_file(name: str, data: bytes) -> tuple[list[dict], list[str]]:
    ext = PurePosixPath(name).suffix.lower()
    if ext == ".pdf":
        return pdf_links(data, name)
    if ext in OFFICE_ZIP_EXTS:
        return office_zip_links(ext, data, name)
    if ext in {".html", ".htm", ".xhtml"}:
        return html_links(decode_text(data), name, "HTML document") , []
    if ext in TEXT_EXTS:
        return scan_text(decode_text(data), name, "text document", "visible/raw text"), []
    if ext in {".doc", ".xls", ".ppt"}:
        return [], [f"{name}: legacy binary Office format not parsed; convert or inspect manually for visible/embedded URLs"]
    if ext in {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".gif", ".bmp"}:
        return [], [f"{name}: image not scanned for QR codes or image-only printed URLs; inspect visually where relevant"]
    return [], []


def iter_inputs(target: Path) -> tuple[Iterable[tuple[str, bytes]], list[str]]:
    warnings: list[str] = []
    if target.is_dir():
        def gen():
            for p in sorted(x for x in target.rglob("*") if x.is_file()):
                try:
                    yield str(p.relative_to(target)), p.read_bytes()
                except Exception as exc:
                    warnings.append(f"{p}: could not read file ({exc})")
        return gen(), warnings
    if target.suffix.lower() == ".zip":
        try:
            zf = zipfile.ZipFile(target)
        except Exception as exc:
            raise ValueError(f"Cannot read ZIP archive: {exc}")
        def zipgen():
            for info in zf.infolist():
                if info.is_dir():
                    continue
                try:
                    yield info.filename, zf.read(info.filename)
                except Exception as exc:
                    warnings.append(f"{info.filename}: could not read ZIP member ({exc})")
            zf.close()
        return zipgen(), warnings
    return [(target.name, target.read_bytes())], warnings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", type=Path, help="Review folder, ZIP archive or single file")
    ap.add_argument("--output", type=Path, required=True, help="CSV output path")
    args = ap.parse_args()
    target = args.target.expanduser().resolve()
    if not target.exists():
        ap.error(f"Target does not exist: {target}")

    try:
        items, warnings = iter_inputs(target)
    except Exception as exc:
        ap.error(str(exc))

    occurrences: list[dict] = []
    for name, data in items:
        rows, file_warnings = collect_file(name, data)
        occurrences.extend(rows)
        warnings.extend(file_warnings)

    # Assign a stable resource ID per normalised URL and a separate ID per
    # occurrence. Exact duplicate URLs remain as separate occurrences so the
    # reviewer can check each contextual use while avoiding duplicate network work.
    resource_ids: dict[str, str] = {}
    for i, row in enumerate(occurrences, start=1):
        key = url_key(row["url"])
        if key not in resource_ids:
            resource_ids[key] = f"URL-{len(resource_ids)+1:04d}"
        row["URL_ID"] = resource_ids[key]
        row["Occurrence_ID"] = f"UO-{i:05d}"

    out = args.output.expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADERS, extrasaction="ignore")
        writer.writeheader()
        for row in occurrences:
            writer.writerow({
                "URL_ID": row.get("URL_ID", ""),
                "Occurrence_ID": row.get("Occurrence_ID", ""),
                "Source_File": row.get("source", ""),
                "Location_or_Page": row.get("locator", ""),
                "Link_Text_or_Context": row.get("label", ""),
                "Original_URL": row.get("url", ""),
                "Extraction_Method": row.get("method", ""),
                "Resource_Type": "To classify",
            })

    unique = len(resource_ids)
    print(f"URL occurrences extracted: {len(occurrences)}")
    print(f"Unique URL destinations: {unique}")
    print(f"CSV written: {out}")
    if warnings:
        print("Extraction limitations / warnings:", file=sys.stderr)
        for warning in warnings:
            print(f"- {warning}", file=sys.stderr)
    print("NOTE: extraction is discovery only; no URL was opened or verified.", file=sys.stderr)
    print("NOTE: inspect QR codes and image-based/scan-only URLs separately.", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
