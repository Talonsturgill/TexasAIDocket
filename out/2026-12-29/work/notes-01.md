# notes-01 (cover, first draft artist)

## Concept (concepts file: runs/carousel/2026-12-29/briefs/slide-01.concepts.md, pick 1)
The giant desk in the old classroom: the chassis's oversized_desk scaled (BIG = 2 x 0.756 / 0.776) so its top is
checked at twice the kit student_desk top (throws if not), one enlarged_sheet (w 0.7, run 0.55, same scale) pouring
off its front edge onto an oak floor; a true size student_desk beside it in near profile with one ordinary letter
research_page on its top (the page the giant sheet enlarges). No person, no letters, no figures (FIG = {} checked).

## Camera and light
- perspective, fov 48, from [1.7, 1.0, 3.2] look [-0.2, 1.4, -1.6]: eye 1.0 m, three quarter from front right.
- key: TXT.deckRig with light {az -50, el 20} (the sun through four tall sash windows on the left wall, built as solid
  casting pieces; TXT.interior's own left wall removed because interior walls cast nothing). CH.KEY_SCALE 1.7.
- env 0.26 from TXT.sky(v2people copy) + a warm HemisphereLight 0.4 as floor bounce.
- room: TXT.interior w 9 d 10 h 7 (walls tall, no ceiling, so no ceiling line crosses the type), own oak plank floor
  canvas (col, bump, roughness), apricot plaster 0xf4a868, terracotta beadboard wainscot + oak chair rail, slate
  green chalkboard 0x2f5b3a with wipe ghosts, oak frame and tray, chalk, felt eraser, map case with three rolled maps.
- code check: board + map case top must project under the dek bottom + 24 px (throws).

## Type
Hook centred, left 110 top 150 width 860, 2 lines, fit 84 to 100. Dek follows, centred, width 860, 3 lines. Both over
the shaded apricot upper wall, seated CH.seat a 0.5 fade 140. Counter seat raised to a 0.66 (a sun patch edge ran
behind it, qa strike on render 4).

## Acts (TXT.act)
sheet tail lift (fn, vertex wave on the floor run, zero at t 0), oak branch outside the rear window swings (its leaf
shadow dapples the patches), four shade pull rings swing, dust motes drift (fn). TXT.film seconds 9.5.

## Renders
1. camera 2.3 m from the desk, fov 50: desk filled the frame, unreadable, crimson walls; qa strike from ceiling line.
2. pulled back, desk w 1.0: sheet hid the desk, student desk read as a chair from behind, flat plum wall.
3. desk w 1.2 sheet w 0.7, walls 7 m no ceiling, map case: qa pass; but sun az -76 left the sheet face in shade (lilac).
4. sun az -50 el 20, coral wall, hemisphere bounce, student desk yaw 2.0 (profile): warm, sheet sunlit, patches on the
   back wall; qa fail counter struck by a sun patch edge.
5. (one render hung 20 min on the shared machine, killed, not counted) counter seat 0.66, letter page on the student
   desk, hemi 0.4: qa still struck the counter: the edge was sun spilling OVER the 7 m window wall (no ceiling) onto
   the upper back wall. The letter page is too dark and small to read at 432 px.
6. window wall raised to 14 m and run 2 m past the open front: no spill, upper wall all shade. qa pass (0 fail, 1 warn:
   SKY IN FRAME verdict), value_register ok (mid 0.390, near black 0.201, grey mid 0.005, vivid 0.695).
   Motion probe: ok, changed_share 0.0175, unrigged [], weak [].
Self score 7.3. Stopped at six renders.

## Still weak (what to do next)
- the upper wall behind the type is now one plain shaded field (a critic may call it an empty field); a window
  patch on the back wall above the board (az nearer -40) or a lower look would put the type over something.
- the letter page on the student desk is invisible; light it or drop it.
- the giant desk is seen from below its top, so its desk-ness rests on the legs and the plum edge.
- the sheet's floor tail sits in shade and reads lilac and flat-ish.
- foreground floor bottom left goes deep violet (near black 0.20 of the frame, limit 0.25).
