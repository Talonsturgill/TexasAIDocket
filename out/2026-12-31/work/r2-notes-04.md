# r2-notes-04, 2026-12-31, frame 4, round 2 rework (recompose)

Findings fixed: r1-slide-04.json (icon chart from above, fried-egg clips, UI-card type band), flow.json craft entry
(flat blue planes with seams, straight parallel leads, no foam edge/gel ring/stud), gate: thumb silhouette GRID needs 4+
pieces of 2%+. Order request ignored as told.

## Composition (recomposed)
- Each sheet of 100 is now TEN cobalt liner strips of ten pads, side by side, with floor showing between strips (GAPX 44 mm,
  about 38 px at 1080). Sheet A (Without AI, 71) stands on a painted sweep-coloured step (70 mm) behind and above sheet B
  (With AI, 92) on the floor. Parallel camera (CH.ortho SPAN 1.25), el 31, az 7: raking three quarter, not plan.
- Fill row by row from the lead end: B leads run toward the camera and off the frame bottom; A leads run back and drape down
  the step's back face. So A's 29 bare pads (near end) face B's 8 bare pads (far end) across the step.
- Strips: white card core + cobalt printed face (lit cut edge), each turned/nudged a hair (hand laid, CH.rng).
- Pad: lathe foam disc with rolled edge, gel ring, clear gel window, steel snap stud. Clip: small snap socket + long body bar
  + strain relief (reads as a lead, not a yolk). Leads indigo 0x4a47c8 (yellow reserved for the counted clips).
- Type: hook top 150 left 80 width 900, dek follows; pill A just above A's back edge, pill B on the step face above B.
  Positions computed from CH.project; throws if the dek hits pill A or B's lead end goes below H-150.
- Light: TXT.deckRig light az -58 el 38 (front left, warm key 0xffe4c8, KEY_SCALE 1.5), so the step face is lit and casts go
  back and right inside the strips. Studio floor #2473d2, env 0.5 hemi 0.3. Seat a 0.4, footWash a 0.42.
- TXT.add(R, group) for the step and both sheets. TXT.studio, TXT.snapshot({stage:false}) kept.

## Checks in code
FIG keys exact; counts whole <= 100; with > before; 100 pads per sheet; clips drawn, leads == figure per sheet; every one of
the 200 pads projected inside the frame (24 px) or throw.

## Thumb pieces (my own run of layout_check.silhouette with the render's text boxes)
out/2026-12-31/work/render-04b/pieces.py: final 12 pieces of 2%+, largest 0.35, cover 0.35. Ground median [29,137,226].
NOTE: fragile to the ground median. A teal floor try (#15938f) dropped to 5 pieces because the seat wash and floor split
the median; reverted. Keep floor uniform and the seat wash close to the floor colour.

## Renders (render-04b)
1 baseline r1 (2 pieces). 2 failed (pad out of frame). 3 strips, pale icy floor, 1 piece (floor != median). 4 darker floor
8 pieces, qa FAIL (strip edge struck site line). 5 card-edge strips, el 31, 8 pieces pass. 6 indigo leads, hand laid, front
left warm key, saturated: 12 pieces pass. 7 teal floor try: 5 pieces, reverted. 8 final = render 6 file.
motion probe: ok, changed_share 0.0094 (row count wave fn + last clip pulse per sheet).

## Gates (final)
qa WARN 0 fails, 4 warns: site line worst-point 4.0 (box 4.5), busy art under site line 0.04, c38 c39 worst-point 3.4 (box
3.9), busy art under c38 c39 0.04 (B's leads run off the bottom under the footer). value_register ok (grey mid 0.001, vivid
0.905, near black 0.001, median L* 56).

## Still weak
- The strips at full frame still read a little like a bar chart or barcode; the frame is monochrome cobalt/cerulean.
- Pads about 40 px at 1080, small at 432 (every pad must be in frame, so no closer crop).
- B's leads under the footer lower its contrast. Next try: end B higher or gather the leads under a stronger footWash.
