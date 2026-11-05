#!/usr/bin/env python3
"""Render a CSS/WAAPI-animated SVG or HTML file to MP4 (and GIF) by scrubbing the animation clock.

Frame-by-frame scrubbing makes the output deterministic: it never drops frames, however
slow the machine is. Resumable: re-run the same command after an interruption and it
continues from the last finished frame.

  python render_video.py ad.svg --duration 37 --out /mnt/user-data/outputs/my-ad \
      --fonts "Instrument Sans=instrument-sans:500,600,700;Young Serif=young-serif:400"

JS-driven pages (canvas, p5, GSAP...) work if they define window.__seek(ms).
Options: --audio voice.mp3 (mux a voice-over), --no-gif, --fps 30, --width 540 --height 960
(CSS pixels of the design), --scale 2 (output = width*scale x height*scale), --gif-width 360.
--stills-only: capture 8 evenly spaced frames into a contact sheet and stop (no video, no GIF).
Use it for the pre-approval check; run the full render only after the user approves the demo.
Only CSS/Web Animations are scrubbable. SMIL (<animate>) and JavaScript timers are not.
"""
import argparse, os, re, shutil, subprocess, sys

CACHE = os.path.expanduser('~/.cache/ad-fonts')


def font_css(spec):
    """'Family=fontsource-pkg:500,700;Other=pkg:400' -> @font-face rules using local woff2 files."""
    if not spec:
        return ''
    css = ''
    for part in spec.split(';'):
        fam, rest = part.split('=')
        pkg, weights = rest.split(':')
        base = '%s/node_modules/@fontsource/%s/files' % (CACHE, pkg)
        if not os.path.isdir(base):
            os.makedirs(CACHE, exist_ok=True)
            subprocess.run(['npm', 'i', '--prefix', CACHE, '@fontsource/' + pkg, '--silent'], check=True)
        for w in weights.split(','):
            css += "@font-face{font-family:'%s';font-weight:%s;src:url('file://%s/%s-latin-%s-normal.woff2') format('woff2')}" % (fam, w, base, pkg, w)
    return css


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('--duration', type=float, required=True, help='length of one loop in seconds')
    ap.add_argument('--out', required=True, help='output path without extension')
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--width', type=int, default=540)
    ap.add_argument('--height', type=int, default=960)
    ap.add_argument('--scale', type=float, default=2)
    ap.add_argument('--fonts', default='')
    ap.add_argument('--audio')
    ap.add_argument('--no-gif', action='store_true')
    ap.add_argument('--stills-only', action='store_true', help='contact sheet only; do not render video')
    ap.add_argument('--gif-width', type=int, default=360)
    ap.add_argument('--gif-fps', type=int, default=12)
    ap.add_argument('--quality', type=int, default=93)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright

    name = os.path.basename(a.out)
    work = '/tmp/render-' + name
    frames = work + '/frames'
    os.makedirs(frames, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)

    src = open(a.src, encoding='utf-8').read()
    fonts = font_css(a.fonts)
    if a.src.lower().endswith('.svg'):
        src = re.sub(r"@import url\([^)]*\);?\s*", '', src)
        html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>%shtml,body{margin:0}svg{display:block;width:%dpx;height:%dpx}</style></head><body>%s</body></html>'
                % (fonts, a.width, a.height, src))
    else:
        html = src.replace('</head>', '<style>%s</style></head>' % fonts, 1)
    page_path = work + '/page.html'
    open(page_path, 'w', encoding='utf-8').write(html)

    total = int(round(a.duration * a.fps))
    existing = sorted(os.listdir(frames))
    if existing:
        os.remove(frames + '/' + existing[-1])  # last file may be half-written
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': a.width, 'height': a.height}, device_scale_factor=a.scale)
        pg.goto('file://' + page_path)
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(800)
        n = pg.evaluate('document.getAnimations().length')
        has_seek = pg.evaluate("typeof window.__seek==='function'")
        if not n and not has_seek:
            sys.exit('No CSS/Web animations and no window.__seek(ms) found. SMIL and JS-timer animations cannot be scrubbed: use CSS keyframes, or expose window.__seek(ms) that draws the frame for time ms.')

        def seek(t):
            if has_seek:
                pg.evaluate('t=>window.__seek(t)', t)
            if n:
                pg.evaluate('t=>document.getAnimations().forEach(x=>{x.pause();x.currentTime=t})', t)
        print('animations:', n, 'frames:', total, flush=True)
        if a.stills_only:
            from PIL import Image
            sdir = work + '/stills'
            os.makedirs(sdir, exist_ok=True)
            picks = [int((total - 1) * k / 7) for k in range(8)]
            files = []
            for k, i in enumerate(picks):
                fn = '%s/%02d.jpg' % (sdir, k)
                seek(i * 1000 / a.fps)
                pg.screenshot(path=fn, type='jpeg', quality=85)
                files.append(fn)
            b.close()
            ims = [Image.open(f) for f in files]
            w = 270
            h = int(ims[0].height * w / ims[0].width)
            sheet = Image.new('RGB', (w * 8, h), 'white')
            for k, im in enumerate(ims):
                sheet.paste(im.resize((w, h)), (k * w, 0))
            sheet.save(work + '/contact.png')
            print('stills only, no video made | contact sheet:', work + '/contact.png')
            return
        for i in range(total):
            fn = '%s/%05d.jpg' % (frames, i)
            if os.path.exists(fn):
                continue
            seek(i * 1000 / a.fps)
            pg.screenshot(path=fn, type='jpeg', quality=a.quality)
            if i % 150 == 0:
                print('frame', i, '/', total, flush=True)
        b.close()

    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(a.fps), '-i', frames + '/%05d.jpg']
    if a.audio:
        cmd += ['-i', a.audio, '-c:a', 'aac', '-b:a', '160k', '-af', 'apad', '-shortest']
    cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', a.out + '.mp4']
    subprocess.run(cmd, check=True)
    if not a.no_gif:
        vf = 'fps=%d,scale=%d:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=96[p];[s1][p]paletteuse=dither=bayer:bayer_scale=5' % (a.gif_fps, a.gif_width)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(a.fps), '-i', frames + '/%05d.jpg', '-vf', vf, a.out + '.gif'], check=True)

    # contact sheet for a quick visual check (kept in the work folder, not the deliverables)
    from PIL import Image
    picks = [int(total * k / 6) for k in range(6)]
    ims = [Image.open('%s/%05d.jpg' % (frames, min(i, total - 1))) for i in picks]
    w = 270
    h = int(ims[0].height * w / ims[0].width)
    sheet = Image.new('RGB', (w * 6, h), 'white')
    for k, im in enumerate(ims):
        sheet.paste(im.resize((w, h)), (k * w, 0))
    sheet.save(work + '/contact.png')
    print('done:', a.out + '.mp4', '| contact sheet:', work + '/contact.png')


if __name__ == '__main__':
    main()
