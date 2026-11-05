---
name: animation-studio
description: Make animated adverts, explainers, promos, motion graphics, GIFs, MP4 videos, data animations, generative art and animated web pages for ANY platform (WhatsApp status/channel/group, Facebook, Instagram, TikTok, YouTube, X, LinkedIn, Telegram, Slack, websites) using ANY method (CSS-animated SVG, HTML/CSS3/JavaScript, Python frames, p5.js, inline widgets, Slack GIFs), with optional voice-over timing. Use this whenever the user asks for an animation, animated ad, video ad, promo, explainer, motion graphic, GIF, MP4, "make it move", "make it a video", or a social media or WhatsApp video, even if they name no method or platform. Always ask where it will be shared first, show a demo, and only export video after approval.
---

# Animation Studio

Pipeline: **1 destination -> 2 method -> 3 brief + storyboard -> 4 author -> 5 check -> 6 demo -> USER APPROVES -> 7 export per platform -> 8 optional voice-over**.

## Hard rules
1. **Approval gate.** Never render MP4 or GIF until the user has seen a demo and clearly approved it ("approved", "go ahead", "looks good, make the video"). Praise, silence or a question is not approval. Before approval only `--stills-only` contact sheets are allowed. If the design changes after approval, show it again and ask again.
2. **Never invent** facts, numbers, prices, claims, URLs or logos. Say which copy you wrote yourself so the user can confirm it.
3. **Use the user's own assets** (logo, screenshots, colours). Cut a logo out of its white background (alpha from the darkest channel, un-blend the colour) and embed it once.
4. **Frame 1 is never blank.** Platforms use it as the thumbnail. Put the headline or brand on screen at t=0 with `tl.still(...)` and confirm with `scripts/frame_check.py`.
5. **Verify in code what can be verified** (e.g. numbers add up and convert back) and tell the user.
6. **Reply with the file or link every time something changes.** The user works on a phone.

## 1. Destination FIRST
Unless already stated, ask one short question: "Where will this be shared? (WhatsApp status / channel / group, Facebook, Instagram, TikTok, YouTube, X, LinkedIn, Telegram, Slack, website, other)". Several is fine: one design, one layout per size. If they do not know: make **4:5 and 9:16**. Sizes, safe areas and platform notes: `references/platforms.md`, `scripts/platforms.py`.
Then ask only what you cannot infer: audience, one goal, call to action (URL or phone), brand assets, facts that must be true, whether they will supply voice-over audio.

## 2. Method: user's choice wins, otherwise AUTO
- **User named a method or tool** (CSS, SVG, HTML5, JavaScript, Python, p5.js, widget, Slack GIF...): use exactly that. Speak up only in one line if it cannot do the job or cannot export to the format they asked for, offer the nearest alternative, and let them decide.
- **Nothing named:** choose the best fit and say in one line what and why.

| Content | Auto choice | Output |
|---|---|---|
| Ads, promos, explainers, text/shapes/logo, UI walk-throughs | CSS-animated SVG (`scripts/timeline.py`) | MP4, GIF |
| Charts, data, maths, simulations | Python frames then ffmpeg | MP4, GIF |
| Generative, abstract, particles | p5.js via the `algorithmic-art` skill | HTML link |
| Slack emoji / reaction | `slack-gif-creator` skill | GIF |
| Interactive demo, calculator, game | HTML + CSS3 + JavaScript, published as an artifact link | Link |
| Quick animated diagram inside the chat | Inline widget (visualizer) | In chat |
| Website loop | SVG/CSS | .svg / .html |

Details, exact workflows, limits and which paths are tested: `references/methods.md`. Not possible here: photos or real footage, AI-generated video, generating speech or music, downloading fonts or assets (sandbox has no network).

## 3. Brief and storyboard
Write a scene list with start/end seconds, one idea per scene. Default structure: problem, reveal, what it does, why it fits this audience, call to action. Default length 30-40 s for a product ad (not 10 s: nobody can read it). Read `references/motion-rules.md` for pacing, copy and design rules. Characters, if any: flat 2D corporate Memphis style unless told otherwise.

