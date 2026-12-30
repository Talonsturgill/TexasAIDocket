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

# Round 1 rework (rework artist)
Findings: critic 6.3 (stamps translucent pink so charts showed through; two shadowed stamped windows read as unstamped;
grid read as app icons on a void from too high), gates-r1 (dek 4.0 and src 4.5 worst-point contrast).

## What changed
- MARK: drawMark rewritten. One opaque wet plum block (#4a1c70, rim pooling, centre thinning), blank sun and hill knocked
  out to bare card colour, tiny register offset/rotation, voids and splatter per thump. Fully hides each chart. Stamped faces
  MeshPhysical roughness 0.42 clearcoat 0.35 (wet ink).
- BOARD: 5 x 4 (COLS 5), windows 82 x 61 mm, pitch 97 x 78 mm. HERO = NW-1 (near row, right end), board YAW 0.62 so the
  hero is the board's rightmost corner on screen and the stamp above it hides no window. SS 2.1, HOVER 0.032.
- CAMERA: low raking, fov 34, D 1.55 from board centre, pitch 28 deg, CYAW 0, board centre aimed to (500, 975).
- LIGHT: az -155 el 58, KEY_SCALE 0.28, spot pool on the same bearing (atan 0.42/6, penumbra 1) centred near the hero;
  studio env 0.42 hemi 0.34 at y -0.2. The stamp's long cast runs down right across the felt, off the board; the die's cast
  touches only the hero's front.
- WORLD: mustard felt blotter (sheen) 6 x 6 m running past every edge, oak desk under it (not seen). Tried oxblood side
  rails and a near-edge leather welt: at this camera both receding lines crossed the dek (qa "rule crosses glyph band" FAIL)
  and the welt clipped the board, so they were removed. Ink pad tin moved to the left between dek and board, with a hinge
  pin and an inner lip on the lid.
- DEVELOP: far-field blur (12 px device, gradient to y 780 css) with the stamp masked out, so the far felt goes soft and
  the stamp and board stay sharp. Type seat a 0.5 fade 200.
- Hero relief bars taller (7 to 14 mm).
## Renders (rework): 5 counted + 1 failed (window check, camera too close) + 1 final check render
Final: qa WARN 0 fails 1 warn (ROOM IN FRAME verdict only, contrast warns gone); value_register ok (grey mid 0.013,
vivid 0.678, near black 0.005). Motion probe ok, changed_share 0.0428.
## Still weak
- The far felt above right of the stamp is a plain mustard field; the seat behind the type still reads as a brown patch.
- No leather holder or oak edge visible (removed, see above).
- The ink pad at left floats a little, its lid a dark slab; stamp knob silhouette shows lathe facets.

# Round 3 rework (r2 critic 6.8: blank desk void + brown plate under type; tray of icons, stamp idle, faceted knob, floating pad)
Safe copy before this round: out/2026-12-29/work/tmp/slide-06.r2-before-r3.html (also work/r2/).
## What changed
- WORLD: holder now square to the camera. An oxblood pebble-leather head rail (patina blotches, rolled welt, saddle stitch
  and gilt double tooled line on a clear decal along its front) placed FROM THE TYPE: its front edge sits at
  hook.bottom + 0.34 of the hook/dek gap (dek data-follow 22 -> 46 so the edge never strikes a glyph). The leather runs on
  3 m past the frame top; a strip of oak desk shows above it. Felt rebuilt as fibre (52k curled hairs, bump 1.4, sheen),
  worn lanes, tucked under the rail with an occlusion strip. Four dried plum ink spatter decals (placed by screen ray).
  A mustard hex pencil (cedar cone, graphite tip, brass ferrule, coral eraser) lies on the leather right of the headline.
  Far blur removed (it was killing detail). Hook seat a 0.1, dek seat a 0.4 (was one 0.5 wash on both).
- CAMERA: FOV 34 -> 28 (narrower so the desk horizon leaves the frame; the code throws if the top ray is not below
  horizontal), D 1.86, pitch 27, aim (482, 985).
- LIGHT: az 172 el 54 (back, slightly right), KEY_SCALE 0.17, spot x1.15 radius 0.46: the die's and block's cast lands on
  the last chart and the board's near margin, the knob's long cast falls forward onto the felt. Lamp falls off toward the type.
- STAMP: HOVER 0.032 -> 0.02, nudged 10 mm back so the hero's front shows under the die. Knob lathes rebuilt from a
  SplineCurve through the kit profile, 160 sides: no facets.
- MARKS: die 0.84 x 0.82 of the window, ragged ink rim, wet mottle; stamped faces roughness 0.58 clearcoat 0.12
  specular 0.45 (the back light was glinting them pale lilac at clearcoat 0.35).
- CARDS thicker (CT 4.2 mm, board 6.5 mm). INK PAD: lower (dek bottom + 150) with a radial contact shadow under the tin.
## Renders: 5 counted (+1 failed window check)
Final: qa WARN 0 fails 2 warns (ROOM IN FRAME verdict; worst-point contrast 4.4 on the dek, box mean 5.5).
value_register ok (grey mid 0.008, vivid 0.821, near black 0.005). layout detail measured with layout_check's own
detail_fraction on the storyboard rect: 0.370 (r2 frame 0.228). Motion probe ok, changed_share 0.0411.
## Still weak
- The leather band right of the headline is a broad plain plum field; the pencil reads only as a thin line at 432.
- The stamped grid still has some app-tile flavour from this height; a lower camera would need the type moved.
- Dek worst-point contrast 4.4 (warn).
