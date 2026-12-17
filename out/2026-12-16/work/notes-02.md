# Frame 2 notes, THE ROAD THROUGH TIME (artist round 1)

## Concept (concepts file: out/2026-12-16/briefs/slide-02.concepts.md, concept 1)
The road is the calendar. A one way pair of arterial lanes, raked high view, runs from 2010 at the upper left (far)
to the decision at the bottom right (near). Its lane line is exactly FIG.skip_lines thermoplastic skips, one per year,
grey and worn (wear 'worn', colour lerp from #c4bcc8) at 2010 to bead white (#F4F1EA) at the decision. The one Falcon
(CH.POLE, state on) stands on the near verge at the FIG.flock_since skip, lens in CH.accentMat() plus three additive
accent glow sprites at the lens only; its long shadow runs across both lanes. Crape myrtles (bloom false) on the median,
yaupon/boxwood mounds on the near verge. Years are .lab.plain DOM pills from FIG on the median side of their skips.

## Camera and light
- txthree, perspective fov 26, camera 50 m past the last skip, 60 m up, 45 m to the near side, CH.aim puts the middle
  skip at (470, 640). Projected: skip0 (116,293), last skip (1045,1203), pole base (587,928), lens (588,860).
- Own key for this frame: az 25, el 15 (bespoke light override), CH.KEY_SCALE 1.45, fog W.fogDensity*0.25.
- TXT.sky('v2watch') is called but no sky is in frame: qa warns "NO SKY IN FRAME" (warn only). Brief asked sky mostly out of frame.
- TXT.ground lawn #5e8a3a, own asphalt slab (CH.ASPHALT roundedBox), gutters and curbs, edge lines as long pavement_bars
  (white near, yellow median side). No kit `road`: it draws its own dashes, which would break the one skip per year count.

## Checks in code
- exactly three FIG keys; flock index = flock_since - alpr_since inside the run; years of skip 0 and the Flock skip equal FIG;
  skips drawn === FIG.skip_lines else throw. Pills: textContent from FIG, inside the 64 px frame and off the type, else throw.

## Type
Low left, 4 lines (fit 50 to 62) over the near verge, dek under it (data-follow 20), CH.seat a 0.5. Pole stands just right of it.

## Renders (successful looks: 6)
1. fov 38 low camera, road tiny in pink fog, skips unreadable.
2. long lens near side, road diagonal: qa refused pill '2010' struck by a curb edge; lawn brown.
3. road shifted up, sidewalk removed: value_register refused vivid 0.162.
4. flipped camera to the decision end (pole near, past far at upper left), key az 25, brighter lawn: qa pass, vivid 0.59.
5. lawn toned to #5e8a3a, hook narrowed; lens glow too faint.
6. lens glow 5.5 / 2.2 / 0.8 m additive sprites, point light removed (no accent spill). qa WARN 0 fails, value_register ok.

## Still weak
- The pole is about 70 px tall at 1080 and the lens glow reads more pink white than dusk gold after the grade.
- No sky or horizon; the lawn field is large and generic, so the top right quarter is just grass and tree shadows.
- Next: a tighter camera on the last six skips with the early skips receding, or a car in the lane for scale.

## REWORK round (critique r1-slide-02.json 5.6, gates-02.md print_ban NO SKY + lens colour)
Kept concept 1 (road as calendar), rebuilt the camera per the critique.
- Camera: FOV 15.5 (vertical), 3.0 m up, 18.4 m short of the 2010 skip, over the far lane (z -2). CH.aim puts the road's
  vanishing point (a point 3 km up the lane at eye height) at screen (300, 318), so the horizon and v2watch sky fill the top
  quarter. Long lens stacks the years. Projected (1080 space): skip0 (835,1118), 2022 skip (456,551), last skip (426,506),
  pole base (877,550), lens (871,323), pole top (878,213): pole about 0.25 of frame height.
- PITCH 3.8 m, skip length 2.2 m (both illustrative). Each skip is 7 pavement_bar fragments: 2010 era fragments drop out
  (share 0.5 falling to 0 by t 0.45, a dark paint ghost box where gone), cracks 6 cm falling to 4 mm, colour lerp
  #8e8598 to CH.PAINT (pow 0.7), wear worn under t 0.5. Check: skips.length === FIG.skip_lines, each skip keeps a piece.
- Road 2400 m long to the horizon; past the decision skip the lane is unmarked. Asphalt CH.ASPHALT lerped 0.2 to #9a80b4
  (at 0 the frame was 0.278 near black and refused).
- Key az -55 el 14 (close to the spine's -70/14), KEY_SCALE 1.5, fog 0.55 of world. Pole shadow reads as a thin line raking
  across both lanes beyond the 2022 skip.
- Falcon: yaw -2.05 (lens back down the lane at the camera), face -1.3; lens = userData.lens or the r 0.019 cylinder,
  CH.accentMat(), scaled 1.7 in radius. All three additive accent glow sprites REMOVED (gate: no tinted glow).
- Streetlight removed, trees thinned to three far up the verges, three shrubs at the pole's foot, grass scale 0.35 to 0.6.
- Pills seated beside their own skips on the far lane side (2010 26 px off, 2022 14 px off), safe frame and type checks kept.
- Type unchanged in position: low left, foot 1180, now over quiet far-lane asphalt.
Renders this round: 4. R1 near black 0.278 refused (dark asphalt). R2 lighter asphalt, FOV 15.5, streetlight gone: pass.
R3 key el 14 az -55, shadow now reads. R4 asphalt toned back (0.2): qa WARN 0 fails (2 console warns: the FRAME02 probe
line and SKY IN FRAME), value_register ok (near black 0.011, vivid 0.857, grey mid 0.011).
print_ban: the date-level run reads out/2026-12-16/render/render_report.json, which still holds the round 1 render of this
frame (NO SKY). Checked against this frame's own report copied to out/2026-12-16/tmp/pb02: "clean". The deck render must be
refreshed for the date-level print_ban to clear.
Still weak: the lens is a small dot at feed size (the accent may stay under 0.002 of the frame; honest scale); the pole's
shadow is a thin line, not a broad band; asphalt is a smooth candy violet with little aggregate at 1080.

## REBUILD round (concept 2, THE ASPHALT CORE), new artist
Built concept 2 from the concepts file as a new slide-02.html (TXT.studio, tone watch; no TXT.sky call any more).
- Subject: a sawn HALF core (flat cut face in z = 0 toward the camera, half cylinder shell behind, half disc top), radius 0.55 m,
  a 0.2 m crushed limestone base, then FIG.skip_lines courses of 0.072 m, one per year from FIG.alpr_since (thickness illustrative).
  Face and shell are canvas paintings (CH.canvasTex): per course plum colour #6e4f86 to #3a2752 with alternate courses +/- lightness,
  sawn aggregate polygons, tack coat seams, a darker wider seam at the 2010 course, hairline crazing in courses before the Flock year,
  faint saw arcs, and a dark sleeve where the pole runs through the courses after 2022. Materials named *-asphalt-core-* (txSurface concrete).
- THE SKIP LINES: on top of every course, the section of that year's thermoplastic skip line (roundedBox, 0.26 wide, 0.02 tall at
  the top, protruding 2 cm), colour lerp #9d90a8 to CH.PAINT, 3 fragments under t 0.55, 2 to 0.8, then whole; the 2026 line also
  runs back across the top as a bead white dash. So the reader counts 17 white dashes stacked up the cut, worn at 2010, fresh at the
  top. The dek's sentence ("each skip line on this road stands for one year ... spacing illustrative") stays TRUE: each skip line in
  the picture is one year; the course thickness, the Falcon's scale and the core are illustrative. One caveat for the critic: real
  overlays are not laid yearly, so the courses themselves are a device; the dek speaks of skip lines, which is what is counted.
- The Falcon: K.make('plate_reader', CH.POLE + state on, yaw -0.42, face 0.75, footing true) scaled 0.34, standing at x 0.17 on the
  top of the FIG.flock_since course, its pole half proud of the cut face through the later courses. Head scaled 2.2 (offset 0.31),
  lens scaled 2.0, the IR ring hidden under it.
- ACCENT: the lens uses a clone of CH.accentMat() (toneMapped false, same name) with input colour #C69779. Measured: plain
  CH.accentMat rendered #FA935B after TXDECK.finish (15.8 Lab off #E0956A); the compensated input renders #E59874, 3.9 Lab off, inside
  layout_check's 12. Its coverage on this frame is 0.0002 of the thumb (a lens is small); the deck's 3-of-9 presence rides other frames.
- The studio's default watch floor graded to peach within 6 Lab of the accent and covered 21 percent of the frame as "accent"; the
  sweep floor is now lilac #c8a0c8 (accent coverage 0 apart from the lens). Shadows read violet.
- Camera: fov 30, from (-0.6, 2.75, 6.3), CH.aim puts (0.1, 1.2, 0) at screen (752, 690). Key az -50 el 50, KEY_SCALE 1.25, rigSpec(W, 9, 4096).
- Type: left column (hook left 76 top 190 width 400, fit 50 to 64, 4 lines; dek 390 wide, data-follow 24), beside the tall subject.
  CH.seat hook+dek a 0.4 fade 190, dek again a 0.26. Pills .lab.plain from FIG, 20 px left of the cut face at their course centres.
- Checks: three FIG keys; Flock index inside the run; years of course 0 and Flock course equal FIG; skip lines drawn === FIG.skip_lines;
  course years run one per year; pills inside the safe frame and off the type; core clear of the type column; lens inside the frame.
Renders: 1 failed (core struck the type column, shifted right). R1 candy pink cake, slivers lost in speckle. R2 darker plum courses,
bigger slivers, pole sleeve, chips removed, camera higher: reads. R3 raked key, duller stones. R4 key el 50, course alternation, dek
seat (contrast warn gone). R5 floor violet (accent coverage fix) then lilac plus compensated lens: qa WARN 0 fails (1 warn: ROOM IN
FRAME verdict), value_register ok (near black 0.011, grey mid 0.001, vivid 0.945).
print_ban: the date-level run still reads the stale out/2026-12-16/render/render_report.json (the road version, NO SKY). Against this
frame's own report copied to out/2026-12-16/tmp/2026-12-16 (dated dir, so the studio counts): "clean". The deck render must refresh.
Still weak: the seat tint shows as soft violet patches on the lilac sweep; the lens is small (about 22 px) and reads peach more than
lit; the core face is lit flat, little raking relief on the aggregate; lower left is empty lilac.

## Gate repair round (2026-12-17), road concept kept
Backup: out/2026-12-16/tmp/keep/slide-02.pre-gate.html (deck render pre-copy kept beside it).
- DETAIL (0.22 -> 0.32): asphalt albedo is now a 4096x4096 canvas on a 6 m tile (chip seal aggregate, coarse stones long in x so the
  rake reads them round; mipmaps off because SwiftShader's mip pick smeared the raked road), plus a transparent wear sheet
  (PlaneGeometry at y 0.0802, polygonOffset, txSurface false) on a 48 m tile: mottle, polished wheel paths, oil strips at lane middles,
  crown paving seam, meandering crack sealant, three saw cut patches with sealed seams, ravelled spots. Gutter pans and curb carry a
  concrete canvas with tooled joints at 2.2 to 3.3 m irregular spacing and stains; curb inlets (dark throat + apron) every ~34 to 41 m.
  Asphalt lightness hsl.l +0.17 (at +0.12 near black was 0.254, refused).
- ACCENT (0.0003 -> 0.0029, renders #E39773, 5.7 Lab off #E0956A): lens material is a clone of CH.accentMat at #C69779 (grade
  compensated), plus a solid core glow sprite (same colour, toneMapped false, size 1.8 m) 0.45 m behind the lens, depth tested so
  the head reads in front of it. Nothing else gold. Left edge line changed to worn pale yellow #d9cf9e (critic r2).
- Gates: qa pass (0 fails, 2 warns: FRAME02 debug log, SKY IN FRAME verdict), value_register ok (near black 0.177, grey mid 0.011,
  vivid 0.854), layout_check --require exit 0, print_ban clean. png + report entry copied into out/2026-12-16/render.
Still weak: near field aggregate reads blocky at 1080; the glow reads as a sun disc behind the head more than a lens; no long pole
shadow across the later skips yet (critic r2 fix 1).

## Flow repair (one change: foreground at native resolution), 2026-12-17
- Backup: out/2026-12-16/tmp/keep/slide-02.pre-flow.html. Renders in out/2026-12-16/work/flow-02 (4 renders).
- ROOT CAUSE of the blocky foreground: TXT.roundedBox keeps BoxGeometry's grid UVs while squeezing the edge bands into r, so the slab's top face used only the middle ninth of every map (9x magnified). Fixed with planarUV() on the slab, gutters and curbs. Worth a MACHINE_QUEUE entry: any mapped roundedBox has this defect.
- Asphalt albedo now a 2.4 m square tile at ~0.6 mm/texel of round shaded stones, mipmapped (LinearMipmapLinear, aniso 16).
- Wear sheet now 24 m tile on 8192x2048 (~3 mm/texel); saw cut patches deleted (the four flat dark plates); added ravelled pits and tyre polish streaks for mid-scale detail.
- Lens: 1.8 disc replaced by a 1.3 sprite with a near white core, accent body to 0.7 radius, short fall off (map carries colour, sprite colour white).
- Measured (scratch run out/2026-12-16/tmp/lc02): detail 0.26 (was 0.32 with the blocks; 0.23-0.24 before the mid-scale wear), accent 0.0026 (was 0.0029). SKY IN FRAME printed. Render warnings 0.
- Still weak: bloom is ~half the old size, not a third (accent floor); the wear blobs still smear slightly in depth; skips near 2010 faint at feed size.

## Panel rework round 2 (critique tmp/panel/panel-r1-slide-02.json), 2026-12-17, road concept kept
Backup: out/2026-12-16/tmp/keep/slide-02.pre-panel2.html. Renders in out/2026-12-16/work/panel2-02 (6: baseline + 5).
Camera search scripts: out/2026-12-16/tmp/r02/{cam3.py,show.py,search.py} (pinhole model, matches the render to a few px).
- CAMERA REVERSED to fix countability and pole size: the long lens up the lane stacked the late skips. Physics: a near pole
  and an even skip pitch only coexist with the camera past the decision looking back. Camera (skipX(16)+16.3, 9.5, -9.8),
  FOV 32, CH.aim puts skip 8 at (690, 660). Road runs bottom left (2026, bright) to upper right (2010, chalky) into the haze;
  horizon at y ~120. Projected: 2010 (911,424), 2022 (~480,800), 2026 (~92,1133), pole base (918,853) top (935,486) = 367 px.
  Code check throws if any two consecutive skips fall within 18 px on screen.
  Note: the integrity judge asked for worn near / bright far; this view has worn FAR. Value step is kept (#b7adbd -> CH.PAINT).
- PITCH 2.4 m, SKIP_L 1.3 (illustrative). Every skip a whole pavement_bar (t 9 mm, sharp shoulder); 2010..2017 carry one
  transverse crack (5 cm falling to 0), wear 'worn' under t 0.35. No dropouts or ghosts.
- KEY az 180 el 26: the Falcon's shadow runs straight across the near lane, its solar panel shadow lands on the far lane at
  the 2022 skip. That shadow is what ties pole to pill.
- ASPHALT: root cause of the blocky foreground fixed (planarUV on the slab, gutters, curbs: roundedBox grid UVs squeezed the map).
  Albedo is a 2048 canvas on a 2.4 m tile of round shaded stones 4 to 22 mm, mipmapped. Wear sheet kept, saw cut patches deleted.
- LENS: glow sprite (sun disc) removed. Lens glass in a clone of CH.accentMat at #C69779, a 1.5 m x r 0.44 open cone along the
  lens axis (alphaMap solid to 0.42, gone at 1.0), a 0.22 opacity sleeve 1.45x wider, and a 0.22 m warm white core sprite on the
  glass. Lens yaw 0.62 (aimed across and up the lanes at oncoming traffic).
- FURNITURE BLOBS: own develop (no CH.develop) so the chassis' round seats behind kicker/counter are not drawn; instead a
  multiply violet gradient over the top 230 px (keeps chroma). Site line and claim ids keep CH.seat a 0.45 fade 90.
- TYPE: upper left over the far verge lawn, hook left 76 top 204 width 500 (4 lines), dek width 380 follow 20. Seat a 0.3 fade 220.
  Pills: 2022 on the far-lane side of its skip (-14,-46), 2010 left of its skip (-70,-26) clear of the pole head.
- Sidewalks tried (render 4) and removed: both struck type (qa FAIL: walk edges through the dek and the site line).
- Lawn #4c7e34, fog 0.32 of world.
Gates, final render: qa pass WARN 0 fails 1 warn (SKY IN FRAME verdict); value_register ok (near black 0.037, grey mid 0.218,
vivid 0.603); layout_check --require on a scratch copy of the deck (tmp/r02/lc) exit 0: slide 02 detail 0.33, accent 0.0032.
The deck render dir out/2026-12-16/render still holds the old slide-02.png; the showrunner refreshes it.
Still weak: the accent cone reads as a flat graphic fan, and its halo sleeve shows a second hard edge (try a radial alpha
across the cone or drop the sleeve); far lawn behind the type is a flat olive haze; sky is a thin 120 px band.

## Panel rework round 3 (critique tmp/panel/panel-r2-slide-02.json), 2026-12-17, road concept kept
Backup: out/2026-12-16/tmp/keep/slide-02.pre-panel3.html. Renders in out/2026-12-16/work/panel3-02 (5: baseline + 4).
Camera search: out/2026-12-16/tmp/r02/{cam5.py,search7.py,search8.py} (pinhole, scores pole-to-skip screen tie perpendicular to the road).
- FACT FIX: camera now stands over the crown past the decision looking straight back down the lane: CAM [skipX(16)+21.1, 11.4, 0.3],
  look [CAM.x-42.5, 0, -4.0], FOV 34.8 (TXT.frame, no CH.aim). The road runs up the frame, so cross lines run level: the Falcon base
  (x skipX(FIG.flock_since-FIG.alpr_since), near verge) sits on the same screen row as the 2022 skip. Code throws if the pole base and
  the Flock skip differ by more than 24 px in y. Key az 180 el 20: the pole's shadow runs straight across both lanes through the 2022 skip.
  Lower and closer cameras were measured and rejected: the far skips stack under 6 px (not countable).
- Skips: PITCH 2.45, SKIP_L 1.0 (wider gaps), bar width 0.26, OLD colour #d6ccd0 (brighter far dashes). Separation check now 15 px
  (model: 17 px at 2010, 101 px at 2026).
- Pills pinned to their own skip: 2022 12 px right of its dash on the dash row (between the dash and the pole), 2010 12 px left of its dash.
- BEAM: the flat wedge and its hard sleeve are gone. Two nested open cones (3.4 x r0.95 halo, 3.0 x r0.6 core), MeshBasic accent with
  per vertex alpha = |n.v| from the fixed camera (soft silhouettes) times a fall off down the length. LENS_IN #c6966c (renders within 12 Lab).
- Lawn #735868 (dusty mauve rose, toward the violet shadow); trees moved to the far verge (left); furniture seat blobs on site line,
  claim ids and pills removed (footWash only); top multiply wash deepened (kicker contrast warn cleared).
- Type: upper right over the near verge lawn, hook left 556 top 150 width 452 (fit 46 to 56, 4 lines), dek left 558 width 420 follow 18.
Gates final: qa pass WARN 0 fails 1 warn (SKY IN FRAME verdict); value_register ok (near black 0.072, grey mid 0.002, vivid 0.940);
layout_check on scratch deck tmp/r02/lc: slide 02 detail 0.30, accent 0.0027 (exit 1 is deck level: accent on under 3 frames, other slides).
The deck render dir out/2026-12-16/render still holds the old slide-02.png; the showrunner refreshes it.
Still weak: 2010 to 2014 dashes are 6 to 8 px ticks near the horizon (countable at 1080, marginal at 432); lower right lawn is quiet but
plain; the lawn is a uniform mauve with little mowing pattern.

## Gate repair r3 (critique tmp/panel/gate-r3-slide-02.json), 2026-12-17
Defect: canonical layout_check detail 0.23 (< 0.25); the flat cells were the two lawns (fine tufts average out at the 540 px probe).
Fix, one block after TXT.ground: a turf albedo overlay ("dl02-turf-0/1", MeshStandard, transparent, txSurface false, y 0.012,
polygonOffset) on both verges from z = +/-(HALF + 0.9) to +/-120, x -900 to CAM+60, a 2048 canvas on a 9 m world tile: light-only
mower passes (1.5 m), 1000 dark St Augustine clumps (alpha 0.28), 1100 bleached runner patches (alpha 0.5), 10 small caliche spots,
90000 blade tufts. Overlay lightness is lawn hex L + 0.2 so the lit lawn keeps its level (a darker overlay dropped the paper under
the site line to 44 and qa read the near curb under "tex" as a strikethrough; at +0.2 qa passes). footWash unchanged (a 0.38 h 190).
Tried and dropped: 40 large caliche discs (read as polka dots), dense overlapping clumps (averaged flat, 0.24).
Gates: canonical render out/2026-12-16/render/slide-02.png; layout_check --require exit 0, slide 02 detail 0.35, accent 0.0027, no
slide 2 problem. artist_look (work/gate3-02): qa pass WARN 0 fails 1 warn (SKY IN FRAME verdict); value_register ok (near black
0.071, grey mid 0.001, vivid 0.943). Renders this round 7 (4 canonical, 4 artist_look counted together, small steps).
Still weak: lawn mottle is a repeating 9 m tile (visible as a faint repeat far up the verge); the site line still sits over the curb edge.
