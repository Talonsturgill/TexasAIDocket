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

# Rework round 1 (second artist, 2026-12-29)

Findings: r1 critic 7.4 (crafted 6): straight overhead plan of ~20 rows read as a circuit board; asked for txthree, raked three quarter, long lens, five or six lines bleeding off three edges, thumb thick chiselled bars, copper on brass pins with its own shadow leaping the gutter, chisel marks and pits, copper specular and tarnish, kink at each pin, coil grounded. flow.json and gates-r1 name nothing on 4.

Rebuilt in txthree (first draft kept in work/r1). Same concept (laced tablet), new camera and medium.
- Scene: honey limestone tablet (roundedBox slab stained plum 0x7a2c5c as the sunken floor; raised margins, cross rule, FIG.columns-1 ribs; title bars spanning both columns in the head recess; word bars 22 mm proud, r 5.5 mm arrises, planar world UVs so the claw tooling, pits and shell flecks keep one scale). Oxblood baize felt plane (txSurface fabric) inside TXT.studio(CH.studioOpts(), floor 0x8e2a48).
- Wire: one copper tube per line (not boustrophedon, so every line reads left to right like the software did), on lathe brass pins (drilled hole disc at the foot, a turn of wire round each pin), runs split at every pin so it bends hard there, an arched leap over every rib. Columns offset OFF of a pitch so the leap also jogs down. Copper fresh 0xffa264 at the head to tarnished 0xc8703e down the page, envMapIntensity .55 so the magenta studio does not turn it red.
- Camera: long lens, el 34, yaw 20 to 12 (now 12), distance 7.2, HALF_W .37 m, CH.aim puts the page point at (548, 1024). Six lines in frame; tablet bleeds left, right, bottom.
- Light: TXT.deckRig light az -122 el 30 (behind left), shadow size 2.6 m map 4096, normalBias .004: lit tops, violet fronts, casts toward the lens.
- Type: top, hook 2 lines at fit 84 to 104, dek 4 lines at 29 px width 780, seat a .34; kick/count seat .4, src/site .62.
- Checks (throw): FIG keys; ribs+1 == FIG.columns; every line's wire crosses every rib exactly once; head below the type; five to seven lines in frame with the gutter in the middle third and both column centres in frame. OFF is chosen (not guessed) from a list so no wire passes the site line or c27 glyph band; any word bar that would sit under them ends its line there (a paragraph end).
- Motion: one coral glass bead per line rides its wire left to right (fn: drive along the path plus spin on the wire), wraps off frame at the margins. Probe ok, changed_share 0.0152, not weak.

Renders: 1 coil-less draft too wide (fov from .52 half width, ~9 lines, white bars, felt edge streak); 2 closer, honey stone, rib centred; qa struck site line (wire, then a bar edge); 3 plum stain so copper pops, crisp arrises; coil placed on the baize beside the dek was huge and black-contacted, removed; 4 lines end at furniture, qa pass; 5 copper toned to orange, stronger tooling, felt nap.
Coil: the critic asked to ground it lower right, but lower right is now the right column under the site line, and on the baize it crowded the dek; dropped so the frame keeps one idea.
Gates: qa WARN 0 fails 1 warn (ROOM IN FRAME verdict line), value_register ok (mid .669, near black .001, grey .000, vivid .911).
Self score 8.0. Weakest: the top 40 percent is a flat magenta baize field under a plum seat holding the type; a critic may call it an empty field. Next: more yaw so the head edge cuts the field on a diagonal, or a visible felt weave and light falloff on the baize; bar tops could carry stronger claw tooling.

# Round 3 rework (third artist, 2026-12-29)

Findings (r2 critic 7.7): (1) top 45 percent a flat magenta field holding the type; put it on the tablet's uncarved head, magenta only a slim band. (2) beads read as LEDs; remove them, one continuous wire bending over the tablet edge at each line end; claw tooling on bars.
Changes, one pass:
- Tablet now runs past the top: ZC = 0 is the cross rule, ZH = -1.15, the head recess (plum stained honed stone, claw tooling, pits) holds hook and dek as the page's title. Title bars removed.
- Right margin MOR 0.26 wide beside the columns only; above the cross rule the recess opens to a thin outer rail (head-rail-right) so no cream stone sits under the type. Left margin MO 0.07.
- Camera EL 34, YAW -6 (from the left, so the left arris and side face show), DIST 12, HALF_W 0.42, aim: left edge at the cross rule to (22, 680). PW 0.30, G 0.07, PITCH 0.15, BAR_D 0.068.
- Type moved to left 128 / 130 (hook width 880) so the left rail clears it.
- Wire: one run per line, from the felt up the left side face over the arris, onto the margin pin, across both columns with the rib leap, to the right margin pin, over the right arris and down (off frame). Pins flagged explicitly. Checks throw: one rib crossing per line, edge to edge, never runs backwards; head edge above the frame; cross rule below the type over the type's x range; left rail inner edge left of the type. Line start B0 and OFF searched so no wire crosses site line or c27.
- Beads deleted. Motion: each line's copper warms (emissive 0xff6a2a up to .55) in reading order, line by line; probe ok changed_share .0272.
- Claw tooling: groups of 4 to 6 parallel tooth strokes in the stone textures; bar bumpScale 6, recess bumpScale 7, recess colour 0x84306a. Key az -122 el 20 (longer casts).
Renders: 3 failed on my checks (offset search, backwards tolerance, rule vs type), then 4: r1 right rail under "read", qa contrast fail; r2 wide right margin, still slanted under the type; r3 recess opened to thin rail, qa pass; r4 stronger tooling, el 20. Final gates: qa WARN 0 fails 1 warn (ROOM IN FRAME verdict line), value_register ok (mid .378, near black .005, grey .000, vivid .916).
Self score 8.0. Weakest: the head recess is still a large even plum stone field (tooling visible only close up); the left wraps read as hooks hanging over the edge more than a return under the slab; the right line ends are off frame.
