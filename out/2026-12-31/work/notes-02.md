# notes-02, slide 02 "State law already says you must be told"

## Concept (concepts file: runs/carousel/2026-12-31/briefs/slide-02.concepts.md, pick 1)
A cerulean vinyl patient wristband unrolled in three sweeps across rumpled white linen by a window. Snap and blank label near
the camera (bottom right), the ember line printed down the strap from the label to the tail, FIG.law_days raised cream ticks on
the line (every tenth a little longer, ruler style). Picked because only this beat carries "already" as a countable year on the
object every patient takes home.

## Camera and light
- perspective, fov 50 vertical, CAM [0.012, 0.16, 0.25] m, LOOK [0.002, -0.1, -0.2]: 16 cm off the sheet, raked low along the band.
- key: TXT.deckRig with CH.rigSpec(W, 0.6, 4096), light az -78 el 21 (low window from the left), PCSS shadows.
- an off-camera curtain shape at x -2.6 throws the near lower-left linen into soft cool shade: that is the type seat's quiet.
- TXT.studio (CH.studioOpts, env 0.55 hemi 0.5) gives env and fill; the studio sweep sits 6 cm below the sheet, unseen.
- exposure 0.82, fog 0.3 (FogExp2) tinted 0xdcecff for the far linen.

## Build
- linen: displaced plane, swell() the band follows + folds() (6 hand folds + 34 seeded ridges + anisotropic crease noise),
  folds pressed flat within ~1.9 band widths of the band, a 0.9 mm dip under it (contact). Weave bump canvas, MeshPhysical with sheen.
- strap: own sweep() of a rounded-rectangle section along a centripetal CatmullRom path resampled every 0.6 mm; ends rounded in plan.
- label: raised patch 30 to 105 mm from the snap end, greeked bars only. Snap: collar + dome at 14 mm.
- ember line: MeshPhysical 0xff5a1f with emissive, 5.6 mm wide, from LEAD (125 mm) to L - 50 mm.
- ticks: InstancedMesh of TXT.roundedBox, count = FIG.law_days, pitch = line length / days; throws if pitch is outside 2.8 to 4.5 mm
  or the instance count differs from FIG.law_days.
- tail: four adjustment holes past the last tick.

## Motion (TXT.act)
- ticks 'fn' days-counted: a glint wave lifts ticks one after another along the band (rest at t=0).
- ember line 'fn': emissive breathes.
- curtain 'swing' axis y: the shadow edge on the linen drifts.

## Renders
1. camera too high, linen blown white (L* 95), band thin, type over the band. value ok.
2. new path and camera (projection planned in out/2026-12-31/work/s02/proj.py); lower-left quiet. Window jamb shadow read as a hard
   rectangular block (plate risk); linen mottled like cloud. value ok (vivid 0.40).
3. jamb -> curtain with a wavy edge far away (softer PCSS), 40 fold ridges + directional creases, fainter tint map, curl pulled in.
   Render 3 result: curtain top too high, whole lower half in shade, qa FAIL "top-loaded composition ... bottom third carries 58%".
4. curtain top 1.02 m (shadow edge just left of the near curl), far folds 24 seeded, 46 near creases, coarser weave, seat a 0.42.
   qa pass. Far folds read as snowy mountain ridges (terrain risk); near creases aliased into blur.
5. fold heights halved, far folds wider; rows packed toward the lens (z = Z0 - span v^2) with world UVs; near creases sigma 4.5 to 9.5 mm.
   Ticks countable at full size even on the far run (crop checked). Linen still streaky/mottled from crease noise.
6. crease noise cut to a third, low-frequency lumps slower, tint map near nothing. Final.
   qa WARN 0 fail 5 warn (contrast warns on furniture: site 2.7, kicker 3.4, counter 3.4; hook worst-point 3.3, box mean 6.5);
   value_register ok (median L* 76.8, grey mid 0.002, vivid 0.395, near black 0).
   motion probe: ok, changed_share 0.0428 (actors days-counted, ember-line, curtain-breeze).

## Still weak (for the critic / rework)
- near linen around the type is soft and blotchy (blue blurred shade patches) rather than crisp cloth folds; a higher-res near patch
  or a crease normal map would fix it.
- the band is stylised long (about 1.48 m) to carry all the ticks; the near curl grazes the right edge.
- the furniture contrast warnings (kicker, counter, site line) sit on bright linen; a stronger furniture seat would clear them.
- self score 7.3.
