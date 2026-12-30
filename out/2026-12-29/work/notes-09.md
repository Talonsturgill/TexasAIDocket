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
