# notes-09, frame 9 (the close), 2026-12-29

## Concept (concepts file: runs/carousel/2026-12-29/briefs/slide-09.concepts.md, pick 1)
THE LONG TABLE AT DUSK. A tall reading room, two long honey oak tables down its length, exactly FIG.librarians
bankers lamps (half per table, 14 + 14 computed from FIG) all lit warm; the near lamp huge lower left lighting one
aqua edged page (research_page layout html, edge true, glow 0.22) with a pencil across it; headphones beyond; one
empty turned oak chair pulled out into the left aisle. Type high on the dusky far wall above the lamp lines.

## Camera and light
- perspective fov 58, eye CAM [0.3, 1.41, 1.06] (about 0.65 m over the table), orientation solved with CH.aim so the
  hall's vanishing point sits at screen (706, 478); hero lamp A0 at [0, 0.76, 0].
- world: copy of TXT.worlds.v2people tuned to dusk (sunDisc 0, zenith 0x3a4fc8, horizon 0xa9b4ff, haze 0xffb48e).
- key: TXT.deckRig light az -72 el 17 (low through the left windows), plus hemi warm/violet 0.55, a SpotLight in the
  hero lamp (shadowed), point lights in A0..A2, additive warm pool decals under every lamp, CH.lampGlow sprite per lamp.

## Build
- own hall: extruded plaster walls with arched holes (side walls every 4 m, far wall one great arch), stone
  pilasters, sills, arch rings, bronze mullions, glowing dusk panes (gradient MeshBasic), oak wainscot, beamed ceiling,
  plank floor (own canvas texture).
- tables: own oak texture (straight grain), rounded tops, lips, aprons, lathe turned legs.
- kit: bankers_lamp x28 (scale 1.2, full LOD for A0..A2), research_page, headphones (cord null). Pencil and chair built here.
- checks (throw): FIG keys, even count, lamps drawn == FIG.librarians, every lamp's shade below the dek and at least
  2 of 21 raycast samples unoccluded, hero lamp bbox at least a third of frame height.
- acts: hero pull chain swing (beads reparented to a pivot), hero glow pulse, every third lamp glow flicker (fn),
  pencil rock (fn). TXT.film with develop.

## Renders
1. composition landed; page off the bottom, wood texture streaks, floor squiggles, qa warn rule through dek.
2. page moved right of lamp base, plank floor, seat 0.62. Table texture read as purple marble swirls; front over lit;
   footer contrast warns.
3. own oak texture, lower hero spot, pane glass, footer seats. Clean table. Weak: right wall panes not visible
   (reveal hid them), wainscot swirls, footer seat blobs, headphone contact slab.
4. panes moved toward inner face, panel oak from own texture, softer footer seats, headphones contact off.
   Right wall panes still hidden by 0.7 m reveals at grazing angle.
5. side walls 0.36 deep, pilasters 0.16 proud, panes 0.07 in: periwinkle strips now read on the right wall.
   Hero shade emissive 0.35 to 0.2. Headphones floated.
6. own violet cup contact decal under the headphones: grounded. qa pass (0 fails, 1 warn: SKY IN FRAME verdict
   note, not a defect), value_register ok (grey mid 0.037, vivid 0.733, near black 0.000).
Motion probe: ok true, changed_share 0.0025, no unrigged, no weak (actors: pull-chain swing, near-glow pulse,
glow flicker on every third lamp, pencil rock).

