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

## Rework round (r1 findings: r1-slide-01.json 6.4, flow.json craft 7.0)
Fixes asked: sheet flat card square to lens with sticker bars and a plank curl; student desk too deep to sell the size;
thin desktop; bare wall behind type; fold changing colour.
What changed (all in the slide, chassis untouched):
- The chassis enlarged_sheet is replaced by an in-file sheet with real thickness: a centripetal CatmullRom profile
  (on the top, over the walnut lip, a soft J drop, flat on the boards, a loose roll), front, back and edge meshes,
  front/back offset by computed normals (TH 0.0026 desk units). Ripple and turned corners on the drop only. Printed
  front (ink bleed halo, fibre dropout, paper tooth bump), back the same cream with the print showing through at 0.07,
  so the roll's outside reads as the back of the same paper. Soft violet contact decal under the floor run.
  Checks: sheet never below the floor, never inside the desk's front face (throws).
- Desk turned rotation.y -0.2 (about 25 degrees off the new lens, face toward the windows), position (-0.58, 0, -1.95).
- Desk edge swapped to a worn walnut material (pale wear on the front arris) plus a 0.056 unit walnut slab under the top.
- Camera now [0.6, 1.0, 3.4] look [-0.6, 1.3, -1.6], fov 48. Board BY1 2.08 so the map case clears the dek (check).
- Student desk at (0.82, 0, -0.78) yaw 2.5, beside the giant's front leg, cropped by the right edge; check throws if its
  top is not under the giant's book rack.
- Act: 'sheet-roll-lift' fn rebuilds front, back and edge each frame (roll lifts, zero at t 0), plus branch, pull rings, dust.
Renders this round: 5 counted (2 failed on the board-vs-dek check). Render 3 found the front/back winding swapped (the
print showed only at 0.07); fixed.
Final: qa pass (0 fail, 1 warn SKY IN FRAME verdict), value_register ok (mid 0.391, near black 0.214, grey 0.003,
vivid 0.680). Probe ok, changed_share 0.0158, unrigged [], weak [].
Self score 7.8.
Still weak: the upper wall behind the type is still one plain shaded apricot to plum field (no light event there);
the sun patch on the sheet clips near white across the middle bars; the roll's far end is cut by the left edge.

## Round 3 (r2-slide-01.json 7.5: student desk reads 1.5x not 2x; bare blotchy upper wall)
Renders this round: 5 (the brief's cap).
1. Student desk moved from (0.82,0,-0.78) to (0.98,0,-1.2), the giant's own depth (new check throws if it is more than
   0.35 m off the giant's front right foot depth). At 432 px its top now sits at about half the giant's top, and the giant's
   front right leg reads top to glide on its own. Also: lime plaster back wall (fine grain + trowel sweeps in a bump map,
   txSurface false, replaces the mottled wall), an oak picture rail with two brass hooks and empty wires, solved so it projects
   above the kicker (check throws if it reaches the hook). Windows raised to HEAD 5.1 with a transom: sun patches climbed
   behind the type. qa FAIL, 4 "text struck by a drawn rule" (patch top edges through hook line 2 and the dek).
2. HEAD 6.6, horizontal sash bars noCast: tall vertical stripes up the wall. qa FAIL, about 20 strikes.
3. HEAD 9.5, seat a 0.56 fade 150: stripes full height, look excellent. qa FAIL, same strikes.
4. Four upright muntins per window (five lights across). Same strikes: the forward windows' casters sat outside the
   key's shadow box, so they cast no shadow and left one wide lit block.
5. Shadow box rigSpec 11, target [-1.6,2,-1.6]: the muntin blades now show across the whole wall. qa still FAIL, same list.
WHY THE STRIPES FAIL: qa.canvas_rules counts a row of a line box as a "rule" when one contiguous run of at least one em
differs from the box's median grey by more than 28. Behind the type, lit plaster sits near grey 105 and shade near 47 even
under the seat, so any lit or shaded run wider than an em trips it. To pass, the sun to shade difference behind the type
has to be under about 28 grey, or every lit and shaded run has to be narrower than an em of the dek (about 60 px at 2x).
SHIPPED FILE (not rendered as a still, renders used up): r2 lighting and windows restored exactly (HEAD 3.62, one
upright, rig 8 at [-0.8,0.8,-1.0]), plus the student desk move, plaster, picture rail and seat a 0.56. Syntax checked, and
the motion probe loaded it with no errors (so every check in the page held): ok, changed_share 0.0158, unrigged [], weak [].
The striped version is kept at out/2026-12-29/work/tmp/slide-01.r3-stripes.html (render 5 state).
Next artist: take the stripes version and cut the wall contrast behind the type only (e.g. a lower back wall albedo with a
warm emissive lift, or a soft shade pulled half down so the light is dimmed above the sill line), then render and check
the strikes.
