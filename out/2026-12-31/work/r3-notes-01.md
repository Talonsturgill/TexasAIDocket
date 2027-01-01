# Slide 01, round 3 repair (2026-12-31)

Findings (critiques/r2-slide-01.json, 6.9): no warm spill, no body detail on cabinets/bench/walls, doors short of the
edges, top third a flat cobalt plate. All fixed in one pass in out/2026-12-31/slides/slide-01.html (chassis untouched).

## What changed
- Camera: FOV 72, CAM [0.1, 0.95, -7.5], LOOK [0.05, 3.05, -2.2] (computed with out/2026-12-31/work/tmp01/proj.py so the
  roof cap stays under the dek). Doors opened to 147 deg (doors = 147/(0.72*180)); both near edges run off the frame sides.
- Sky: zenith 0x0f33a2, horizon 0x9ad6ff, haze 0xffc49a, horizonGlow 1.1, glow 0.8, clouds 0.14, span 0.78. The long span
  makes a real gradient: deep cobalt behind the headline, cerulean through the dek, peach seam on the horizon.
  (Span 1.0 with clouds 0.3 went lavender grey and failed contrast warnings, 4.0 and 3.3.)
- Seat: hook a 0.32 fade 200, dek a 0.46 fade 170 separately (clears the dek's worst-point contrast warn).
- Spill: SpotLight 0xffac6a 34 at the doorway header aimed down and out, a low PointLight at floor height outside the
  doorway, a peach pool decal (normal blend, opacity 0.38; additive clipped white) on the road under the step.
  bayLight 1.45, LED emissive 0.24 (ceiling less hot).
- Door inner faces (children of each door group, so they swing): window gasket + glass with a morning view texture
  (sky, peach seam, caliche, diagonal sheen; an env-reflective glass blew out on the left door from the sun, then read as
  a flat blue screen, so it is now a rough textured pane, txSurface false), perimeter gaskets, a panel seam, chrome
  latch rod and paddle on a brushed escutcheon, brushed stainless kick plate.
- Brushed stainless with a canvas scuff texture ('brushed-stainless-kick'): cabinet toe plate, end kick plates, corner
  guards on lower/upper cabinet and bench ends that face the lens, upper cabinet end lip, bench toe plate.
- Bench wall: three liner seams, a long chrome grab rail, a blank suction regulator (chrome ring, cream face) and an
  outlet plate with two slots (no marks, no digits).
- Rear tyres: crisp indigo core shadows added.
- Act: existing rig kept (monitor glow/spill/halo/screen beat, doors swing) plus 'spill-pool' opacity breathing.
  Probe: ok, changed_share 0.034, none weak.

## Renders (render-01c)
0 baseline (r2 state). 1 new camera/sky/detail: window blown by sun, additive pool clipped white, sky lavender, contrast
warns. 2 darker sky, normal-blend pool, glass rougher: dek warn 4.3, left window still blown. 3 dek seat split, glass
matte: clean, windows flat blue. 4 window view texture: left still bright. 5 glass toned: final.
Gates on 5: qa pass, 0 fails, 1 warn (SKY IN FRAME verdict); value_register ok (median L* 58.3, grey mid 0.048,
vivid 0.521, near black 0.043).

## Still weak
- Ceiling strip area still the hottest patch in the frame, and the cot and monitor read small at 432 px.
- Verge grass reads CG; the underbody below the bumper is a plain navy mass.
