# notes-08, frame 8 of 9, 2026-12-26 ("The city tax line is in pencil")

Concept (from runs/carousel/2026-12-26/briefs/slide-08.concepts.md, concept 1): a property tax statement propped in the
open mouth of a slim brick mailbox column, foot on the open painted steel door, head resting on a blue pencil tucked
against the brick. Three ruled greeked rows read from FIG.tax_lines (throws if not 3 or if pill count differs); the city
row carries a loose graphite stroke over still printed ink (graphite also lowers roughness in the roughness map). Row
names are DOM pills (.lab.plain) projected into each row's blank label slot.

Camera: perspective fov 22, from [-0.2, 1.2, ZF+1.95], CH.aim puts the sheet middle at SUBJECT_AT. Light: TXT.deckRig
with {light:{az:-58, el:21}}, CH.KEY_SCALE 1.45, environmentIntensity 0.7, 4096 map, tight bias for paper thin geometry.
Street behind (ranch_house coral siding, palms, lawn, TXT.ground lawn) is rendered alone first, blurred 15 px on a padded
2D canvas, then hung on a camera facing card 2.6 m out (MeshBasic, toneMapped false); street hidden in the kept
snapshot. The card's top band fades out so the real sky dome shows (SKY IN FRAME verdict prints).
Type: lower left column (hook 3 lines fit 60 to 78, dek 29 px) bottom aligned to y 1192, checked clear of the sheet.
Film: statement lifts off the brick (fn), pencil rocks (swing z), door creaks (fn).

Renders
1. Column too wide on screen, type ran onto the brick, giant pink shrub sphere blob, dog-ear formula 10x too big, pencil off frame. qa fail: kicker struck by blur edge.
2. Camera farther (column right half), dog-ear fixed, brick richer. qa fail: site line on a mortar joint. Paper too bold, flat.
3. Mortar warm tan, light warmer and raking, pencil moved. Fat palm trunk blob in blur; qa fail mortar under site line.
4. Finer greeked print, pencil visible above the sheet head, brick course offset (fixes site line). qa fail: counter struck by cap edge; cap UV stretched into woodgrain; house was swallowing the palms.
5. Subject lowered so the cap clears the counter band, cap UV in metres, house moved back so palms stand in front.
6. House to z -24 and palms back, blur 20 px, so the lawn line clears the headline band. qa PASS (0 fails, 1 warn: the SKY IN FRAME verdict line), value_register ok (grey mid 0.080, vivid 0.457, near black 0.013). Motion probe ok, changed share 0.0498, no weak or unrigged actors.

Self score 7.0. Still weak, in order:
- The row name pills read as UI chips set on the paper (the brief asks for DOM pills; a critic may still call it a UI card). Next step: smaller pills, a paper tone fill, or a pill tilted to match the sheet's lean.
- The brick still reads a little clean and toy-like at macro: mortar too even, faces too flat. Next: deeper mortar relief, chipped arrises, efflorescence, a less even key on the face.
- The paper takes little light from its creases. The tri-fold reads only faintly; the sheet is near frontal to the key.
- The cast stone cap is soft and foam-like.
- The blurred street reads as coral wall, palm trunk and lawn, but no palm crown shows.
