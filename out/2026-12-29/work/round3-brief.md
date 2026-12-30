# Round 3 rebuild, one frame per artist, 2026-12-29
This is the last art round before the panel. Frame NN is yours only.
1. Read `runs/carousel/2026-12-29/briefs/slide-NN.md` and `out/2026-12-29/critiques/r2-slide-NN.json`. Both fixes in that file must land, each visible at 432 px.
2. Edit `out/2026-12-29/slides/slide-NN.html` in place. Keep what the critic said landed. A safe copy is in `out/2026-12-29/work/r2/`.
3. Keep every word of the type exactly as it is (it matches copy.json), the counter, claims line and site line, and the `const TXT = init(THREE);` line before `CH.boot`. Every drawn count stays read from `window.FIG`.
4. The aqua accent #19E3C2 stays only where the brief puts it, and on its frame between 0.5 and 8 percent.
5. No opaque plate behind type. No washed or blown highlights. Grey mid tones stay under the look limits.
6. Render only with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-29/slides --render-dir out/2026-12-29/work/render-NN --nn NN`, one at a time, at most five. The machine has 15 GB and other films are building, so never two browsers. If a render dies, wait a minute and try again.
7. Look at your PNG at full size and at 432 px each time. Stop when both fixes land and you would score it 8 or more, or at five renders. If a render is worse than the round 2 frame, go back.
8. Scratch only in `out/2026-12-29/work/`. Don't touch other slides, scripts or the chassis.
Hand back: slide, what changed, whether each fix landed, self score, weakest, renders, gates.
