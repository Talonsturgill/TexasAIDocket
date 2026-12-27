# notes-04, frame 4 "The deal sets no duty to build" (c23)

## Concept (concepts file: runs/carousel/2026-12-26/briefs/slide-04.concepts.md, pick 1)
A stapled letter agreement on wind rippled sand inside an empty plywood slab form, a rusty #4 rebar across its head,
a red carpenter's pencil on the sand beside the one greeked line it underlined, the free bottom right corner curled back by the wind.
Pink flagging tape knotted round the bar's left end streams down the gap by the form wall. The form is ready; the page is
all that was put in it.

## Camera, light, type
- Perspective camera FROM [0.16, 1.2, 0.9], fov 25, aimed by CH.aim so the page centre lands at screen (384, 858); about 53 deg down.
- Key TXT.deckRig with light { az 98, el 21 } (raking from the right, a touch behind), shadow size 2.4 m, map 4096, normalBias 0.0006.
- World: chassis world unchanged (v2wonder) for IBL; no sky in frame (see qa warn below).
- Shallow focus done in develop(): a 14 px blur of the GL frame masked by a vertical gradient (full at top, gone by 50%, 35% at the foot).
- Type: column upper right, hook left 478 top 156 width 522 (3 lines, fit 70 to 94), dek follows at 29 px, width 520. Seated CH.seat a 0.58 fade 200; furniture seats a 0.62.

## Built in the slide (no chassis edit)
- Own sand: 900x950 displaced mesh 2.4 x 2.55 m, asymmetric wind ripples (lambda 62 mm, amp 4.2 mm, lee faces away from the sun), noise warped bifurcations,
  ripples damped under the page and in the type area, drift banked on both walls, heavy mineral colour in troughs, crest highlights (vertex colours),
  a 1024 grain texture at 0.2 m tile (quartz, feldspar, dark minerals) as map and bump; shell grit and pebbles scattered.
- Form: CH.plywood (tint 0xd08850) strips 18 mm, sawn top edge caps, pine stakes, snap tie rods with steel wedges.
- Paper: three sheets, top one a greeked canvas texture (rounded bars, no glyph), a graphite underline and margin tick, fibre bump;
  sheets drape over the sand's crests; the corner rolls on a cylinder (curlAt) so its underside shows.
- Rebar: core + 72 instanced deformation rings + two longitudinal ribs, cut ends; rests on its own support line (upper hull over page and crests).
- Pencil: flat red lacquer body, knife cut cedar chisel, flat graphite lead; also rests on its support line.
- FIG is {} (the brief gives none); the code throws if FIG gains a key.

## Motion (TXT.act, 2 actors; probe ok, changed share 0.031)
- page-corner-in-the-wind: fn re-shapes the top two sheets' curl every frame.
- flagging-tape-streaming: fn ribbon flutters and twists.

## Renders
1. Scale wrong (page small), rebar floating with comb shadows, walls off at top left. qa safe zone warns.
2. Tighter camera, support line rebar, type moved inside the 80 margin; pencil sank into ripples, tape too big and magenta.
3. Walls brought in (left wall and near wall read), pencil buried in pieces.
4. Pencil on its own support line on the sand by the underline; tape moved to bar's left end; blue tie cones removed.
5. Corner curl rebuilt as a real roll; lower blur reduced; stakes darker.
6. Curl lift 1.3 so it reads at 432 px. Final.

## Gates (render 6)
qa WARN, fails 0, warns 1: "console error: TXT: NO SKY IN FRAME [r1]" (the planned 50 to 60 deg down close shot shows no sky by design).
value_register ok: grey mid 0.049, vivid 0.405, near black 0.

## Still weak
- The form walls are soft (in the blurred band) and read as orange boards more than formwork at 432 px.
- The tape hangs a little upright from the knot; the left wall's top is blurred with the far sand.
- No sky in frame (qa warn) may be charged by the showstopper test.

## REWORK r1 (second artist, 2026-12-26), from r1-slide-04.json, flow.json the_turn, gates.md slide-04 lines
Findings: form not legible (orange plank + dark band), magenta tape a second accent, NO SKY IN FRAME void.
Changed (concept kept, framing rebuilt):
- Whole square pad form now in frame: four oiled plywood walls (inside half size HS 0.23 m, yaw 1.0 rad, centre offset FCX 0.05),
  sawn top edge with two glue lines, 2x4 walers outside (two run past corners), 2x4 stakes with duplex nail heads, snap ties
  (rod, steel wedge outside, cut stub inside). Sand inside the form screeded gentler, drift banked inside and outside walls.
  Walers and stakes carry a pine grain map + bump (lumber()).
