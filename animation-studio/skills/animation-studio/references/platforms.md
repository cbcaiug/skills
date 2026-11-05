# Platforms, sizes and safe areas

Values are starting points from general knowledge plus what was observed in practice. Platforms change specs: when web search is available and exact limits matter, verify before exporting. Run `python scripts/platforms.py` for the live table used by the scripts.

## Canvas presets (design px -> export)
| Ratio | Design | Export | Safe box (design units) |
|---|---|---|---|
| 9x16 | 540x960 | 1080x1920 | x 32-508, y 115-787 |
| 4x5 | 540x675 | 1080x1350 | x 32-508, y 54-621 |
| 1x1 | 540x540 | 1080x1080 | x 32-508, y 38-502 |
| 16x9 | 960x540 | 1920x1080 | x 48-912, y 38-486 |
Keep headline, logo and call to action inside the safe box; backgrounds and decoration may go outside it.

## Where to post what
| Destination | Use | Notes |
|---|---|---|
| WhatsApp channel / group / chat | **4:5** (fallback 1:1) | Tested: a 9:16 video is cropped in the channel feed (top text cut off) and looks narrow when forwarded to a group. Send MP4, not GIF. Keep files small (about 16 MB; verify). |
| WhatsApp Status | 9:16 | Long clips may be split (verify). Keep key content out of top ~12% and bottom ~18%. |
| Facebook feed | 4:5 or 1:1 | Muted autoplay: put key words on screen. |
| Facebook Reels / Stories | 9:16 | UI overlays top and bottom. |
| Instagram feed | 4:5 or 1:1 | |
| Instagram Reels / Stories | 9:16 | Keep CTA and captions out of roughly the top 13% and bottom 18%. |
| TikTok | 9:16 | Buttons on the right edge, caption at the bottom. |
| YouTube | 16:9 | Shorts: 9:16. |
| X | 16:9 or 1:1 | Muted autoplay: burn in text; keep short. |
| LinkedIn | 1:1, 4:5 or 16:9 | Muted autoplay: burn in text. |
| Telegram | 1:1 or 4:5 | |
| Slack | slack-gif-creator limits | |
| Website / embed | SVG or HTML loop, any ratio | |
Unknown destination: make 4:5 and 9:16.

## Export defaults
MP4 H.264, yuv420p, 30 fps, faststart; GIF only where required. Name files with the ratio (`ad-4x5.mp4`). Check the first frame (thumbnail) and a mid frame of each file before presenting.
