# Gate findings on the first drafts (round 1). The frame's repair artist fixes its own lines.
- slide 5: accent fine. Nothing.
- slide 6: worst point contrast 4.0 on the dek and 4.5 on the src. Lift both over 4.5 by seating, never with a plate.
- slide 7: deck_chassis FAILS on `.lab.plain { background: rgba(52,22,78,0.86) }`, an opaque plate behind type. Labels must sit without an opaque plate (TXLOOK.css accent-free pill at 0.5 alpha or less, or bare type seated with CH.seat). qa also names a dead lower zone, bottom third far emptier than the rest.
- slide 8: worst point contrast 3.6 to 3.9 on the dek, src and site line. Lift over 4.5.
- slide 9: the accent aqua #19E3C2 covers 0.0011 of the frame and drifts to #5FF1C9. It must cover at least 0.005 on the near page's edge or glow, within 12 Lab of the hex (unlit material, toneMapped false).
- all: bind the engine as `const TXT = init(THREE);` before CH.boot(THREE, TXT, initKit, ...). Keep that line.
- slide 3: THE COPY CHANGED after the first draft. Use the dek and claim ids as the brief now prints them (the last sentence is gone, src is `c6 c7`).
- slides 5, 7 and 9: the aqua page is one device. Give it real paper thickness, an unlit aqua edge and a contact shadow, not a flat sticker outline.
