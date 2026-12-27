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

## Rework, round 2 (frame now 07 / 09, after the order swap; a second artist)

Findings fixed (r1-slide-07.json, gates.md slide-07): square-on flat sheet read as a UI form card; pencil stroke a faint smear half under the City pill; kicker/counter on a bright band (contrast 4.4); green lawn off the Gulf palette.

What changed (backup of the first artist's file: out/2026-12-26/work/slide-07.before-rework.html):
- Three quarter: the whole mailbox group turns -28 deg about y (hero.rotation.y), face toward the low sun; camera [-0.25, 1.22, ZF+2.08], fov 22, CH.aim puts the sheet middle at [800, 770]. Key moved to az -84 el 19 so it still rakes the turned face. The right liner wall and the open door now show depth.
- Sheet: deeper tri-fold creases (-0.013/+0.012), a 6 mm bow across, one curled foot corner; head rests on the brick above the steel lip (old blue pencil behind it removed).
- Pencil stroke: a tapered two-pass graphite line from 0.455 to 0.955 of the sheet width (throws if it starts inside the label slot), rising across the city row so the printed rate and amount read through it; graphite sheen via a metalnessMap (metalness 0.55) and low roughness.
- Pencil: natural cedar body with clear coat, shaved wood cone, graphite point, ribbed ferrule, eraser; it leans from the open door to the stroke's end (pencilTo() solves the lean from its fixed length, throws if it misses the door). It rides the sheet in the film.
- Row names: still DOM .lab.plain pills, restyled in a head <style> as printed ink (#24305a, 0.07 ink tint, no shadow) and warped into the sheet plane by a CSS matrix from the projected sheet axes.
- Depth of field in develop: a 4 px blur fades in from the sheet's middle toward its far left edge.
- Head wash in the tone low colour (0.34 at top) for the kicker and counter.
- Yard: TXT.ground lawn tinted sand 0xcdb27c plus a salt grass scatter in tan and olive.
- Type: lower left became mid left, TYPE_BOTTOM 896, because the open door now reaches left; a check throws if any door corner enters the hook or dek box. Seat a 0.5.
- Film: statement-lifts (fn, pencil follows) and door-creaks (fn). Probe ok, changed share 0.0538, no unrigged or weak actors.

Renders (5 counted): r1 turn +30 showed a huge side face and the type on brick, sheet lilac in shade; r2 turn -28 toward sun, door crossed the dek; r3 type lifted, stroke a speckled tube hiding the print; r4 tapered stroke, too faint; r5 bolder stroke, pencil tip at its end.
Gates on r5: qa WARN (0 fails on slide-07; warns: dek worst-point contrast 4.3, a canvas edge strip under the dek unmeasurable; slide-08 png missing is another frame's dir), value_register ok (grey mid 0.135, vivid 0.465, near black 0.021).
Self score 8.0. Still weak: the stroke could be a touch darker at 432 px; the cast stone cap is soft and foam-like; the lower left street blur is a large empty sand field; greeked print is regular dashes.

## Rebuild, round 3 (a third artist)

Findings: rebuild.md line 07 (seat left third middle; sheet turned 25 to 35 deg with fold and dog ear, focus fall off; mailbox dark throat, rolled lip, hinge; one wide graphite pass that reads at 432) and r2-slide-07.json. Round 2 file kept at out/2026-12-26/work/slide-07.r2-before-rebuild.html (and slides_r2/).

What changed:
- Sheet is new geometry: a spine integrated from a lean function (lower third 2 deg, middle third 9 deg, top third bent back 40 deg at the upper crease, 4 mm crease radius), bow across, a mirrored dog-ear flap at the top right (blank back painted into the texture). sheetUV(u,v,lift) is the one mapping used by mesh, pills, pencil and DOF. Its head is pushed back until it touches brick above the mouth (throws otherwise); foot checked on the door.
- Off lens angle is SOLVED: the column turn steps until the sheet normal is 33 deg off the camera (throws outside 25 to 35). Lesson: at fov 22 and eye level a 28 deg turn did not read at all; the turn reads only with fov 30, camera at 1.4 m and raised (y 1.33) so the courses slope and the door recedes.
- Mailbox: wider mouth 0.29 (column 0.375), dark liner (envMapIntensity 0.12) so the throat reads on both sides of the sheet, rolled tube lip over the mouth and on the door edge, five knuckle hinge with leaf, pressed ribs, chipped paint maps (map, roughness, bump). Cap bevel crisper, warmer colour.
- Stroke: 40 parallel graphite threads, width half the row height, tapered pressure, fibre flecks, metalness and low roughness sheen; starts at 0.445 (clear of label slot, throws otherwise).
- Pencil: swing solved so its eraser lands on the door and point at the stroke end.
- Type: TYPE_BOTTOM 860, seat a 0.5 fade 240; new check throws if the column's left edges enter the type box. Light az -88 el 17. DOF now vertical: soft toward the folded head. Street blur card saturate(1.7) (fixed value_register grey 0.307 refusal).

Renders this round (successful, 7; the seventh only to clear a value_register refusal): 1 too close, type on brick; 2 column turned the wrong way, frontal; 3 solved 31 deg but long lens, still read frontal; 4 fov 30 closer, counter struck by cap edge; 5 raised camera y 1.5, turn reads but NO SKY and sand void; 6 y 1.33, sky back, grey mid 0.307 REFUSED; 7 saturated street, cap warmer.
Gates on 7: qa WARN 0 fails (SKY IN FRAME verdict; dek worst point contrast 4.4, box mean 5.1), value_register ok (grey mid 0.208, vivid 0.440, near black 0.013). Motion probe ok, changed share 0.0536, no unrigged or weak.
Self score 8.0. Still weak: the cast stone cap at the top reads as a grey violet slab (head wash plus shade); the dog ear is small at the far corner; the street blur is generic; dek worst point contrast 4.4.
