#!/usr/bin/env python3
"""Generate a print-ready QR code for a verified multimedia URL.

Optional dependency: pip install 'qrcode[pil]'
Usage: python3 generate_qr.py --url 'https://example.org/resource' --output video-9-2-1.png
"""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--url", required=True, help="Verified HTTPS resource URL")
parser.add_argument("--output", required=True)
parser.add_argument("--box-size", type=int, default=10)
parser.add_argument("--border", type=int, default=4)
args = parser.parse_args()
if not args.url.startswith("https://"):
    raise SystemExit("Use a verified HTTPS URL. Do not generate a QR code for an unverified resource.")
try:
    import qrcode
except ImportError as exc:
    raise SystemExit("Missing optional dependency. Install with: python3 -m pip install 'qrcode[pil]'") from exc

qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=args.box_size, border=args.border)
qr.add_data(args.url)
qr.make(fit=True)
image = qr.make_image(fill_color="#263238", back_color="white")
out = Path(args.output)
out.parent.mkdir(parents=True, exist_ok=True)
image.save(out)
print(f"Created QR code: {out}")