## 4. Author (CSS-animated SVG path)
Write a small Python script (see `examples/example_ad.py`, a fuller one in `examples/spreadsheet_fill_ad.py`):
- `tl.init(design_seconds, speed=1.0)`, `tl.base_css(head, body)`, `tl.scene_css([(cls, show, hide), ...])`. Scene classes start with `sc`.
- `tl.g(effect, delay, inner)` with effect `up|rise|pop|grow|spin` (`extra='tb'` scale/rotate about centre, `'tl'` grow from left), `tl.T(...)` for text, `tl.still(...)` for content visible at t=0.
- Write all times in **design seconds**. A slower default (e.g. 0.75x) = `speed=0.75`; the real loop length is `tl.D`: render with `--duration tl.D`. Never "just change the playback rate".
- **One layout per ratio.** Use `platforms.safe_box(ratio)` and reflow; do not stretch a 9:16 layout into 4:5. Pass `viewbox='4x5'` to `tl.svg_doc`.
- Everything must run on one scrubbable CSS/Web-Animations clock. No SMIL, no `setTimeout`/`requestAnimationFrame` state, or the renderer cannot step it (JS pages: see the `window.__seek` contract in `references/methods.md`).
- Dark backgrounds: never put dark elements (black hair, dark logo) straight on dark; add a coloured backdrop shape.

## 5. Check
`python scripts/render_video.py ad.svg --duration <tl.D> --width <w> --height <h> --scale 2 --out /tmp/check-<n> --stills-only`, open `/tmp/render-check-<n>/contact.png`, then
`python scripts/frame_check.py /tmp/render-check-<n>/stills/00.jpg --safe <ratio>` (blank-frame and safe-box check). Look for overlap, clipped logos, anything visible before its time, text too close to the right edge (keep 30+ px).

## 6. Demo, then ask
`python scripts/make_player.py ad.svg demo.html --title ... --accent ... --stage-bg ... --font-link <google fonts url>` (Pause, Replay, Speed). Publish it as an artifact if the Artifact tool exists; also give the standalone .svg/.html. If there are several ratios, show each. End with one line: "Happy with this demo? Say approved and I'll render the MP4 (and GIF if you want one), or tell me what to change." Then stop.

## 7. Export (only after approval)
`python scripts/export_platforms.py --duration <tl.D> --name <n> --out-dir /mnt/user-data/outputs --size 4x5=ad_4x5.svg --size 9x16=ad_9x16.svg [--fonts "Family=fontsource-pkg:500,700"] [--no-gif] [--audio mix.mp3]`
- MP4 first (H.264, yuv420p, faststart). GIF only where a GIF is required (96 colours, no sound). WhatsApp: send the MP4.
- Fonts: the sandbox cannot reach the network, so `--fonts` may fail and the video then uses a system font (looks slightly different from the demo). Tell the user; prefer system-safe font stacks when exact look matters.
- Long renders: run with `setsid nohup ... &` and poll; they resume after a restart. Present files with `present_files`. Look at the first frame of the result before handing it over.

## 8. Voice-over
Only when the user supplies audio (you cannot generate speech). Read `references/voiceover.md`: timed transcript, user records one clip per line, measure with `ffprobe`, retime the delays to the real clips, show the demo again, get approval, then render with `--audio`.

## Files in this skill
- `references/platforms.md` platform sizes, safe areas, per-platform notes, file limits
- `references/methods.md` every method, when to use it, workflow, limits, what is tested
- `references/motion-rules.md` pacing, copy and design rules
- `references/voiceover.md` voice-over workflow
- `references/pitfalls.md` mistakes already made
- `scripts/` `timeline.py` (SVG helpers), `platforms.py`, `export_platforms.py`, `frame_check.py`, `make_player.py`, `render_video.py`
- `examples/` `example_ad.py`, `spreadsheet_fill_ad.py`, `example_data_frames.py`, `example_js_canvas.html`
