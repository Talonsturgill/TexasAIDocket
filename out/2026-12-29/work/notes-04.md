# Frame 4 notes (first artist)

Concept: concepts file pick 1, the laced tablet. Honey limestone letterpress block (two sunken panels of raised text bars, FIG.columns of them, a stone rib between), a copper wire laced boustrophedon line by line across both panels on brass pins, crossing the rib on every line. Spare coil and three loose pins on oxblood baize under the type.
Why: the wire IS the scrambled reading order, built from the same bar layout; plan relief differs from frame 3 (raked macro) and frame 5 (wide hall).
Bench: TXBENCH.relief over the full canvas at scale 2, chassis key az -52 el 24 (enforced), keyColor from TXLOOK.reliefLight, ambient overridden to violet #a382ee so shade leans violet; keyMask pool centred on the upper tablet. Height and material buffers built per device px in the slide, wire and pins stamped as tubes and domes. Tablet rotated 1.6 deg, bleeds left and bottom.
Type: right column x 716 to 1000, hook 4 lines, dek follows; CH.seat a .3. Furniture seats a .3 to .36.
Checks: panels counted back from the material buffer on a row (throws vs FIG.columns); copper at both sides of every rib on every visible line (throws).
Motion: develop(c,t): glint (comet of radial sprites) runs the wire path at 520 px/s, pins flash as it passes; window.txMotion set by hand as on 2026-12-22 slide 3 (flat relief, no TXT).

## Renders
1. Reads, qa WARN only (type 16 px past the 80 px margin), value_register ok (vivid .91). Weak: the wire sat on the bars' centre and hid them, so the page read as a ladder; tooling striations read as hatch; pits on a grid; sawtooth edge; furniture seats blotchy. Fixes: bars 28 px tall, pitch 58, wire r 3.6; floor darker, bars brighter; random pits; smoother chipped edge; seats .3; type width 284.
2. Bars legible as words, wire thinner. Still read as a ladder because the two columns' lines aligned. Fix: each later panel's lines sit PITCH/NC lower (columns set separately), so the wire visibly JOGS across the rib on every line through a gutter pin; crossing check now samples the jog. Floor tooling hatch replaced by simplex grain.
3. The jog reads as the jump; strongest version so far. Weak: words short like beads; stone a little pink. Fix: longer words with a few short ones; stone albedo toward honey.
4. Crop showed bar tops blotchy and lavender-pink, short words as lemons. Fix: no noise on bar tops, bar albedo honey #ffd690, min word length 2*BR+4, ambient .48 diffuse 1.5.
5. Bars now read as carved honey stone. Weak: bars vs floor contrast soft at 432. Fix: floor stain deeper (#a2423c to #7c2f44), like an inked letterpress recess.
6. Final. Bars cream honey on a deep stained floor, wire jogs across the rib through a gutter pin on every line, coil and loose pins under the type. qa WARN 0 fails, 2 warns (both console lines: TXBENCH relief proof and the FRAME04 count log). value_register ok (mid .271, near black .011, grey .001, vivid .891).
Motion probe: ok, changed_share 0.0026, not weak (glint plus pin flashes are small marks; a rework could widen the glint or add a third actor if the strict plate calls it weak).
Self score 7.8. Still weak: a straight-down plan of a regular grid can read as a circuit board or a heating element at 432; the words are few per line in the 221 px panels; the right column below the dek is mostly baize with the coil.
Next if reworked: more words per line (narrower bars or a wider tablet), a touch of wear (a chipped corner, a worn wire kink), maybe a lower keyMask on the far bottom for depth.
