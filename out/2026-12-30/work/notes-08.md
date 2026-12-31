# Slide 08 notes (the heater tubes)

## Concept (concepts file: runs/carousel/2026-12-30/briefs/slide-08.concepts.md, pick 1)
Inside a coker heater's firebox. The camera stands on the floor beside the burner row and rakes down the right-hand wall: FIG.cycle_hi (30) red heater tubes stacked one above the next, one per day. Day 1 is at the top and day 30 at the bottom, nearest the fire. The tubes from FIG.cycle_lo (28) on, the bottom three, carry a lumpy cracked coke crust. U bends join them at both ends (alternating). The kit's score_lamps (FIG.score_right of FIG.score_of lit) are set in the far end wall above the flames. The type sits in a column on the left, over the plain ceramic fibre side wall.

## Camera and light
- PerspectiveCamera fov 62, from [0.9, 1.7, 2.8], look [1.6, 3.8, -13]. Firebox x -3 to 3, ceiling 10, far wall z -11.2. Coil at x 2.68, r 0.09, pitch 0.26, from y 0.8, run z 0.3 to -9.4.
- Light: 4 floor burner point lights (0xff8a3c, 3.2), one shadow-casting SpotLight low in the burner row thrown up the coil wall (45), a weak gold directional from the upper left (0.25), a plum/coral hemisphere light (0.5), and a custom PMREM env (plum above, coral and gold below, 0.26). No sky, no deckRig. TXT.interior is called for the room verdict, then its walls are cleared and replaced with my own walls in the same group (R.room).

## Build
- Brick (canvas map and bump) on the coil wall and the floor. Ceramic fibre modules (parquet, soft folds) on the side wall, end wall and roof, so no hard mortar lines strike the type (render 3 qa had flagged brick courses crossing the dek).
- Tubes: open CylinderGeometry with a scaled red steel material. Bends: half TorusGeometry with welded collars, in a brighter worn metal. Cast alloy guides: a vertical bar every 2.7 m with an instanced hooked arm under each tube.
- Crust: a 48x220 cylinder displaced by TX.fbm3, heavier on top and thickening from day 28 to day 30. A cracked dark map and bump, with a clearcoat.
- Flames: three nested lathe lobes per burner, a ShaderMaterial (fresnel soft edge, tip fade, climbing bands on uT), additive blending. Raised refractory quarl ring and a glowing throat disc.
- Checks that throw: the FIG keys; the tube count equals cycle_hi; the crust count equals cycle_hi - cycle_lo + 1 and starts on day cycle_lo; 29 bends; lamps lit equals score_right and the total equals score_of; tubes at least 12 px apart at the far end; the far end stays in frame and clear of the hook and dek rect.
- Type: hook left 72, top 150, width 500, 3 lines (fit 70 to 92). Dek follows by 20, width 470. Develop: furniture seats a 0.5. Behind the type, a long multiply falloff (plum rose, strongest at the left edge, gone by x 700 and just below the dek), then CH.seat a 0.32 fade 140.
- Motion: flames (fn: scale flicker and the uT bands), firelight point lights (fn intensity), the spot (fn), the lit lamp glows (pulse). Probe: ok, changed_share 0.083.

