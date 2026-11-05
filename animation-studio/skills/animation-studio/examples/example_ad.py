#!/usr/bin/env python3
"""Smallest complete example: 12-design-second, two-scene ad for ONE ratio, with a visible first frame,
a safe box and a speed setting.
  python example_ad.py out.svg [ratio=4x5] [speed=1.0]
Then: render_video.py out.svg --duration <printed loop length> --width/--height from platforms.PRESETS
(or export_platforms.py, which does that for you).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import timeline as tl
import platforms as pf

out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/example-ad.svg'
ratio = sys.argv[2] if len(sys.argv) > 2 else '4x5'
speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
P = pf.PRESETS[ratio]
x0, y0, x1, y1 = pf.safe_box(ratio)          # keep text, logo, CTA inside this box
W, H = P['w'], P['h']

tl.init(12, speed=speed)                      # design seconds; tl.D is the real loop length
INK, BG, ACC = '#1d1a16', '#fff7ea', '#d9772b'
css = tl.base_css("'Instrument Sans'", "'Instrument Sans'") + tl.scene_css([('sc1', 0, 5.5), ('sc2', 5.8, 11.5)])

cy = (y0 + y1) / 2                            # reflow vertically from the safe box, not fixed numbers
s1 = (tl.still(tl.T(x0 + 8, cy - 40, 54, 'Hungry?', INK, head=True))      # on screen at t=0 = real thumbnail
      + tl.g('up', 1.5, tl.T(x0 + 8, cy + 20, 34, 'Fresh bread,', ACC))
      + tl.g('up', 2.6, tl.T(x0 + 8, cy + 68, 34, 'every morning.', INK))
      + tl.g('pop', 3.2, '<circle cx="%s" cy="%s" r="60" fill="#e9b872"/>' % (x1 - 80, cy + 10), 'tb'))
s2 = (tl.g('pop', 6.2, '<rect x="%s" y="%s" width="%s" height="68" rx="34" fill="%s"/>' % (x0 + 8, cy - 34, x1 - x0 - 16, ACC)
           + tl.T(W / 2, cy + 9, 24, 'Order today', '#fff', anchor='middle'), 'tb')
      + tl.pulse_ring(x0 + 8, cy - 34, x1 - x0 - 16, 68, 34, ACC, 7.2))
body = '<rect width="%s" height="%s" fill="%s"/>%s%s%s' % (W, H, BG, tl.scene('sc1', s1), tl.scene('sc2', s2),
                                                          tl.progress_bar(0, H - 4, W, ACC))
open(out, 'w', encoding='utf-8').write(tl.svg_doc('Example advert', 'A two-scene sample advert.', css, body, viewbox=ratio))
print('wrote', out, '| ratio', ratio, '| real loop length', round(tl.D, 3), 's')
