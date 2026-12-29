# Round 3 notes, the last rebuild (read after repair_notes.md; where they differ this file wins)

This is the final art round. The critic must score the frame 8.0 or higher. The r2 critique for your slide names what holds it down. Your job: land BOTH fixes fully, visible at 432 px, not half way.
Judge your own PNG cold, as the critic will: "is this object built, lit and touched, or is it boxes".

1. The shared chassis (assets/js/deck/2026-12-28-rampwatch-bespoke.js) was improved after round 2. `street_sweeper` now has a closed ribbed hopper lid, wheel arches, a hubbed belly broom, skirts and glass that shows sky. Use it as it is. NEVER edit the chassis: other artists are rendering from it. New parts go in your own slide file.
2. Accent #C8F22B lives on slides 4, 5 and 8 only. Slide 9 carries NO lime. Slide 5 and slide 8 must keep at least 0.3 percent of the frame in rendered lime within 12 Lab of the hex.
3. Keep: `const TXT = init(THREE);`, literal `TXT.frame(R, ...)`, `TXT.add(R, obj)` for scene objects, named FIG reads, the DOM words exactly as they are, 80 px type margins, no lettering in the art except the federal WRONG WAY sign face.
4. Big cheap wins that critics reward: a hard key with a clearly shaded side on every object, long cast shadows that lead the eye, glass with a reflection in it, bevels that catch a highlight, a foreground / middle / far layer, real contact shadows, warm against cool. What they punish: flat single value walls and floors, blobby soft shadows, objects cropped by accident, type over busy art, grey middle tones, hollow boxes, anything floating.
5. Motion: every slide must keep at least one LARGE part acting (TXT.act) for the Reel, bigger than a blinking lamp: something that travels, swings or turns across at least 1 percent of the frame. Keep what works.
6. Six renders at most. Render only your slide into out/2026-12-28/work/render-NN:
   python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-28/slides --out-dir out/2026-12-28/work/render-NN --only N
7. Finish with qa 0 fails and value_register ok, then append your notes to out/2026-12-28/work/notes-NN.md.