- TXT.sky removed. Own PMREM environment (tone gradient dome + warm sun panel + cool fill/rim) from TXLOOK.palette(CH.TONE).
  No sky/room verdict printed now; the frame no longer counts toward print_ban's world five (gates.md DECIDED this route).
- Flagging tape removed. Second actor is a cream nylon string line at finish grade along the far left wall top (fn tremble).
- Camera FROM [0.5, 1.86, 1.34], aim origin to (540, 890), fov 30 (about 53 deg down, 2.3 m). Blur only the top 30% lightly (9 px).
- Underline heavier (13/10/7 px strokes, alpha 0.92). Rebar 0.34 m from (-0.10,-0.13); pencil tip at the underline end, ang -0.25.
  mustBeIn() throws if rebar or pencil ends leave the form's inside.
- Type moved: hook top left, left 80 top 150 width 900, 2 lines (fit 70 to 100, maxLines 2); dek left 82 width 700, follows.
Renders: r1 too close, form crate-like, string crossed dek (qa refused). r2 pulled back, diamond form, sand edge showed at top left.
r3 smaller form, lower stakes, pencil hidden by near wall. r4 form offset right, camera raised; pencil visible. r5 lumber grain.
Gates r5: qa PASS fails 0 warns 0; value_register ok (grey mid 0.140, vivid 0.307, near black 0.001). Probe ok, changed share 0.0055 (small).
Still weak: the page is about a fifth of frame height (under the brief's third; the form now carries the frame);
the near form corner sits close to the footer; motion share is small (corner + string only).

## REBUILD r3 (third artist, 2026-12-26), from critiques/rebuild.md line 04 and r2-slide-04.json
Staging rebuilt (concept 1 kept: concept 2's own text rejects it on meaning, so rebuild.md's staging was used).
- Worm's eye macro INSIDE the form: camera EYE_H 0.30 m, CAM_D 0.455, CAM_X -0.015, fov 56, pitched so the horizon sits at y 165.
  TXT.sky(R, W2) (W2 = deck world, clouds 0.32, sunDisc 0) and CH.sea moved so its waterline is 7 m out (SEA_Y -0.185):
  render prints SKY IN FRAME. The old custom PMREM env is gone (the sky's IBL lights it).
- Own sand mesh: 520 rows to z -1.0 (2.4 mm), 300 geometric rows to -70 m, beach falls 3.2 percent to the Gulf; ripples fade past -1.3.
  (Render 1 had the index winding flipped, normals down, sand flat orange: fixed to a,b,c / b,d,c.)
- Slab form 0.72 x 1.48 m inside, WALL_H 0.16 (a 6 in slab edge form): own matte plywood (roughness 0.86, rotary veneer bands,
  football patches, grey cement splash heavier low), five light and dark plies on every cut top edge, snap tie stubs with washers
  inside, pine stakes standing 5 cm proud outside, string line on the far wall (actor).
- Page: 2048 px greeked texture with roughnessMap so the underline is glossy graphite; underline 40 and 24 px strokes plus a sheen
  line, on the full width line nearest 58 percent down. Pencil lies on the far side of that line (on the near side it hid it).
  Staple darker steel. Page box about 0.30 of frame height (y about 790 to 1210): the type column and the footer bound it.
- Rebar paperweight: own rust map and bump, 0.86 R core, crescent half rings every 8.9 mm on both sides, two longitudinal ribs,
  cut ends; starts just past the page head, crosses the top right corner, runs off right on the sand (its upper end used to strike the dek).
- Key TXT.deckRig light { az 135, el 26 } (far right, over the water); far wall face in its own shadow behind the hook.
- Type: hook left 80 top 334 width 520, 3 lines (box centre x 340); dek follows, 27 px, width 490. Seats a 0.56 fade 180; furniture a 0.9.
- develop(): 11 px blur, 0.9 over sky and sea, 0.42 to 0.5 over the wall, gone by 52 percent, 0.5 at the very foot.
Renders (5): 1 sand normals flipped, wall edge struck the hook (qa refused). 2 normals fixed, still struck. 3 eye raised to 0.30,
wall 0.16, hook to 334: strikes moved to dek (rebar end) and site line (page edge). 4 rebar start moved, camera back: qa PASS.
5 wall blur lighter, staple and stakes. Final.
Gates r5: qa PASS fails 0, warns 4 (SKY IN FRAME verdict; wall base edge by "build" unmeasurable; kicker and counter worst point 4.1).
value_register ok (grey mid 0.078, vivid 0.318, near black 0.007). Probe ok, changed share 0.021 (corner curl + string line).
Still weak: the plywood walls sit in the soft focus band, so plies read only on the right wall's top edge; the page is about 0.30 of
the frame height, a hair under the brief's third; kicker and counter worst point contrast 4.1 over the pale low sky.
