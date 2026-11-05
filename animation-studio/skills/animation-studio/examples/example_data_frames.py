#!/usr/bin/env python3
"""Python-frames method: data-driven motion (bars growing) -> PNG frames -> ffmpeg MP4 (and optional GIF).
Use when the animation is driven by numbers rather than layout. Output size = platform preset.
  python example_data_frames.py out_base [ratio=4x5]     -> out_base.mp4
No approval gate is skipped: show a contact sheet / a few frames first, render the full video after approval.
"""
import os, subprocess, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import platforms as pf

base = sys.argv[1] if len(sys.argv) > 1 else '/tmp/example-bars'
ratio = sys.argv[2] if len(sys.argv) > 2 else '4x5'
ow, oh = pf.out_size(ratio)
fps, secs = 30, 3
labels, vals = ['Term 1', 'Term 2', 'Term 3'], [48, 63, 81]      # placeholder numbers: use the user's real data
os.makedirs(base + '_frames', exist_ok=True)
for i in range(fps * secs):
    t = min(1, i / (fps * 2))                                    # ease over 2 s then hold
    e = 1 - (1 - t) ** 3
    fig = plt.figure(figsize=(ow / 200, oh / 200), dpi=200, facecolor='#0f0c08')
    ax = fig.add_axes([.12, .15, .76, .6], facecolor='#0f0c08')
    ax.bar(labels, [v * e for v in vals], color='#f5a623')
    ax.set_ylim(0, 100)
    ax.tick_params(colors='#efe3cf', labelsize=14)
    for s in ax.spines.values(): s.set_color('#3a2f1f')
    fig.text(.08, .88, 'Average CAI score', color='#efe3cf', fontsize=24, fontweight='bold')
    fig.savefig('%s_frames/%04d.png' % (base, i)); plt.close(fig)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', base + '_frames/%04d.png',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', base + '.mp4'], check=True)
print('wrote', base + '.mp4', '%dx%d' % (ow, oh))
