#!/usr/bin/env python3
"""Check frames before showing the user.
  python frame_check.py /tmp/render-<name>/stills/00.jpg          # frame at t=0 must NOT be blank (it becomes the thumbnail)
  python frame_check.py a.jpg b.jpg --safe 4x5                      # also warn if lots of ink sits outside the safe box
Blank = almost every pixel is the background colour. Exit code 1 if any frame is blank.
"""
import argparse, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import platforms as pf

ap = argparse.ArgumentParser()
ap.add_argument('images', nargs='+')
ap.add_argument('--safe', help='preset to test the safe box against, e.g. 4x5')
ap.add_argument('--min-ink', type=float, default=.01, help='fraction of non-background pixels needed (default 1%%)')
a = ap.parse_args()
bad = 0
for f in a.images:
    im = np.array(Image.open(f).convert('RGB')).astype(int)
    h, w, _ = im.shape
    vals, counts = np.unique(im.reshape(-1, 3) // 8, axis=0, return_counts=True)
    bg = vals[counts.argmax()] * 8
    ink = (np.abs(im - bg).sum(axis=2) > 40)
    frac = ink.mean()
    msg = '%s: %.1f%% non-background' % (os.path.basename(f), frac * 100)
    if frac < a.min_ink:
        msg += '  BLANK: put the headline/brand on screen at t=0 (tl.still)'; bad = 1
    if a.safe:
        x0, y0, x1, y1 = pf.safe_box(a.safe)
        sx, sy = w / pf.PRESETS[a.safe]['w'], h / pf.PRESETS[a.safe]['h']
        m = ink.copy()
        m[int(y0 * sy):int(y1 * sy), int(x0 * sx):int(x1 * sx)] = False
        out = m.sum() / max(ink.sum(), 1)
        if out > .25:
            msg += '  %.0f%% of the content is outside the %s safe box' % (out * 100, a.safe)
    print(msg)
sys.exit(bad)
