# Frame 07 notes (first build, 2026-12-23)

## Concept (concept 1 of runs/carousel/2026-12-23/briefs/slide-07.concepts.md)
A long-lens macro of a violet anodized microscope stage. Behind: the aspirate slide (chassis glass_slide, smear, frost) lying whole,
with a navy wax-pencil tick on its ground-glass frosted end = the sample-level call. In front, clipped over the lit aperture: a stage
micrometer (chassis glass_slide, no smear) carrying two satin-steel-railed channels of 100 graduations (60 mm scale, shared graduated
enamel strip between them), each filled by a turned cyan anodized rod to FIG.map50_pct (back) and FIG.f1_pct (front), with a steel
rider whose hairline sits at the rod end. Same hue, same intensity for both rods; no dial, no red, no gold (gold is cells only).
Chosen because it reads as "whole vs almost whole" in a second, with no invented count. Unlike frame 6 (ortho slide boxes) and frame 8 (clay map relief).

## Camera and light
Perspective fov 16.5 from [0.34, 2.85, 3.55] at [0.02, 0, 0.35] (about 38 deg down, near-parallel long lens). Scene at 10x true
size (S = 0.01 per real mm) so lights, shadows and the surface pass behave. Key az -48 el 40 at CH.KEY_SCALE 0.55, plus CH.pool
(radius 0.62, i 3.6) over the slides. TXT.studio far below (y -2.2) for the environment only; never in frame.

## Type
Hook bottom left (left 72, top 772, width 900, 2 lines, fit 74 to 96), dek follows 26 px under it, over the plain lower half of the
stage plate. Seated with CH.seat a 0.42 fade 170; furniture seats a 0.32.

## Checks in code
Each FIG share is checked 0 < v < 100; each rod's geometry x extent must equal TRACK_L * pct / 100 to 1e-6 (throws otherwise).
Exactly two rods. No numeral in the art (ticks only, no digits).

## Motion (TXT.act)
Riders run out from graduation 0 and stop at the score (fn), rods glow as they are read (fn on emissive), condenser lens blinks
(blink). t = 0 is the rest pose (riders at the reading, no glow).

## Renders
1. Rod check threw: extrude bevel grew the rod by 2x bevel. Fixed.
2. Reads, but flat electric blue field, rods read as UI progress bars, clip leaves ran off frame, knob off frame.
3. Rods turned capsules, central graduated strip, rails/clips; plate still electric blue; chrome reflected peach (looked gold).
4. Matte violet plate with brushed map, key lowered + pool; satin steel. Brush streaks too coarse (qa flagged a rule in the dek).
5. Fine brushing, aqua glass edge rings on both slides, low-dome clip caps, screws removed.
6. Steel darkened and bluer, edge glass saturated, furniture seats lighter. Final still.

## Still weak
- Spring clip leaves are plain extruded ribbons; read a little toy-like.
- Lower half is a plain violet plate under the type (qa top-loaded warn, not a fail).
- The white frost square with a tick could read as a checkbox icon to a stranger.
- Gates (render 6): qa pass, fails 0, warns 2 (top-loaded composition; ROOM IN FRAME verdict). value_register ok (vivid 0.888, near black 0.000, grey mid 0.002).

## Motion plate
First strict run was killed by my own 900 s timeout after writing an mp4 but before its verdict. A second strict run (log
out/2026-12-23/work/render-07/plate.log) was still rendering when the coordinator stopped plate re-runs (GPU contention); left to
finish or time out, no verdict read. Plate is to be re-run one at a time in Phase 19b. Rigged parts: two riders (fn), two rod glows (fn), condenser lens (blink).
Self score 7.8. Valid renders 5 (plus one failed render that threw on the rod length check).
- Second strict plate run ended with EXIT 143 (terminated, no verdict printed). Phase 19b re-run still needed.

## Round 2 (rework, fresh artist, 2026-12-24)
Findings fixed (r1-slide-07.json and flow.json must_fix for 7):
- Toy capsule rods and scroll-like clips removed. The micrometer is now a glass slide with a chrome rounded ring round the engraved
  100 graduation scale, two channels with deep navy glass floors (the empty part, 'empty-channel-navy-glass') walled by violet
  anodized lands (one lit wall, one shadowed), each inlaid with brushed satin aluminium from the shared engraved zero line to
  FIG.map50_pct (back) and FIG.f1_pct (front). Engraved zero and hundred lines across both channels, chrome stops at each end.
  Check: each inlay's bbox length equals TRACK_L*pct/100 (1e-6), starts at the zero line, exactly two inlays, else throws.
- Tick mark (icon) removed. The aspirate now sits a step up on its own plane: a violet anodized slide holder block (HB 0.07 at
  10x scale) with a back and left fence, the slide pushed square against it under a clean coverslip (50 x 22 mm, aqua edge).
  The holder casts a real shadow on the stage; the micrometer sits a step down over the lit aperture with a contact shadow.
- 'Some cells wrong' is visible: a stand magnifier (acrylic skirt, knurled chrome ring, dome) over the smear shows a CH.cellField
  field (15 cells, 7 large, seed 723). Gold detection boxes (CH.ACCENT, painted in the field and on a blinking overlay) sit on 6 of
  the large cells, the large cell nearest the centre is left unboxed (missed), and the small cell nearest the centre is boxed
  (misread). Code checks the box list (7 boxes, missed cell not boxed, wrong cell small) and throws otherwise. Gold now appears on
  this frame with the accent's one meaning (accent.json frame 7).
