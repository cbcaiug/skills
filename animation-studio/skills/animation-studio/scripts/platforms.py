#!/usr/bin/env python3
"""Canvas presets and platform recommendations. Starting values: verify current platform specs when the user
needs exact limits (they change). Design units are CSS px of the SVG/HTML page; output = design * scale.

  import platforms as pf
  pf.PRESETS['4x5']            -> design size, scale, output size, safe margins
  pf.safe_box('4x5')           -> (x0, y0, x1, y1) in design units: keep headline/CTA/logo inside this
  python platforms.py          -> print the platform table
"""
PRESETS = {
    #        design w,h   scale  safe margins as fractions of height/width: top, bottom, side
    '9x16': dict(w=540, h=960, scale=2, top=.12, bottom=.18, side=.06),   # 1080x1920
    '4x5':  dict(w=540, h=675, scale=2, top=.08, bottom=.08, side=.06),   # 1080x1350
    '1x1':  dict(w=540, h=540, scale=2, top=.07, bottom=.07, side=.06),   # 1080x1080
    '16x9': dict(w=960, h=540, scale=2, top=.07, bottom=.10, side=.05),   # 1920x1080
}

# platform -> (primary presets, notes). 'verify' items are not confirmed here.
PLATFORMS = {
    'whatsapp-channel': (['4x5', '1x1'], 'Tall 9:16 gets cropped in the channel feed and looks narrow when forwarded to groups (seen in testing). Send MP4, not GIF. Keep files small (about 16 MB; verify).'),
    'whatsapp-group':   (['4x5', '1x1'], 'Same as channel. Keep key content in the central 80%.'),
    'whatsapp-chat':    (['4x5', '1x1'], 'Same as channel.'),
    'whatsapp-status':  (['9x16'], 'Long clips may be split (verify). Keep key content off the top 12% and bottom 18%.'),
    'facebook-feed':    (['4x5', '1x1'], 'Muted autoplay: put key words on screen.'),
    'facebook-reels':   (['9x16'], 'UI overlays top and bottom.'),
    'facebook-stories': (['9x16'], 'UI overlays top and bottom.'),
    'instagram-feed':   (['4x5', '1x1'], ''),
    'instagram-reels':  (['9x16'], 'Keep CTA and captions out of roughly the top 13% and bottom 18%.'),
    'instagram-stories':(['9x16'], 'Same overlay caution.'),
    'tiktok':           (['9x16'], 'Buttons on the right edge, caption at the bottom: use the safe box.'),
    'youtube':          (['16x9'], ''),
    'youtube-shorts':   (['9x16'], ''),
    'x':                (['16x9', '1x1'], 'Muted autoplay: burn in text. Keep it short.'),
    'linkedin':         (['1x1', '4x5', '16x9'], 'Muted autoplay: burn in text.'),
    'telegram':         (['1x1', '4x5'], ''),
    'slack':            ([], 'Use the slack-gif-creator skill (its own size and file limits).'),
    'web':              (['16x9', '1x1', '4x5', '9x16'], 'SVG/HTML loop; any ratio.'),
}


def out_size(preset):
    p = PRESETS[preset]
    return p['w'] * p['scale'], p['h'] * p['scale']


def safe_box(preset):
    p = PRESETS[preset]
    return (p['w'] * p['side'], p['h'] * p['top'], p['w'] * (1 - p['side']), p['h'] * (1 - p['bottom']))


if __name__ == '__main__':
    for k, v in PRESETS.items():
        print(k, 'design %dx%d -> %dx%d' % (v['w'], v['h'], *out_size(k)), 'safe box', tuple(round(x) for x in safe_box(k)))
    print()
    for k, (ps, note) in PLATFORMS.items():
        print('%-18s %-18s %s' % (k, ','.join(ps) or '-', note))