## Renders
1-2. Render errors: my type-clearance check was x-only. Made it a rect check and yawed the look to x 1.6.
3. Blown out, toy candle flames, qa refused (brick lines through the dek, kicker contrast 3.9).
4. Lights cut about 3x, ceramic fibre walls, days flipped so the crust is on the bottom three, shader flames. qa pass.
5. Textures repeat along the tube (bark streaks fixed), darker coil wall so the gaps read, bigger flames.
6. Firebox shortened (far wall -11.2), so the far end and the lamps are bigger and the count reads at the far end.
7. Crust darker and glossier, hemi and env down. The tone-low seat read as a grey-green smudge.
8. Multiply seat as a rounded block: read as a maroon card. Replaced with a long horizontal falloff.
9. (verification render, past the six) No plate. qa WARN (fails 0; the dek's worst point 4.3), value_register ok (vivid 0.81, grey 0.02). The lit lamps had picked up a pink cast from the falloff, so I ended the falloff just under the dek and raised the seat to 0.32. Not re-rendered after that edit; the probe ran clean on it.

## Still weak
- The palette is nearly all orange and red, and the plum shade is thin. A critic may call it monochrome.
- The crust reads more as dark bark or rope than as glassy coke at 432 px.
- The upper tubes merge into one red mass, so the 30 count is only easy along the far-end bends at full size.
- The burner quarls show a thin dark arc and the floor brick is a plain repeat.
- The near-end U bends sit off frame, so the bends are only seen small at the far end.

## Round 1 rework (fresh artist, 2026-12-31)
Findings fixed: r1-slide-08.json (30 not countable, stack ran off the top, crust a dark band; crude tubes, blob flames, floating lamp box),
flow.json (bare left wall, no return bends, grey-brown type wash), caller (second colour from the palette, no signal pink).
Backup of the round 1 slide: out/2026-12-30/work/tmp/slide-08.r1.html. Camera fitting helper: out/2026-12-30/work/tmp/cam08.py.

### What changed (same concept, new shot)
- Camera: long lens from far back across the floor, PerspectiveCamera fov 35, from [-15.5, 3.4, 9.5], look [XT, 7.2, -5.3]. A raking three quarter
  on the tube wall, close to axonometric, so the whole coil sits in frame: near end and its U bends at frame right (x about 990), far end at the left (x about 130).
- Coil: 30 tubes r 0.062, pitch 0.2, Y0 1.9, run z 0 to -12, centres 0.42 m off the wall so each casts on the brick. Day 1 top, crust on days 28 to 30 (bottom three), day 27 clean above.
  Hot cast U bends at BOTH ends (emissive orange), weld collars, girth welds every 2 m (instanced torus), cast alloy guide ladders every 2.4 m with arms under each tube and bolted brackets.
  Scale map now 512x256 repeat [1,60] (isotropic blotches, no bark streaks).
- Crust: Voronoi cell plates (7 around, 0.085 m along), each plate its own thickness, cracks sunk, heavier on top, vertex colours warm black. Reads as cracked coke at full size.
- Burners: refractory burner tiles (rounded box + lathe quarl + glowing throat + steel tip) in the floor at x 1.75, every 2 m; each flame a blue root lobe and three leaning tongues (3 nested shader lobes each), 1.8 m.
- Lamps: kit score_lamps (w 1.5) in a cast turquoise enamel housing with a refractory lip and four bolt heads, set into the fibre lining above the near end, at frame upper right beside the dek.
- Second colour: turquoise. The upper ceramic fibre lining is tinted 0x8fd6cc and lit by a turquoise key (DirectionalLight 0x9cf2e4, 1.3, from the high left, shadow casting),
  hemi 0x3fb8b4/0xd06a40, env cobalt overhead, turquoise horizon, fire below. Firelight warm below the coil. No pink anywhere.
- Type: hook left 72 top 146 width 930, 2 lines (fit 70 to 92, maxLines 2); dek width 720, 5 lines, follows by 18. Seated with CH.seat a 0.52 fade 150 (teal low over a teal wall, so no grey-brown). Plum multiply removed.
- Checks that throw: FIG keys; 30 tubes; crust count and first crust day; tube above crust clean; 29 bends; lamps lit/total; at both run ends every tube in frame, at least 13 px apart, and below the type; the lamp housing clear of hook and dek.
- Motion: flames (fn), 6 firelights (fn), the shadow spot (fn), lit lamp glows (pulse). Probe ok, changed_share 0.0268.

### Renders (this round)
r1 (attempt 10): far camera fov 28. All 30 countable, but upper lining olive grey, contrast warns (hook 4.0, dek 3.5), crust bluish, flames tiny.
attempts 11 and 12: render errors, lamp housing ran under the dek / past x 1030; moved and narrowed the lamps.
r2 (13): fov 35 closer, turquoise lining, seat 0.52; qa contrast warns gone. Crust still lavender, tube texture streaky.
r3 (14): crust warm black, isotropic scale, taller flames.
r4 (15): tubes stand 0.42 off the wall, wider leaning flames.
r5 (16): calmer tube bump, larger fibre modules. qa WARN fails 0 warns 1 (ROOM IN FRAME verdict only), value_register ok (vivid 0.551, grey 0.028, near black 0.013).

### Still weak
- The coil face is near frontal, so a critic may call it a radiator grille or blinds; the near and far ends differ little in size.
- The fibre lining reads as large tiles.
- Flames and burner tiles are cropped by the bottom edge and sit under the claim ids and site line.
- The upper tubes away from the fire are darker and flatter than the lower ones.

## Round 2 rebuild (fresh artist, 2026-12-31): the raked firebox
Findings: r2-slide-08.json (square on, reads as a radiator grille or blinds; mint wall holding the type; tubes don't glow; flames soft),
caller (rake along the coil with all 30 countable by their bends; headline 3 lines top left, box centre left of x 360; one cool colour; no pink;
`const TXT = init(THREE)` kept; meshes via TXT.add). Backup of the round 2 slide before this pass: out/2026-12-30/work/tmp/slide-08.r2.html.
Camera fitting scripts: out/2026-12-30/work/tmp/fit08.py, fit08c.py (grid search to put the coil's four corners where the type leaves room).

### Shot
- PerspectiveCamera fov 64, from [-6.4, 2.0, 7.0] (standing on the floor past the near end, 9 m off the tube plane), look [5, 12.5, -12]:
  raked about 35 degrees along the coil and looking up, so the verticals converge. Near end (inlet elbow, 14 hot U bends, outlet elbow) at frame
  right x about 910 to 1040, y 600 to 1200, about 20 px a tube; far end at x about 430, about 11 px a tube with its 15 bends as orange dots.
- Room: HC 14. Roof plane added (ceramic fibre, cobalt teal 0x3f86aa with emissive 0x0e5578 0.9 so firelight bounce doesn't turn it olive);
  end wall upper lining in the same material so no seam crosses the dek. Side wall upper lining turquoise 0x6cc2bb (the cool colour).
  Brick soot band removed (it repeated per texture tile as stripes). Two round cast sight ports in the end wall brick at different heights.
- Coil: per tube oxide material with an emissive glow rising toward the fire (0.03 top to 0.23 bottom). Terminal elbows for day 1 and day 30 at the
  near end turning into the wall with a flange (check: 2 terminals + 14 near bends = 30 near ends). Tube bump 0.28 (was knitted looking at 0.55).
- Burners moved to x 1.3, flames 1.25 m so they never cross a sight line to the bottom tube; they sit in the bottom band.
- Lamps: LW 1.8 at y 9.2, z -1.6 on the turquoise lining above the near end, frame x 750 to 880, y 490 to 620.
- Type: hook left 72 top 146 width 560, 3 lines at 91.5 px (box 72..632, centre 352, checked in code); dek follows, width 560, 7 lines, ends y 732.
  Seat a 0.46 fade 170. Checks throw if any tube point (13 samples along each tube) falls within 14 px of the hook or dek box.
- Burner meshes now use TXT.add (cast false) instead of R.scene.add; lights stay on R.scene.

### Renders (this round, attempts 17 to 24)
17, 18: refused by my own type check (tube 1 at 643,735 under the dek corner). Pitched the look up 0.5.
19: raked shot works; roof olive grey, dark green seat blob.
20: cobalt roof, seat 0.4. qa warn: roof/end wall seam crossing dek line 1.
21: end wall lining matched to roof, seam gone; observation doors read as UI icons; contrast warn 3.9 on dek line 1 (turquoise wall behind "coke").
22: round sight ports, side wall darker, seat 0.46. qa only the ROOM IN FRAME verdict.
23: smoother tube skin, ports offset (two level ports read as eyes), warmer end wall light. qa WARN fails 0 warns 1 (ROOM IN FRAME verdict), value_register ok
    (vivid 0.546, grey 0.012, near black 0). 24: verification after the TXT.add switch, same numbers.
Probe: ok, changed_share 0.0067 (flames now small at the bottom; still passes).

### Still weak
- The lower left end wall brick is a large plain field with only two sight ports.
- Flames sit in the bottom band, cut by the frame edge and behind the site line; the motion share is small.
- The rake is a moderate 35 degrees, so the near end is about twice the far end, not arm thick.
