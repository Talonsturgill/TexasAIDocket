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

## Rework round (r1 findings: r1-slide-05.json 6.6, flow craft 7.5, gates-r1 aqua device note)
Fixed in one pass, same concept (THE DRYING HALL), same copy, figures and checks.
- Near lit page rebuilt as `litSheet` in the slide: two faces of matte stock (front emissive aqua 0x19e3c2 through an
  emissive map where the ink stays dark, so it reads lit from within; back face BackSide), a 2.4 mm cut edge ribbon in
  an unlit accent clone, a fibre bump. It hangs from two pegs: top dips between them, outer corners droop, foot bows
  toward the lens (smooth u^2 curl, no crease). Light spills from behind: an unlit accent alpha card 1.2 cm behind the
  sheet, full strength a few mm past the edge, then blurred off. Same device on all three lit pages; far two keep an
  additive sprite halo and the 2D bloom (near one has no 2D bloom now). No bar chart: lit layout is one column, two
  heads, a described-figure block (rule plus indented lines).
- Flowerpot (peg basket) removed. Aqua PointLight (16, 6 m) behind and under the near page tints floor and pegs.
  A floor decal pool was tried and dropped (read as a blob, hurt dek contrast).
- States separated with my own ink textures (`inkTex`): none = dusky plum 0x8f5f92, bars tumbled up to 0.25 rad, 16%
  fallen to the foot, blotched mottled ink, page twisted/rolled more; some = cream, top half ordered, lower half sliding.
  Pages crossing a window beam (computed `inBeam` from SUN az 172 el 15) get warm emissive, so the back sun shows through.
- Camera: CAMZ 0.8, EYE 1.3, fov 60, near line lowered (MID[0] 1.4), lines climb 1.0*sqrt(d); near page centre aimed at
  (806, 838) so it spans about y 545 to 1150 of 1350 and the cord stays above the hook. Fog 0xc98f98 at 0.012.
- Floor blur in develop cut from 5 px to 2 px.
Renders (this round): 6 counted (plus one init-order failure). Final: qa pass WARN 0 fails 1 warn (room verdict),
value_register ok (grey mid 0.110, vivid 0.534, near black 0.035), accent coverage 0.0069. Probe ok, changed 0.104.
Still weak: the near cord is a straight hard horizontal across the full width at y ~530 (it is at the lens, so it
can't sag on screen); the bottom quarter is soft shaded floor; near page ink bars are bold. Self score 7.9.

## Round 3 rework (r2-slide-05.json 7.0: flat aqua card near page; ruler-straight front line)
Same concept, copy, FIG checks. One pass, then tuning; 5 renders.
- Near line rebuilt as a catenary on a diagonal: TH0 0.42 rad yaw, low point NY0 1.40 m at the lit page, NA 0.85,
  left run climbs harder to a hook off frame left (exits top left), right run rises off frame right. nearPos/nearS/
  nearSlope drive the line tube and both line-0 pages (pivot yaw TH0, tilt from the cord slope). Throws if the near lit
  page is not at the low point. Brass eyes only on lines 1 to 8.
- Near sheet: turned with the line (about 25 to 30 deg to the view), top sags 2.4 cm between pegs, outer corners droop,
  bottom right corner lifts and curls toward the lens (0.10 m), 3.6 mm stock, 40x52 grid. Ink on lit pages softened
  (blur 1.4 px, teal navy, emissive map ink at #4a4a4a so the light comes through), fibre clouds and mirrored reverse
  print show through. Near glow card 0.85.
- Floor: aqua pool decal (normal blend, toneMapped false, opacity 0.64) found by raycast through the page foot on screen,
  a page shaped violet shadow inside it, a small aqua point light. Hall seat on type a 0.6 fade 230 so the wall courses
  read through behind the line; site seat 0.64 (fixed contrast warns).
- Far lit picks now refuse a candidate more than 10% covered on screen by a nearer page (third lit page was half hidden).
Final: qa pass WARN 0 fails 1 warn (room verdict); value_register ok (grey mid 0.039, vivid 0.612, near black 0.018);
accent coverage 0.0052 (just over the 0.005 floor, thin margin). Probe ok.
Still weak: accent margin thin; the floor pool and shadow are decals, not a cast; the left cord passes close under the kicker.
