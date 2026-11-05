# Methods: what each can do, how, and what is tested

Rule: if the user names a method, use it. Otherwise pick from the table in SKILL.md and say why in one line.

## 1. CSS-animated SVG (default for ads) - TESTED end to end
Use for ads, explainers, logos, UI walk-throughs. `scripts/timeline.py` computes keyframes from seconds. Export: `export_platforms.py` -> MP4 + GIF. Examples: `examples/example_ad.py`, `examples/spreadsheet_fill_ad.py`.

## 2. HTML + CSS3 (keyframes, transitions, Web Animations API) - TESTED for export
A single .html file with CSS animations on one clock exports with `render_video.py page.html` exactly like SVG (the renderer pauses and steps every document animation). Also publishable as an interactive page (artifact). Published pages: external scripts only from cdnjs.cloudflare.com, cdn.jsdelivr.net/npm, cdn.tailwindcss.com, code.jquery.com; no other network requests.

## 3. HTML5 canvas / JavaScript (also p5.js, Three.js, GSAP) - export works only with the seek contract
Live viewing: anything works. Video export: define `window.__seek(ms)` that draws the frame for time `ms` as a pure function of time (no hidden state, no timers). `render_video.py` calls it for every frame. See `examples/example_js_canvas.html` (TESTED with plain canvas). Libraries loaded from a CDN do NOT load in the render sandbox (no network), so library-based animations (GSAP, Three.js) are UNTESTED for export: say so, offer a link instead, or rewrite with plain canvas/CSS.

## 4. Python frames -> ffmpeg - TESTED
Use for data-driven motion (charts, counters, simulations). Draw each frame at the exact export size (`platforms.out_size`), save PNGs, encode `ffmpeg -framerate 30 -i %04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart`. See `examples/example_data_frames.py` (matplotlib). Show a few frames first; render everything after approval.

## 5. p5.js generative art - use the `algorithmic-art` skill
Original work only (never copy an existing artist). Delivered as an interactive HTML page. For video, expose `window.__seek` (method 3) with seeded randomness so frames are reproducible.

## 6. Slack GIFs - use the `slack-gif-creator` skill
Its own size and file limits apply.

## 7. Inline widgets (visualizer) - in-chat only
Animated or interactive diagrams inside the conversation. Not a file; cannot be exported as MP4/GIF. Use when the user wants to understand something, not to post it.

## 8. Voice-over
Not generated. Works with audio the user supplies: `references/voiceover.md`.

## Not possible here
Photos or real footage, AI-generated video or images, speech or music generation, downloading fonts/assets/libraries (no network), PowerPoint animation (not reliable). Say so plainly; offer the closest thing that works.

## SMIL and JS timers
`<animate>`, `setTimeout`, `requestAnimationFrame` state cannot be stepped frame by frame. Fine for a live page, not for export.
