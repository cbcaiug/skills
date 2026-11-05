"""Worked example (9:16 layout): a table that fills itself from one typed value, in 5 scenes.
Pattern to reuse for any 'input -> computed cells' demo. Includes an accuracy guard (assert) so the numbers shown are consistent.
  python spreadsheet_fill_ad.py out.svg [logo.png] [speed]
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import timeline as tl

D = 40
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cai-ad.svg'
LOGO = sys.argv[2] if len(sys.argv) > 2 else None      # PNG with transparent background
SPEED = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
tl.init(D, speed=SPEED)
BG, CARD, LINE = '#0f0c08', '#1d1812', '#3a2f1f'
ACC, CREAM, MUTED, GREEN = '#f5a623', '#efe3cf', '#a8997f', '#7bd88f'
DARK = '#14100b'
HEAD, BODY = "'Roboto'", "'Roboto'"

css = tl.base_css(HEAD, BODY) + tl.scene_css([
    ('sc1', 0, 6.2), ('sc2', 6.5, 12.0), ('sc3', 12.3, 27.0), ('sc4', 27.3, 33.0), ('sc5', 33.3, 39.7)])
css += ".m{font-family:'Roboto Mono','Roboto',monospace;font-weight:700}\n"
font_import = "@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@500;700;900&display=swap');\n"
T, g = tl.T, tl.g

# stand-in logo mark (three swirl arcs in the Ugandan flag colours)
import base64
B64 = base64.b64encode(open(LOGO, 'rb').read()).decode() if LOGO else ''
defs = ('<defs><image id="logo" href="data:image/png;base64,%s" x="-55" y="-55" width="110" height="110"/></defs>' % B64) if LOGO else '<defs><circle id="logo" r="40" fill="#f5a623"/></defs>'

def tile(x, y, s, delay):
    k = s / 110
    return g('pop', delay, '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#fff"/>' % (x, y, s, s, s * .2)
             + '<use href="#logo" transform="translate(%s %s) scale(%s)"/>' % (x + s / 2, y + s / 2, k * .86), 'tb')

def memphis(delay0):
    return (g('pop', delay0, '<circle cx="470" cy="70" r="26" fill="none" stroke="%s" stroke-width="5"/>' % ACC, 'tb')
            + g('pop', delay0 + .15, '<path d="M30 880 q15 -22 30 0 t30 0 t30 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % CREAM, 'tb')
            + g('pop', delay0 + .3, '<polygon points="480,870 505,915 455,915" fill="%s" opacity=".9"/>' % ACC, 'tb')
            + g('pop', delay0 + .45, ''.join('<circle cx="%s" cy="%s" r="4" fill="%s"/>' % (60 + i * 18, 60 + (i % 2) * 14, MUTED) for i in range(4)), 'tb'))

# ---------- Scene 1: problem (0 - 6.2)
papers = ''
for i in range(5):
    papers += g('pop', 2.2 + i * .35,
                '<g transform="rotate(%s 160 %s)"><rect x="60" y="%s" width="200" height="30" rx="4" fill="#fff" stroke="%s" stroke-width="2"/>'
                '<rect x="76" y="%s" width="90" height="5" rx="2" fill="%s"/></g>' % ((-3, 2, -2, 3, -1)[i], 800 - i * 32, 790 - i * 32, LINE, 800 - i * 32, ACC), 'tb')
backdrop = (g('pop', 1.0, '<circle cx="380" cy="690" r="150" fill="#2a9d9a"/>', 'tb')
            + g('pop', 1.2, '<path d="M240 690 a140 140 0 0 1 80 -126 l40 126z" fill="#f9c80e" opacity=".9"/>', 'tb'))
teacher = g('pop', 1.4,
    '<rect x="330" y="760" width="100" height="62" fill="#3b4cca"/>'
    + '<rect x="320" y="650" width="120" height="130" rx="46" fill="%s"/>' % ACC
    + '<path d="M352 650 l28 30 l28 -30z" fill="#fff"/>'
    + '<circle cx="380" cy="610" r="44" fill="#8a5a3c"/>'
    + '<path d="M334 606 a46 46 0 0 1 92 0 q-14 -26 -46 -26 q-32 0 -46 26z" fill="#1a1a1a"/>'
    + '<circle cx="364" cy="614" r="4" fill="#111"/><circle cx="396" cy="614" r="4" fill="#111"/>'
    + '<path d="M366 636 q14 -12 28 0" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>'
    + '<path d="M326 700 q-40 -60 12 -90 M434 700 q40 -60 -12 -90" fill="none" stroke="#8a5a3c" stroke-width="16" stroke-linecap="round"/>'
    + '<path d="M440 560 q12 18 0 26 q-12 -8 0 -26z" fill="#6ec3f0"/>', 'tb')
s1 = (memphis(.2)
      + tl.still(T(40, 150, 46, '100+ learners.', CREAM, 900, head=True))   # visible at t=0 = thumbnail
      + g('up', 1.4, T(40, 205, 46, '5 levels each.', CREAM, 900, head=True))
      + g('up', 2.8, T(40, 290, 38, "That's 500+ scores", ACC, 900, head=True))
      + g('up', 3.6, T(40, 336, 38, 'to record by hand.', CREAM, 700))
      + backdrop + papers + teacher
      + '<rect x="30" y="822" width="480" height="10" rx="5" fill="%s"/>' % LINE)

# ---------- Scene 2: one test, one %  (6.5 - 12.0)
s2 = (g('up', 6.8, T(40, 150, 44, 'Mark one test', CREAM, 900, head=True))
      + g('up', 7.8, T(40, 204, 44, 'out of 100%.', ACC, 900, head=True))
      + g('pop', 8.3, '<g transform="rotate(-2 270 380)"><rect x="90" y="270" width="360" height="220" rx="18" fill="#fff"/>'
          + T(120, 318, 20, 'CAI TEST', '#7a6a50', 700, ls=3)
          + T(120, 440, 112, '78%', '#14100b', 900, head=True)
          + '<rect x="380" y="300" width="42" height="42" rx="21" fill="none" stroke="%s" stroke-width="5"/></g>' % '#d7263d', 'tb')
      + g('up', 9.2, '<path d="M270 520 v50 m-16 -16 l16 18 l16 -18" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' % ACC)
      + tile(60, 610, 100, 9.6)
      + g('up', 9.9, T(185, 655, 34, 'CAI Score Manager', ACC, 900, head=True))
      + g('up', 10.1, T(185, 692, 22, 'fills every level for you', CREAM, 500))
      + g('up', 10.6, T(40, 820, 30, "No marking level by level.", CREAM, 700)))

# ---------- Scene 3: the spreadsheet (12.3 - 27.0)
TX, TY = 20, 236
cols = {'name': (30, 92), 'pct': (122, 68), 'L': [190 + i * 54 for i in range(5)], 'tot': (460, 50)}
LW = 54
HY, MY, R0, RH = 250, 296, 342, 80
maxes = [15, 15, 15, 10, 10]; TOTMAX = 65
rows = [  # name, pct, levels
    ('Olivia', 92, [14, 14, 14, 9, 9]),
    ('Liam', 71, [11, 10, 11, 7, 7]),
    ('Ava', 45, [7, 6, 7, 4, 5]),
]
for n, p, lv in rows:   # accuracy guard: levels add to total, total converts back to the typed %
    tot = sum(lv)
    assert tot == round(p * TOTMAX / 100), (n, tot)
    assert round(tot / TOTMAX * 100) == p, n
    assert all(1 <= a <= m for a, m in zip(lv, maxes)), n

def lab(x, y, w, txt, size=13, fill=MUTED):
    return T(x + w / 2, y, size, txt, fill, 700, anchor='middle')

sk = '<rect x="%s" y="%s" width="500" height="364" rx="18" fill="%s" stroke="%s" stroke-width="2"/>' % (TX, TY, CARD, LINE)
sk += lab(30, HY + 30, 92, 'LEARNER') + lab(122, HY + 30, 68, '%CAI')
for i in range(5):
    sk += lab(cols['L'][i], HY + 30, LW, 'LEVEL %d' % (i + 1), 11)
sk += lab(460, HY + 30, 50, 'TOTAL', 12)
sk += '<rect x="26" y="%s" width="488" height="42" rx="8" fill="#6a4a10"/>' % (MY + 2)
sk += T(36, MY + 31, 16, 'MAX', '#ffd27a', 800)
sk += lab(122, MY + 31, 68, '100', 18, '#ffd27a')
for i, m in enumerate(maxes):
    sk += lab(cols['L'][i], MY + 31, LW, str(m), 20, '#ffd27a')
sk += lab(460, MY + 31, 50, str(TOTMAX), 20, '#ffd27a')
for r in range(3):
    sk += '<rect x="26" y="%s" width="488" height="%s" rx="8" fill="none" stroke="%s" stroke-width="1.5"/>' % (R0 + r * RH + 4, RH - 8, LINE)

def cell(x, y, w, txt, fill, tc, size=22, delay=0, h=None):
    h = h or RH - 24
    return g('pop', delay, '<rect x="%s" y="%s" width="%s" height="%s" rx="8" fill="%s"/>' % (x + 3, y, w - 6, h, fill)
             + T(x + w / 2, y + h / 2 + size * .36, size, txt, tc, 800, anchor='middle'), 'tb')

anim = ''
starts = [13.4, 18.0, 21.4]
gaps = [(1.4, .35, 3.3, 3.9), (1.0, .3, 2.4, 2.8), (.9, .3, 2.1, 2.5)]
for r, ((nm, p, lv), t0, (lg, st, tt, ck)) in enumerate(zip(rows, starts, gaps)):
    y = R0 + r * RH + 12
    anim += g('up', t0, T(36, y + 34, 21, nm, CREAM, 700))
    anim += cell(122, y, 68, '%d%%' % p, ACC, DARK, 21, t0 + (.5 if r == 0 else .4))
    for i, v in enumerate(lv):
        anim += cell(cols['L'][i], y, LW, str(v), '#3d2e12', '#ffd27a', 22, t0 + lg + i * st)
    tot = sum(lv)
    anim += cell(460, y, 50, str(tot), '#264a31', GREEN, 22, t0 + tt)
    anim += g('up', t0 + ck, T(485, y + 62, 13, '= %d%%' % p, GREEN, 700, anchor='middle'))

s3 = (g('up', 12.5, T(30, 120, 40, 'Type the %CAI.', CREAM, 900, head=True))
      + g('up', 14.6, T(30, 172, 40, 'Levels fill themselves.', ACC, 900, head=True))
      + g('up', 12.6, sk)
      + anim
      + g('up', 24.6, T(30, 690, 34, 'Level scores add back', CREAM, 900, head=True))
      + g('up', 25.0, T(30, 734, 34, 'to your exact %CAI.', ACC, 900, head=True))
      + g('pop', 25.5, '<rect x="30" y="772" width="300" height="64" rx="32" fill="#264a31"/>'
          + T(180, 814, 30, '60 ÷ 65 = 92%', GREEN, 800, anchor='middle'), 'tb'))

# ---------- Scene 4: fits every subject (27.3 - 33.0)
chips = [('Any total score', 'Each level has its own max'),
         ('Your level names', 'and indicators, your way'),
         ('No zero scores', 'Every cell stays plausible'),
         ('Same %, different breakdowns', 'Distinct for each learner')]
s4 = g('up', 27.6, T(40, 130, 44, 'Fits every subject.', CREAM, 900, head=True))
for i, (a, b) in enumerate(chips):
    y = 200 + i * 130
    rot = (-1.2, 1.0, -0.8, 1.2)[i]
    s4 += g('pop', 28.2 + i * .9,
            '<g transform="rotate(%s 270 %s)"><rect x="40" y="%s" width="460" height="104" rx="16" fill="%s" stroke="%s" stroke-width="2"/>'
            '<rect x="40" y="%s" width="10" height="104" rx="5" fill="%s"/>' % (rot, y + 52, y, CARD, LINE, y, ACC)
            + T(72, y + 46, 27, a, CREAM, 900, head=True) + T(72, y + 80, 20, b, MUTED, 500) + '</g>', 'tb')

# ---------- Scene 5: CTA (33.3 - 39.7)
s5 = (memphis(33.4)
      + tile(70, 200, 120, 33.6)
      + g('up', 34.0, T(70, 350, 58, 'CAI Score', ACC, 900, head=True))
      + g('up', 34.2, T(70, 410, 58, 'Manager', CREAM, 900, head=True))
      + g('up', 35.0, T(70, 490, 30, 'Type one %CAI.', CREAM, 700))
      + g('up', 35.5, T(70, 532, 30, "Get every level's score.", CREAM, 700))
      + g('pop', 36.2, '<rect x="70" y="600" width="400" height="76" rx="38" fill="%s"/>' % ACC
          + T(270, 648, 27, 'cai-manager.vercel.app', DARK, 900, anchor='middle'), 'tb')
      + tl.pulse_ring(70, 600, 400, 76, 38, ACC, 37.0)
      + g('up', 37.2, T(70, 740, 22, 'From The CBC AI Tool', MUTED, 500)))

body = ('<rect width="540" height="960" fill="%s"/>%s%s%s%s%s%s%s' % (
    BG, defs, tl.scene('sc1', s1), tl.scene('sc2', s2), tl.scene('sc3', s3), tl.scene('sc4', s4), tl.scene('sc5', s5),
    tl.progress_bar(0, 956, 540, ACC)))
open(OUT, 'w', encoding='utf-8').write(
    tl.svg_doc('CAI Score Manager advert', 'Teacher enters a %CAI and every level score fills automatically.', css, body, font_import=font_import))
print('wrote', OUT, '| real loop length', round(tl.D, 3), 's')
