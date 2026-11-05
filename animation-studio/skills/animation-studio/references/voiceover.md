# Voice-over workflow

## Transcript format
One line per beat, in scene order. For each: the second it should start (use the element's `delay`), the words, the tone, and pause marks.
```
(0:01.0)  [weary, relatable, pause after each item]  "Lesson plans."
(0:04.4)  [slow on the last words]  "Hours of writing... every single week."
```
- Use "..." for a short pause and a blank line for a long one. Spell out acronyms the way they are spoken (C, B, C, A, I). Keep each line short enough to say in one breath.
- Match line starts to the animation: a voice line should begin 0.1 s to 0.3 s after its text appears, never before.
- Give the voice brief once: warm, calm, unhurried, local accent if the tool offers one, speed about 0.9x.

## Retiming to the real audio
1. User generates one clip per line and uploads them.
2. Measure: `ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp3` for each clip. Also note any long silences at the start or end (trim them first with `ffmpeg -af silenceremove`).
3. Build the schedule: line N starts at the previous line's end plus a deliberate gap (0.3 s to 0.8 s). Set each text `delay` and each scene window from that schedule, and make the total duration the last clip's end plus 1.5 s.
4. Mix the clips into one track at those start times: `ffmpeg` with one `adelay=<ms>|<ms>` per clip and `amix=normalize=0` (or a short Python script that writes the filtergraph).
5. Rebuild the SVG, then `render_video.py ... --audio mix.mp3`. The player page cannot play audio in sync by itself, so share the MP4 when sound matters.
6. I can verify clip lengths and gaps from files, but not judge how the voice sounds: ask the user to listen and say which lines to redo.