## Self score 7.8. Still weak
- the hero shade is the kit's simple barrel with a lime emissive lower rim; reads slightly plastic.
- the far halves of both lamp lines crowd into a string near the vanishing point (each lamp is at least partly
  seen, checked by raycast, but a stranger can't count 28 at 432 px; the dek carries "Each lamp is one of them").
- walls and ceiling are plain warm plaster, magenta leaning; the dusk sky reads only as strips in the side windows
  and the far arch, which sits behind the seated type.
- next: a richer hero shade (thicker cased glass with a white inner layer), a touch more apricot in the walls.

## Round 1 rework (fresh artist, 2026-12-30)
Findings: r1-slide-09.json (lamps unlit, chair at the other table, page small), flow.json (9 recovers), gates-r1.md
(accent 0.0011 drifting to #5FF1C9; aqua page needs paper thickness, unlit edge, contact).
Changes, one pass then three tuning renders:
- VP 706 -> 646 (622 hid lamp-B0 off the left edge, render failed, raycast check caught it).
- every shade: shared 'emerald-cased-glass' (0x0b6a46, emissive 0x1aa866 0.32) plus two cream lit lips
  (MeshBasic 0xffe9b8) along the lower long edges = the cased glass's lit inner layer; glow sprite moved under the
  front lip, larger; pools 0.9 opacity falling 3.5 percent per lamp down the hall (min 0.55), hero pools 0.55.
- hero shade: brass end caps (arch shaped extrusions, bevelled) with domed bolts, emerald rolled lips, emissive 0.55;
  spot 4.5 -> 7.5.
- dusk: CH.KEY_SCALE 0.62, hemi 0.42 rose/violet; table clearcoat 0.5, env 0.35 so the pools read.
- page: research_page scale 1.3, glow 0, edge false, lifted 4.5 mm on an unlit accent slab (paper edge, casts the
  spot's shadow) and an accent glow plane: solid band 16 mm then a 50 mm per-pixel falloff (ImageData, not stacked
  rects: stacked rects accumulated alpha and read as a solid aqua mat, renders 2 to 3).
- chair: pulled out from table A's near end into the right aisle at (0.95, -1.75), turned -0.55 toward the lens,
  headphones sitting on its seat (moved off the table).
Accent by layout_check.accent_coverage on the final render: 0.0067 (floor 0.005, cap 0.08), nearest #0BEAC1 dE 7.9.
Gates final: qa pass, 0 fails 1 warn (SKY IN FRAME verdict note); value_register ok (grey mid 0.035, vivid 0.750,
near black 0.005). Motion probe ok, changed_share 0.0032, no unrigged, no weak.
Self score 8.0. Still weak: the table's midground is a pale pink streaky gloss between pools; the far halves of the
lamp lines still crowd near the vanishing point; the hero shade top is a fairly even teal.

## Round 3 rework (fresh artist, 2026-12-30), findings r2-slide-09.json
Changes, one pass then tuning (5 renders, the brief's cap):
- LAMPS COUNTABLE: the near table's line runs almost through the lens (camera 0.42 m off it), so its far lamps can't
  separate. Split is now computed: NA = round(FIG.librarians * 0.25) = 7 on the near table, NB = 21 on table B
  (3.1 m off the lens, separates well); PITCH 2.0 -> 1.2 (closer far lamps separate more), B0 -4.6 (-3.0 and -4.2 put
  lamp-B0 off the left edge, the raycast check threw). Table A now ends after its last lamp. Far glow cores smaller
  (0.12 + 0.009 d). New check throws if consecutive glow cores in a line sit under 5 px apart at 1080.
  Full size crop: every B lamp distinct to the far end; A's far five stack but each shade is its own band.
- SHADE: kit shade removed on all 28, replaced with our own barrel (kit section, own UVs): emissive map dark bottle
  green at the crown to warm yellow green at both rims (light through cased glass), cream BackSide inner layer, cream
  lit lips, hero keeps brass caps and rolled emerald lips; near three carry an arched two-pane window specular.
- PAGE: accent glow plane (the "bezel") removed. 5.5 mm sheet on an unlit aqua slab with a 7 mm rim, violet soft
  contact under it pushed away from the lamp, a soft pencil shadow strip that rocks with the pencil (rock group).
  Aqua heading ink over the html layout's two head bars (the page's announced headings).
- TABLE: own oak map deeper honey with stronger grain, anisotropy 16, roughness 0.72, clearcoat 0.75 sharp; hero pool
  removed, pools orange and fainter, spot 7.5 -> 2.7, points lower; green mirrored-shade decals for A1..A4 at the
  computed mirror point (camera, glow point reflected in the top), so the varnish mirrors the lamps.
Gates (render 5): qa pass 0 fails 1 warn (SKY IN FRAME note); value_register ok (grey mid 0.022, vivid 0.804, near
black 0.005). Motion probe ok, changed_share 0.0034, no unrigged, no weak.
ACCENT SHORTFALL: layout_check.accent_coverage 0.0025, under the 0.005 floor (was 0.0067 with the removed glow band).
Not fixed: render cap reached. Next fix: RIM 0.007 -> 0.013 and the heading ink bars 1.6x taller, or page scale 1.5.
Self score 7.8. Weak: accent under floor; table grain reads as streaky warp lines in the near left; the hero base
still has a small white hot spot; table midground pink rather than honey.