- Plate edge removed from frame (it struck the kicker, qa fail on attempt 9); stage brushing made finer.
Composition change: type moved to the TOP LEFT (hook top 156, left 72, width 900; dek follows 26) because qa failed the frame
  top-loaded with the art above bottom type; the art now holds the lower two thirds. Neighbours: 6 middle left, 8 bottom, so 7 top
  is fine; 4 and 9 are also top left (not neighbours). No display string changed (copy.json needs no sync).
Camera: perspective fov 20 from [0.34, 2.85, 2.95] at [0.03, 0, -0.4]; key az -48 el 40, CH.pool at [0,0,-0.05].
Motion (not run this round, per showrunner): inlays run out from zero and glow on stopping (fn, scale.x and emissive), gold boxes
  blink (blink, emissive), condenser blink. t = 0 is the still.
Renders this round: attempt 8 threw (float32 bbox tolerance 1e-9, loosened to 1e-6), 9 (qa fail: plate edge through kicker),
  10 (qa fail: top-loaded), 11 (art too low over footer), 12, 13 final.
Gates (attempt 13): qa WARN, fails 0, warns 1 (ROOM IN FRAME verdict). value_register ok (vivid 0.869, near black 0.000, grey mid 0.001).
Still weak: the stand magnifier can read as a petri dish; the holder's top face is a plain violet field left of the slide; the
  red cells barely show in the magnified field. Self score 7.6.

## Round 3 (rebuild, fresh artist, 2026-12-24)
Concept: concept 2 of the concepts file, THE EYEPIECE RETICLE, rebuilt in place (round-2 file is in runs/carousel/2026-12-23/round2/).
The frame is the view down the eyepiece: a lit round field of the stained aspirate inside a turned violet anodized eyepiece tube
(a LatheGeometry funnel from a polished steel knife edge, rising 0.21 then easing flat, with a thin aqua glass fringe), so the
key models one wall and leaves the other in navy shadow. Picked because the gate needs gold at size and the beat's turn lives in the
cells; the field is flat in life (the image in the eyepiece) so the near-axis camera is legitimate, tilted 14 degrees so every cell
shows a lit dome, a side and a cast.
- Cells: 9 large lymphocytes (rose cytoplasm dome, flattened violet chromatin nucleus, sphere rotated so the pole pinch is hidden),
  13 small, 70 biconcave red cells (LatheGeometry), all 3D meshes on an emissive plasma-mottled glass field.
- Gold (CH.ACCENT meaning, large lymphocyte as called): bevelled extruded rounded-rect frames standing 0.05 over 8 cells: 7 large
  and one SMALL cell (the misread, right of centre). The large cell under the crosshair centre is left unboxed (missed). Material
  colour set to 0xc8622a unlit-ish so it RENDERS at the accent: layout_check accent at thumb measures 0.60 percent of the frame
  (floor 0.2), nearest rendered #EC9F74, 6.2 Lab from #E0956A.
- Reticle (navy engraving in the field stop's plane, casting onto the cells): crosshair through the missed cell; a 100-graduation
  scale; three filled rows from the shared zero line. Top row, set apart, runs the whole scale = every sample called right (from the
  copy's "all samples", no numeral); below, FIG.map50_pct and FIG.f1_pct. Code checks each row's bbox length = SC_L*pct/100 (1e-6)
  from zero, exactly three rows, the sample row = full scale, the missed cell unboxed and large, the wrong cell boxed and small,
  9 large + 13 small placed, and that no two detection boxes overlap; any mismatch throws.
- Camera: perspective fov 24, look [0,0,-0.66], distance 10.8, tilt 14 deg. Key az -55 el 38 at CH.KEY_SCALE 0.7, CH.pool at
  [0,0,-0.2] radius 1.6 i 1.9. TXT.studio far below for the environment only.
- Type: top left (hook left 72 top 140 width 900, fit 74 to 92, 2 lines; dek follows 26), over the flat land of the tube. Seat a 0.5.
  No copy string changed; copy.json needs no sync. fit max dropped 96 to 92 so the field rim clears the dek's descenders.
- Motion (rigged, plate NOT run per showrunner): the 8 gold boxes land in sequence each cycle (fn: hidden then a gold flash), the two
  cell-score rows run out from zero (fn scale.x) while the sample row stays whole. t = 0 is the still.
Renders: r1 qa fail (chrome rings struck the dek; field too low); r2 pass but gold measured 0.0 (rendered pale #DFB0A0), stop streaky;
  r3 funnel tube added, gold fixed (0.47 pct), outer step arc struck the dek; two failed renders (box overlap check threw, fixed by
  respacing); r4 smooth funnel lost form, contrast fail; r5 to r6 dek last line struck by the field rim (field moved the wrong way);
  r7 final: qa WARN fails 0 warns 1 (ROOM IN FRAME verdict), value_register ok (vivid 0.836, near black 0.000, grey mid 0.000).
Still weak (self score 7.3): the three navy rows can read as a bar chart rather than reticle engraving; the gold frames are clean
  flat orange squares a critic may call icons; red cells are pale ghosts; the surround is plain violet left and right of the field.
