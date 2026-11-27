#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 2 ]]; then echo "Usage: $0 input.docx output_dir"; exit 2; fi
INPUT="$(realpath "$1")"; OUT="$2"; mkdir -p "$OUT"

# Resolve LibreOffice: native command first, then Flatpak (KDE Neon user install).
if command -v libreoffice >/dev/null 2>&1; then
  LO=(libreoffice)
elif command -v soffice >/dev/null 2>&1; then
  LO=(soffice)
elif flatpak info org.libreoffice.LibreOffice >/dev/null 2>&1; then
  LO=(flatpak run org.libreoffice.LibreOffice)
else
  echo "ERROR: LibreOffice is required for the approved DOCX -> PDF pipeline." >&2
  echo "Install it (native or 'flatpak install flathub org.libreoffice.LibreOffice') and retry." >&2
  echo "Do not substitute ReportLab or another improvised PDF renderer." >&2
  exit 3
fi

PROFILE="file:///tmp/biopress_lo_$(date +%s)_$$"
"${LO[@]}" -env:UserInstallation="$PROFILE" --headless --convert-to pdf --outdir "$OUT" "$INPUT"
"${LO[@]}" -env:UserInstallation="${PROFILE}_odt" --headless --convert-to odt --outdir "$OUT" "$INPUT"
ODT="$OUT/$(basename "${INPUT%.*}").odt"
if [[ -f "$ODT" ]]; then
  "${LO[@]}" -env:UserInstallation="${PROFILE}_ott" --headless --convert-to ott --outdir "$OUT" "$ODT"
fi
echo "Exports written to: $OUT"
echo "Note: verify every rendered page before publication."
