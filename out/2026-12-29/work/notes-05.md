# Frame 05 notes (first-draft artist)

## Concept (concepts file: runs/carousel/2026-12-29/briefs/slide-05.concepts.md, pick 1)
THE DRYING HALL. A tall limestone hall (11.2 m wide, 12 m high, 23 m long) strung wall to wall with nine sagging coral
cotton lines carrying 100 research pages pegged like laundry: 75 scrambled (layout `scramble`, dusky mauve tint
0xb98aa6), 22 half in order (`half`, cream), 3 lit (`html`, edge rim plus my own fatter accent rim, pale aqua emissive,
an additive aqua halo sprite and a 2D aqua bloom in develop). The near lit page hangs right of centre by the lens.
Picked because the number becomes a room you stand in, and it differs from frame 4 (close relief) and 6 (aerial stamp).

## Camera and light
- Eye [nearLit.x - 0.36, 1.3, 0.92], fov 56, aimed with CH.aim so the near lit page centre lands at (808, 655).
- Lines climb into the vault: mid height = 1.3 + 1.05 * sqrt(distance) (+-0.12 stagger), so rows spread from the top
  edge down to the windows instead of piling into one band at eye level.
- Key: TXT.deckRig with light {az 172, el 13}, CH.KEY_SCALE 3.2, shadows 4096, through three clerestory arched windows
  (sill 7.4, spring 10.6, width 2.0) cut into an extruded end wall that casts shadow. Interior walls and vault set to
  cast too, so the sun only enters through the windows and crosses the hall above head height (floor stays in shade:
  that was the fix for qa's "text struck by a drawn rule", which was the sun lanes' edges crossing the dek rows).
- Hemisphere 0xa88cff / 0xff9c72 at 0.32, interior env 0.3, FogExp2 0xb7839f 0.016, additive sun-shaft planes and
  700 dust motes along the beams.
- 2D develop: drawImage, a 5 px blur of the floor below y 950 (focus on the near page), lit-page bloom, furniture
  seats (kick/count a 0.7), footWash, CH.seat on hook+dek a 0.62.

## Kit and helpers
K.make('research_page') x100, K.merge for the peg jaws (InstancedMesh pegs + steel springs, 200 each), CH.aim,
CH.project, CH.rectOf, CH.rb, CH.lathe, CH.woodMat (oak trusses), CH.canvasTex (ashlar walls, diagonal limestone
flags floor, leaded glass), TXT.interior (back wall hidden, walls retextured), TXT.tube lines, brass wall eyes,
pilasters with capitals and plinths (one shared material: per-pilaster canvas textures blew the GPU, render 4 failed).

## Figures
FIG keys checked; CNT [2,7,9,11,13,14,14,15,15] sums to per100; states assigned (lit by projection so all three land
in frame clear of the near page, 22 half seeded), tallied and re-counted from the built scene names, each throwing on
any mismatch. Accent coverage measured with layout_check.accent_coverage: 0.0125 (floor 0.005, cap 0.08).

## Motion
TXT.act swing on the pages of lines 0 to 3, fn breathing the three lit faces' emissive, fn drifting the dust.
Probe: ok, changed_share 0.0913.

## Renders
1. First build: hall too short, right wall flat peach, pages in one band, accent 0.5%.
2. Longer hall, stronger key, accent rim: still one band; qa refused (rule strike under dek).
3. Lines climb with sqrt(distance), walls cast: rows spread; qa still refused (sun lane edges under the type).
4. Failed: GPU memory (a wall material per pilaster). Fixed with one shared material.
5. Pilasters, halo, lit picking by projection: still refused (lanes under type).
6. Clerestory windows, floor in shade: rule strikes gone; qa "top-loaded composition" (bottom third dead).
7. Type moved to a left column (520 wide, hook 3 lines), near page bigger and lower on the right, a peg basket on the
   floor, sun shafts, darker scrambled pages: qa pass (WARN, 1 warn: room verdict), value_register ok.

## Still weak (for a rework)
- The near lit page still reads a little like a card: even neon rim, flat lit face. Give it more curl/twist and a
  real translucent backlit look; maybe a thinner rim.
- The peg basket at bottom right reads as a flowerpot (seen side on, its pegs invisible). Replace it with a stepladder
  or remove it, but keep something in the bottom third or qa's top-loaded check fails.
- The right side wall and pilasters are pastel and plain; the vault soffit is a heavy flat band at the top.
- The other two lit pages are small; they read at 432 px as aqua chips but only just.
