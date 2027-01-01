# notes-04, 2026-12-31, frame 4 (first build)

## Concept (concepts file: runs/carousel/2026-12-31/briefs/slide-04.concepts.md, pick 1)
Two release liners of 100 round ECG pads each (10 x 10) on a cerulean studio sweep. Butter yellow snap clips on
FIG.caught_before pads of the far sheet (A, "Without AI, 71") and FIG.caught_with of the near one (B, "With AI, 92").
Clips fill row by row from the edge the leads run off (A from its back edge, B from its front edge), so both bare
blocks (29 and 8) face the type band in the middle. Chosen because the count sits in the very object the copy names.

## Camera, light, world
- Parallel camera (CH.ortho, SPAN 1.02 m across the frame), el 23, az 5, aimed so the gap between sheets is BAND_PX 492
  on screen centred at y 686. Pads about 54 px wide at 1080.
- TXT.studio, floor #2a7fd8, wall #2560c8, env 0.8, hemi 0.5. Liners cobalt 0x2150c0, leads mint 0x4cc9ad.
- Key TXT.deckRig with light {az -128, el 40} (behind left, so the casts fall toward the camera), CH.KEY_SCALE 1.8,
  shadow frustum 1.0 m, distance 3, shadowFar 7, bias -0.00008 (PCSS caps bias by depth range; a 50 m range erased mm casts).
- Type: pill A just under sheet A's front pad row, hook (Fraunces, fit 70 to 84, 2 lines) and dek (29 px) in the band,
  pill B just above sheet B's back row. Positions computed from CH.project; a throw if the dek reaches pill B.
  CH.seat on hook+dek a 0.5, footWash a 0.62.

## Build
- Pad: lathe foam disc with rolled edge, gel ring, clear gel window, steel snap stud. Merged per part per sheet (K.merge).
  Lathe profiles written axis outward are reversed so the faces point up (the first renders drew the tops inside out).
- Clip: lathe domed socket + TXT.roundedBox tail + tapered strain relief, scaled CS 1.32; merged per row so each row has
  its own material for the count wave. The last clip on each sheet is its own group.
- Leads: centripetal Catmull-Rom tube per clip, out of the relief, into the lane right of its column, spread by row,
  along the lane and off the lead edge onto the floor. Merged per sheet.
- Checks: FIG keys exactly caught_with, caught_before, patients; counts whole and <= 100; with > before; clips drawn,
  clip meshes and leads each equal the figure, per sheet, or throw.

## Motion (TXT.act, TXT.film 9.5 s)
- fn per clip row: emissive count wave running row by row (0 at t = 0).
- pulse on the last clip of each sheet (amp 0.16, period 1.1 s).
- motion_plates --probe: ok, changed_share 0.0194, not weak.

## Renders
1-2 failed (roundedBox already returns a mesh; dek into pill B). 3: pads invisible on mint liner, grey mid 0.37 REFUSED.
4: cobalt liner, closer, bigger clips; lathe tops inside out; footer struck by a clip row edge (qa FAIL). 5: profiles
fixed, el 23, composition moved; pass. 6: brighter clips, key moved behind left; pass. 7: KEY_SCALE 3 washed the frame to
lavender (grade), foam only +6 levels. 8 (final): key back to 1.8, foam given emissive 0.1. 6 successful renders used.

## Gates (final)
qa WARN, 0 fails, warns: ROOM IN FRAME verdict line, dek worst-point contrast 4.2 (box mean 4.6), c38 c39 worst-point
4.4 (box 5.8), busy art under c38 c39 (edge density 0.09). value_register ok (grey mid 0.030, vivid 0.828, near black 0.001).

## Still weak (for a rework)
- The white foam reads light grey (about 188 sRGB). With the fill off the key alone gave 179 on white Lambert; tripling it
  only added 6 levels and washed the frame, so the grade caps it. Try a warmer cream foam with more chroma, or a darker
  liner so the foam reads white by contrast, rather than more light.
- The liners read as flat cobalt slabs edge to edge; they need a visible thickness, a turned up corner or perforations, and
  the whole can read as a grid or chart. A lower, closer camera on sheet B with A receding would feel more like an object.
- Clip shadows are small; the casts are there but the env fill softens them.
