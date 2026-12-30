# notes, slide 06 (The figures, c35 c36), first-draft artist

## Concept (from runs/carousel/2026-12-29/briefs/slide-06.concepts.md, pick 1)
Proof board of FIG.windows mounted little charts on a mustard leather desk inset; FIG.windows_stamped carry the
same plum block (blank sun and hill knocked out, no word); a fat pecan rubber stamp hovers over the last bright
chart (far row, right end) and its cast falls toward the lens onto that chart. Far-row hero so the stamp's body
rises into the desk beyond the board and all twenty windows stay in view.

## Camera, light, type
- Perspective fov 36, camera 1.55 m from board centre, pitch 38 deg down, yaw 0.12 rad; CH.aim puts board centre at (600, 900).
- Key turned by TXT.deckRig light {az -170, el 64} (behind, high) at KEY_SCALE 0.4, plus a spot pool on the same bearing (far out, casts parallel) so the board sits in a hot pool and the leather falls off.
- TXT.studio sweep (env 0.62, hemi 0.45) pushed to y -0.09 (it z-fought the desk at y 0 and drew horizontal streaks in renders 1 and 2).
- Type: column top left, hook width 470 (3 lines "What's in / the figure? / A figure."), dek 29px width 500, data-follow 22. CH.seat a 0.5 fade 190; furniture seats a 0.58.

## Kit and helpers
K.make('rubber_stamp') scaled SS 1.8 with die w/d = window minus 8 mm over SS; handle material swapped for a darker pecan CH.wood with the grain turned along the handle; die re-materialled wet plum. Own: proof board, 20 window cards (CH.rb) with canvas-printed charts (10 kinds), drawMark ink block (multiply, voids, light side), hero chart bars in relief (CH.rb, enamel), brass ink pad tin with lid and worn felt.
Checks that throw: FIG keys, NW-NS === 1, rows fill, stamped count drawn === NS, windows drawn === NW, every window inside the safe frame and clear of the type box.

## Motion
TXT.act fn 'stamp-thump' (dips toward the last window and lifts, period 3.1 s), swing 'ink-pad-lid' (x, 0.16 rad, 3.1 s). TXT.film with develop.

## Renders
1. stamp read as standing on the board; oak desk streaky (z-fight); type 3 awkward lines.
2. mustard leather desk, pool light; hook 3 good lines; streaks remained; ink pad tin read as a red tray.
3. studio lowered (streaks gone), back-right key: stamp shadow fell across stamped windows, not the hero.
4. key from behind: shadow runs down column 3 but starts one row in front of the hero, so the hover did not read; top 30 px pink studio wall.
5. HOVER 0.075 -> 0.045, el 64 so the die's cast lands on the hero's front half; desk and sweep enlarged.
   Result: the stamp now hangs just over the last window with its relief bars peeking out under the die, its cast
   lands on that chart's front and runs down the column toward the lens. All twenty in view. Self score 8.
   Gates: qa WARN, 0 fails, 3 warns (ROOM IN FRAME verdict; worst-point contrast 4.0 on the dek, box mean 5.0;
   4.5 on 'c35 c36'). value_register ok (grey mid 0.021, vivid 0.586, near black 0.002).
Motion probe: ok, changed_share 0.034, nothing unrigged or weak.

## Still weak
- The mustard leather above and right of the board is a quiet but plain field; the plum seat reads a little muddy brown over it.
- The ink pad's open lid is a plain brass slab, close to a tray at the left edge.
- Stamp knob grain pinches at the top pole of the lathe.
