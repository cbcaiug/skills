"""Helpers for authoring loop-safe, scrubbable CSS-animated SVG ads in pure Python.

Every element animates on one shared timeline (seconds -> percent of total duration), so
(a) render_video.py can scrub it frame by frame and (b) the loop never shows stale elements.
Usage: import timeline as tl; tl.init(duration); build scenes with tl.g() / tl.T().
"""
D, ENTER, SPEED = 30.0, .85, 1.0

VIEWBOX = {'9x16': '0 0 540 960', '4x5': '0 0 540 675', '1x1': '0 0 540 540', '16x9': '0 0 960 540'}


def init(duration, enter=.85, speed=1.0):
    """duration = length in DESIGN seconds. speed=0.75 plays everything 25% slower: every delay, scene
    window, fade and entrance time you pass in is divided by speed, and the loop becomes duration/speed.
    Write all times in design seconds; render with --duration tl.D (the real loop length)."""
    global D, ENTER, SPEED
    SPEED = float(speed)
    D, ENTER = float(duration) / SPEED, enter / SPEED


def pc(s):
    return ('%.3f' % (s / D * 100)).rstrip('0').rstrip('.')


def hold():
    """Seconds an element stays visible after its entrance begins.
    Must be >= the longest scene and <= D-1.5, so a stale copy from the previous loop
    can never be visible while its own scene is fading in."""
    return min(.58 * D, D - 1.5)


def scene_css(spec, fade=.3):
    spec = [(n, a / SPEED, e / SPEED) for n, a, e in spec]
    fade = fade / SPEED
    """spec = [(css_class, show_at_s, hide_at_s)]. Cross-fades whole scenes. Returns CSS."""
    out = ''
    for n, a, e in spec:
        if e - a > hold():
            raise ValueError('scene %s lasts %.1fs but hold is %.1fs: split the scene or lengthen the total' % (n, e - a, hold()))
        if a <= 0:
            head = '0%%,%s%%{opacity:1}' % pc(e)   # first scene is visible from frame 0: no blank thumbnail
        else:
            head = '0%%,%s%%{opacity:0}%s%%,%s%%{opacity:1}' % (pc(a), pc(a + fade), pc(e))
        tail = '100%{opacity:0}' if e + fade >= D else '%s%%,100%%{opacity:0}' % pc(e + fade)
        out += '.%s{animation-name:%s}@keyframes %s{%s%s}\n' % (n, n, n, head, tail)
    return out


def base_css(head_family="'Bricolage Grotesque'", body_family="'Instrument Sans'"):
    """Shared classes + entrance effects (up, rise, pop, grow, spin) + ring and prog keyframes."""
    css = ("text{font-family:%s,'Segoe UI',system-ui,sans-serif}\n"
           ".h{font-family:%s,'Segoe UI',system-ui,sans-serif;font-weight:800}\n"
           ".a{animation-duration:%gs;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}\n"
           ".tb{transform-box:fill-box;transform-origin:center}.tl{transform-box:fill-box;transform-origin:left center}\n"
           ".up{animation-name:up}.rise{animation-name:rise}.pop{animation-name:pop}.grow{animation-name:grow}.spin{animation-name:spin}\n"
           ) % (body_family, head_family, D)
    css += """@keyframes up{0%{opacity:0;transform:translateY(20px)}E%,H%{opacity:1;transform:none}K%,100%{opacity:0;transform:translateY(20px)}}
@keyframes rise{0%{opacity:0;transform:translateY(70px)}E%,H%{opacity:1;transform:none}K%,100%{opacity:0;transform:translateY(70px)}}
@keyframes pop{0%{opacity:0;transform:scale(.7)}E%,H%{opacity:1;transform:scale(1)}K%,100%{opacity:0;transform:scale(.7)}}
@keyframes grow{0%{transform:scaleX(0)}E%,H%{transform:scaleX(1)}K%,100%{transform:scaleX(0)}}
@keyframes spin{0%{opacity:0;transform:rotate(-160deg) scale(.5)}S%,H%{opacity:1;transform:none}K%,100%{opacity:0;transform:rotate(-160deg) scale(.5)}}
@keyframes ring{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(1.2,1.5)}}
@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}
"""
    for k, v in (('S%', pc(ENTER * 1.6) + '%'), ('E%', pc(ENTER) + '%'), ('H%', pc(hold()) + '%'), ('K%', pc(hold() + .3) + '%')):
        css = css.replace(k, v)
    return css


def g(effect, delay, inner, extra=''):
    """Animate `inner` with effect up|rise|pop|grow|spin, starting `delay` seconds in.
    Add extra='tb' for scale/rotate about the centre, 'tl' for grow from the left."""
    return '<g class="a %s %s" style="animation-delay:%gs">%s</g>' % (effect, extra, delay / SPEED, inner)


def still(inner):
    """Content visible from frame 0 (no entrance). Use for the headline/brand in scene 1 so the
    platform thumbnail is never blank. It lives and fades with its scene."""
    return inner


def scene(cls, inner):
    return '<g class="a %s">%s</g>' % (cls, inner)


def T(x, y, size, txt, fill, weight=700, anchor='start', head=False, ls=0):
    txt = txt.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return '<text%s x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (
        ' class="h"' if head else '', x, y, size, weight, fill, anchor, ' letter-spacing="%s"' % ls if ls else '', txt)


def pulse_ring(x, y, w, h, r, color, delay, every=1.7):
    delay, every = delay / SPEED, every / SPEED
    """Expanding outline that repeats every `every` seconds: use behind a call-to-action button."""
    return ('<rect class="a tb" style="animation-name:ring;animation-duration:%gs;animation-delay:%ss;animation-timing-function:ease-out;animation-fill-mode:forwards" '
            'x="%s" y="%s" width="%s" height="%s" rx="%s" fill="none" stroke="%s" stroke-width="3" opacity="0"/>') % (every, delay, x, y, w, h, r, color)


def progress_bar(x, y, w, color, h=4):
    return '<rect class="a tl" style="animation-name:prog;animation-timing-function:linear" x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y, w, h, color)


def svg_doc(title, desc, css, body, viewbox='0 0 540 960', font_import=''):
    viewbox = VIEWBOX.get(viewbox, viewbox)   # accepts '4x5' etc. or a raw viewBox string
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img" aria-labelledby="t d">\n<title id="t">%s</title>\n'
            '<desc id="d">%s</desc>\n<style>\n%s%s</style>\n%s\n</svg>' % (viewbox, title, desc, font_import, css, body))
