# notes-06, frame 6 "At least 60% rural members" (c13 c14)

## Concept (concepts file: runs/carousel/2026-12-25/briefs/slide-06.concepts.md, pick 1)
The cooperative diorama: ten equal clinics (kit `ranch_house`, siding, cream walls, blue roof, garage none, scaled to
16.5 m wide) on round lathed plinths in two rows of five. Columns 0..RCOLS-1 (RCOLS = rural_units / 2 = 3) are red clay
plinths with a caliche top (windmill + stock tank on alternate lots, mesquite, two pickups); the other two columns are cast
concrete pads (control joints, painted stalls, a crossover each, pink crape myrtles). One braided three strand cable (blue,
cream, blue) loops all ten: along the front rims, dropping to the floor between plinths. A blank blue monument sign at
each walk (no text). One kit person walking to the door of clinic 1, back to camera, about 10 px tall.

## Camera, light, world
- `CH.ortho` parallel camera, az 16, el 37, D 500; span fitted so the plinths fill 0.94 of the width, centre at (540, 915).
- Studio sweep (`TXT.studio`, accentStrip 0, env 0.5, hemi 0.35) built AFTER the camera fit and placed through the camera
  (`floorHit`) so the curve sits at screen row 645 and the floor runs past the bottom edge. Vertex colours rewritten to a
  cyclorama: gold floor #e6a448, cobalt #1f7cc0 within 9 m of rise, deep #123f78 higher. `R.scene.fog = null`.
- Chassis key (az -50 el 36), `CH.KEY_SCALE = 0.6`, `CH.rigSpec(W, 240, 4096)`.
- LESSON: with the default studio colours, env 0.95, hemi 0.7 and key 1.0 every flat surface blew to a uniform pale butter
  (renders 1 to 3 looked like a flat fill). Darker saturated studio colours and less light fixed it.

## Checks in code
FIG keys exact; units % rows; rural % rows; share == rural_min_pct exactly; plinth count and surface counts vs FIG;
clinics span >= 0.80 of width (measured); plinths inside the frame; a windmill wheel found to spin.

## Motion
`spin` on each windmill wheel (axis z, 3.2 and 3.6 rad/s), `fn` driving ten warm butter signal beads round the braid,
`blink` on the lead bead (shared material, so all beads pulse). No accent anywhere.

## Renders
1. Pale butter everywhere, type contrast refused. 2. Moved studio after camera; no change (overexposure). 3. fog null; no
change. 4. Dark studio colours + KEY 0.6: floor gold, wall showing but olive mid behind the type. 5. Blue wall visible but
muddy transition. 6. Cyclorama vertex colours: blue behind type, gold floor. qa pass (WARN, 0 fails, 2 warns), value_register ok.
Six renders spent; stopped at the cap.

## Still weak (for a rework, in order)
1. The horizon is SLANTED (the wall is parallel to world x, the camera at az 16) and crosses the dek's left half: worst-point
   contrast 3.9 on the dek. Fix: `sweep.rotation.y = az` and position it along dir (sin az, 0, cos az) using a floorHit that
   returns dot(hit, dir); then the horizon is level under the dek.
2. The label pills (.lab.plain, T.low at 0.55) and footer seats go olive over the gold floor. Give the pills an inline navy
   background (#123f78 at 0.85) and darken the floor's front edge toward #c0602c so the footer seats read warm.
3. The clinics read as ranch houses; the blank monument sign is too small to say clinic at 432 px. A canopy at the entry
   or a larger sign would help.
4. Windmills are thin at this scale (scaled 1.6); the wheel spin is small on screen.
qa warns verbatim: "console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect: this snapshot shows its room";
"worst-point contrast 3.9 on 'Clinically integrated networks, accounta' (box mean 5.2) -- below the rubric's 4.5 line
somewhere along the run of the text".
