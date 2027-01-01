# r2-notes-02, round 2 rework of slide 02 (concept 1 kept: THE BAND AS A RULER)

Findings fixed in one pass (r1-slide-02.json, score 6.4; flow.json names no slide-2 fix):
- band read as a road across a snowfield -> the band now lies coiled in a loose flat spiral (about 2.7 turns, 5 mm between loops,
  tail in the middle) with its snap end peeling off the outer loop and running at the lens, lower right. Path built in the slide:
  Archimedean spiral (R0 32 mm, pitch 31 mm) + cubic Bezier lead to P0, total length bisected to LEAD + 3.2 mm * FIG.law_days + TAILR.
- bed made a bed: cobalt cotton blanket hem (heightfield, rounded 10 mm edge, stitched double hem, folds running in, jersey knit bump)
  over the lower left, in the curtain's shade; type sits on it. Linen folds rebuilt at macro scale (34 ridges, soft shoulder + crisp
  crest profile), finer weave.
- gate: accent -> ember line is MeshBasicMaterial toneMapped false #FF5A1F, 10.4 mm wide; ticks ruler style from one edge (52%,
  tenths 92%) so an unbroken ember stripe runs beside them.
- gate: detail share -> blanket knit + folds, linen folds, the coil fills the middle band.
Camera: perspective fov 50, CAM [0.03,0.2,0.15] LOOK [0,0,-0.07] (20 cm off the sheet, about 40 deg down). Key az -78 el 21, curtain
top 0.97 m (shade edge about x -0.09). Seat a 0.26 fade 150 (was 0.42, the "blurred slab").
Projection plan: out/2026-12-31/work/s02b/proj2.py. Previous slide kept at out/2026-12-31/work/s02b/slide-02.r1.html.

## Renders
1. (render-02b) coil + lead, blanket lower-left diagonal. Reads as a wristband at once. Lead curled back over the outer loop
   (spiral wound the wrong way); hook sat over the coil. qa FAIL site contrast. accent 0.043 at #FA4F20 (dE 6), detail 0.44.
2. spiral mirrored, outer end on the coil's right heading at the lens, straight lead; camera LOOK z -0.05. qa FAIL: "text struck by
   a drawn rule" on the hook, a false rule from the blanket's diagonal edge splitting the line band (half cobalt, half linen).
3. blanket now across the whole foot of the frame (hem on screen y 750 to 800), band drapes over it (running max+mean closing of the
   blanket height under the strap), LOOK z -0.04, furniture seats on site and src. qa WARN 0 fail (kicker 3.8, counter 3.6
   worst-point), value ok (vivid 0.64). accent 0.032 #FA4F20 dE 6. Weakest: blanket reads as a smeared flat blue field.
4. blanket folds (13 seeded ridges) + anisotropy: qa FAIL "text struck by a drawn rule" on the dek lines; high-contrast fold flanks
   behind the dek made long off-paper runs. -> big folds moved right of the type (round the lead), small creases behind the type.
5. qa WARN 0 fail (top-loaded warn: bottom third less craft). Blanket still a streaky smooth blue: knit V loops too small to survive
   mips, slub lines made vertical streaks. -> chunky knit redrawn (16 px lozenge V stitches, UV x12, cell about 2.6 mm), lighter
   cobalt 0x4680dc, bumpScale 2.2, big folds taller.
6. chunky knit reads as cloth, folds gather round the snap. FINAL. qa WARN 0 fail (dek worst-point 4.4 vs 4.5, box mean 5.9;
   console "ROOM IN FRAME" verdict). value_register ok (median L* 59, grey mid 0.001, vivid 0.65, near black 0).
   accent: coverage 0.032 at 216x270, nearest #FA4F20, dE 6.0 (line is MeshBasicMaterial toneMapped false). detail_fraction 0.57.
   Self score 8.0. Still weak: knit a touch uniform; ember stripe is flat unlit ink; far linen soft under fog; dek contrast 4.4
   (raise the type seat a from 0.26 to about 0.32 if a later round touches it). Motion: acts days-counted (tick glint wave),
   ember-line (colour breath), curtain-breeze (swing); probe run after render 6, see render-02b/plate.
   Motion probe after render 6: ok, changed_share 0.0591, unrigged none, weak none.
