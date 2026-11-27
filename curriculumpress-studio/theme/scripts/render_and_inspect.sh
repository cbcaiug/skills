#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 2 ]]; then echo "Usage: $0 input.docx output_dir"; exit 2; fi
INPUT="$(realpath "$1")"; OUT="$2"; mkdir -p "$OUT"

if command -v libreoffice >/dev/null 2>&1; then
  LO=(libreoffice)
elif command -v soffice >/dev/null 2>&1; then
  LO=(soffice)
elif flatpak info org.libreoffice.LibreOffice >/dev/null 2>&1; then
  LO=(flatpak run org.libreoffice.LibreOffice)
else
  echo "ERROR: LibreOffice is required for the approved DOCX -> PDF pipeline." >&2
  echo "Do not substitute ReportLab or another improvised PDF renderer." >&2
  exit 3
fi

PROFILE="file:///tmp/biopress_render_$(date +%s)_$$"
"${LO[@]}" -env:UserInstallation="$PROFILE" --headless --convert-to pdf --outdir "$OUT" "$INPUT"
PDF="$OUT/$(basename "${INPUT%.*}").pdf"
if command -v pdftoppm >/dev/null 2>&1; then
  mkdir -p "$OUT/pages"
  pdftoppm -png -r 130 "$PDF" "$OUT/pages/page"
else
  echo "pdftoppm not installed; PDF created but PNG rendering skipped."
fi
