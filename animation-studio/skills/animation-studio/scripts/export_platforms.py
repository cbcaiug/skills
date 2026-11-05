#!/usr/bin/env python3
"""Render one approved design to several platform sizes (ONLY after the user approved the demo).

  python export_platforms.py --duration 53.3 --out-dir /mnt/user-data/outputs --name cai-ad \
      --size 4x5=ad_4x5.svg --size 9x16=ad_9x16.svg [--fonts ...] [--no-gif] [--audio mix.mp3]
  python export_platforms.py --list                       (platform table)
  python export_platforms.py --stills-only --duration 40 --size 4x5=ad_4x5.svg ...   (checks, no video)

Each --size is RATIO=FILE: build a separate layout for each ratio (do not stretch one layout).
Outputs <name>-<ratio>.mp4 and .gif. --duration is the real loop length (tl.D after speed scaling).
"""
import argparse, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import platforms as pf

ap = argparse.ArgumentParser()
ap.add_argument('--size', action='append', default=[], help='RATIO=FILE, e.g. 4x5=ad45.svg')
ap.add_argument('--duration', type=float)
ap.add_argument('--out-dir', default='/mnt/user-data/outputs')
ap.add_argument('--name', default='ad')
ap.add_argument('--fonts')
ap.add_argument('--audio')
ap.add_argument('--no-gif', action='store_true')
ap.add_argument('--stills-only', action='store_true')
ap.add_argument('--list', action='store_true')
a = ap.parse_args()
if a.list:
    os.system('python3 %s/platforms.py' % HERE); sys.exit(0)
if not a.size or not a.duration:
    sys.exit('need --duration and at least one --size RATIO=FILE')
for item in a.size:
    ratio, f = item.split('=', 1)
    if ratio not in pf.PRESETS:
        sys.exit('unknown ratio %s (use %s)' % (ratio, ', '.join(pf.PRESETS)))
    p = pf.PRESETS[ratio]
    out = os.path.join(a.out_dir if not a.stills_only else '/tmp', '%s-%s' % (a.name, ratio))
    cmd = [sys.executable, os.path.join(HERE, 'render_video.py'), f, '--duration', str(a.duration), '--out', out,
           '--width', str(p['w']), '--height', str(p['h']), '--scale', str(p['scale'])]
    if a.fonts: cmd += ['--fonts', a.fonts]
    if a.audio: cmd += ['--audio', a.audio]
    if a.no_gif: cmd += ['--no-gif']
    if a.stills_only: cmd += ['--stills-only']
    print('==', ratio, '->', out, flush=True)
    subprocess.run(cmd, check=True)
