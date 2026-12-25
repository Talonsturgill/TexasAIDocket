# Notes, slide 07 (FEWER MATCHES), run 2026-12-22

Concept 1 of `runs/carousel/2026-12-22/briefs/slide-07.concepts.md`: the lineup that stops after one. A slim patient in
apricot (seed 73, 1.60 m, build female) and one bluebonnet role model (seed 88, 1.61 m), both turned three quarters away
(yaw -2.2) at the right of a cooled studio sweep; two long plum shadows run left over a bare floor.

- Camera: fov 36, from [0.1, 1.9, 4.0], aimed with CH.aim so her waist lands right of centre. Figures stand at z -1.5,
  the cove starts 3 m behind.
- Light: TXT.deckRig with light { az 75, el 20 }, low from the right on the camera side, so backs and near sides are lit
  (standing charge 2) and the casts run into the empty left. A violet HemisphereLight leans the casts plum.
- Studio: TXT.studio(CH.studioOpts() + w 22, d 9, h 8, radius 1.7, accentStrip 0, rose floor, periwinkle wall).
- Type: left column in the middle row (hook top 352, width 480), dek under it. Labels are pills over each head, the role
  model's in bluebonnet, hers plain.
- Checks in code: FIG must be empty, two figures only, heights within 0.05 m, each at least 0.4 of the frame tall, none
  left of x 560.
- Rig: key-drift (fn on the key light, shadows sweep), patient-turns and role-model-turns (swing about y).

## Renders
1. (two failed attempts on my own empty-side check, figures were wider than planned.) First picture: sweep read as a flat
   pink gradient, the wall never turned periwinkle, the two shadows merged, the type seat was heavy and the headline sat
   in the top row like frame 6. Score 6.5.
2. Figures lowered and moved right, key to az 75 so the two shadows separate, wall cooler. qa refused (the two pills
   overlapped) and the headline ran into the role model's pill. Still an even pink gradient with no falloff. Score 6.5.
3. Added THE POOL (a SpotLight 34 m out on the key's own bearing, CH.KEY_SCALE down) and put the patient's pill under her
   feet. qa pass, but the pool did not show (studio env and hemi swamp it) and the dek hung 90 px under the hook. Score 7.
4. Studio env 0.5 and hemi 0.34, KEY_SCALE 0.22, pool 5.2: the wall now falls from magenta to violet and the floor holds
   two clean plum casts. Headline in the left middle cell. Dek still hung low (the h1 box is taller than its glyphs), both
   women in the same stiff stand. Score 7.5.
5. Role model to hands_on_hips (frame 2's lineup pose), seat lighter. Dek still low: CH.follow reads the h1 box, which
   is one line taller than its three lines of glyphs.
6. FINAL. Dek pinned at top 596 with no data-follow (the only way it sat under the hook). qa WARN, 0 fails, 2 warns:
   "console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect" and "worst-point contrast 4.4 on 'Keyvanshokooh says
   patients less well re' (box mean 6.3)". value_register pass (median L* 49.6, near black 0.011, grey mid 0.000,
   vivid 0.939). Self score 7.8.

## Still weak (for a rework artist)
- The sweep reads as a lit colour gradient more than a long room: the cove is only a soft turn near y 880. A shadow that
  climbs the cove at the far left, or a wider camera, would show the length.
- The role model's hands_on_hips arm from behind is lumpy with a dark blue patch at the elbow; both figures are kit
  people at 0.42 of the frame, turned three quarters away with the key on the camera's side.
- The wall came out magenta to violet, not periwinkle: the warm pool turns a periwinkle albedo pink. It does keep the
  bluebonnet shirt separate from the wall.
- The patient's pill sits close above the site line.
- The dek has no data-follow, so a copy change that alters the headline's line count needs its top (596) moved by hand.
- The headline's centre is near y 476, just inside the middle row of distinct_check's 3 x 3 grid (frame 6 is top left).

## Motion plate
`motion_plates.py --strict` on the final slide: ok, 285 frames over 9.5 s, acting_share 0.66, acting_shot_share 1.0
(out/2026-12-22/work/render-07/plate/slide-07-plate.mp4, log in render-07/plate.log). It took 39 minutes: two 4096
shadow maps redraw every frame. The first run was stopped by the 30 minute background limit and was run again whole.
Actors: key-drift and pool-drift (fn on the two lights, the shadows sweep the bare floor), patient-turns and
role-model-turns (swing about y, whole figures, no face or hand rigged).
