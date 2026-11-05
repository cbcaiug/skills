#!/usr/bin/env python3
"""Wrap an animated SVG in a mobile-friendly player page (Pause, Replay, Speed 1x/.75x/.5x).

  python make_player.py ad.svg /mnt/user-data/outputs/ad.html --title "My advert" \
      --accent "#C77A2C" --stage-bg "#FAF6EC" --font-link "https://fonts.googleapis.com/css2?family=..."

If the viewer's phone has "reduce motion" on, the page shows the last scene as a still
poster with a Play button (so people who asked for less motion are not surprised). The
standalone SVG always animates. Scene groups must use classes starting with "sc" (sc1, sc2...);
the last one in the file is the poster.
"""
import argparse, re

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>@@TITLE@@</title>
@@FONTLINK@@<style>
:root{--bg:#EFEADC;--text:#16130E;--card:#FFFFFF;--line:#D3CBB6;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#141210;--text:#F3EFE4;--card:#201D19;--line:#3A352D}}
:root[data-theme="dark"]{--bg:#141210;--text:#F3EFE4;--card:#201D19;--line:#3A352D}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*{box-sizing:border-box}
body{margin:0;min-height:100dvh;background:var(--bg);color:var(--text);font:500 1rem/1.4 system-ui,'Segoe UI',sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:12px}
.stage{aspect-ratio:9/16;height:min(calc(100dvh - 100px),calc((100vw - 24px)*16/9));border-radius:18px;overflow:hidden;box-shadow:0 20px 50px -20px rgba(0,0,0,.55);background:@@STAGEBG@@}
.stage svg{display:block;width:100%;height:100%}
.bar{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
button{min-height:44px;padding:0 18px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--text);font:700 1rem system-ui,sans-serif;cursor:pointer;transition:background-color .15s,border-color .15s}
button.p{background:@@ACCENT@@;border-color:@@ACCENT@@;color:#fff}
button:active{filter:brightness(.92)}
@media (hover:hover){button:hover{border-color:@@ACCENT@@}}
:focus-visible{outline:3px solid @@ACCENT@@;outline-offset:2px}
svg.paused *{animation-play-state:paused!important}
svg.poster .a{animation:none!important}
@@POSTERHIDE@@{display:none}
.note{margin:0;max-width:34ch;text-align:center;font-size:.85rem;opacity:.85}
</style></head><body>
<div class="stage" id="stage">@@SVG@@</div>
<div class="bar"><button class="p" id="pp">Pause</button><button id="rp">Replay</button><button id="sp">Speed 1&times;</button></div>
<p class="note" id="note" hidden>Your phone has reduce motion turned on, so the advert waits for you. Press Play advert to watch it.</p>
<script>
const host=document.getElementById('stage'),pb=document.getElementById('pp'),sp=document.getElementById('sp'),note=document.getElementById('note');let svg=host.querySelector('svg'),rate=1;
const apply=()=>requestAnimationFrame(()=>svg.getAnimations({subtree:true}).forEach(a=>a.playbackRate=rate));
if(matchMedia('(prefers-reduced-motion: reduce)').matches){svg.classList.add('poster');pb.textContent='Play advert';note.hidden=false}
const restart=()=>{const c=svg.cloneNode(true);c.classList.remove('paused','poster');host.replaceChild(c,svg);svg=c;pb.textContent='Pause';note.hidden=true;apply()};
pb.onclick=()=>{if(svg.classList.contains('poster')){restart();return}const p=svg.classList.toggle('paused');pb.textContent=p?'Play':'Pause'};
document.getElementById('rp').onclick=restart;
sp.onclick=()=>{rate=rate===1?.75:rate===.75?.5:1;sp.innerHTML='Speed '+rate+'&times;';apply()};
</script></body></html>'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('svg')
    ap.add_argument('out')
    ap.add_argument('--title', default='Animated advert')
    ap.add_argument('--accent', default='#C77A2C')
    ap.add_argument('--stage-bg', default='#FAF6EC')
    ap.add_argument('--font-link', default='', help='Google Fonts stylesheet URL (allowed on published pages)')
    a = ap.parse_args()
    svg = open(a.svg, encoding='utf-8').read()
    svg = re.sub(r"@import url\([^)]*\);?\s*", '', svg)
    scenes = []
    for m in re.finditer(r'class="a (sc\w*)"', svg):
        if m.group(1) not in scenes:
            scenes.append(m.group(1))
    hide = ','.join('svg.poster .%s' % s for s in scenes[:-1] + ['prog']) if scenes else 'svg.poster .prog'
    html = TEMPLATE
    for k, v in {'@@TITLE@@': a.title, '@@ACCENT@@': a.accent, '@@STAGEBG@@': a.stage_bg, '@@SVG@@': svg, '@@POSTERHIDE@@': hide,
                 '@@FONTLINK@@': '<link rel="stylesheet" href="%s">\n' % a.font_link if a.font_link else ''}.items():
        html = html.replace(k, v)
    open(a.out, 'w', encoding='utf-8').write(html)
    print('wrote', a.out)


if __name__ == '__main__':
    main()
