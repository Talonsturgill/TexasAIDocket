# notes-09, the close, "Would you trust it on your shift?"

## Concept (concepts file: runs/carousel/2026-12-30/briefs/slide-09.concepts.md, pick 1)
Empty high backed turquoise leather operator's chair spun round toward the lens in front of a curved console (honey oak top,
deep teal fascia), mug with rising steam at left, headset standing on its cups at right, and above it a curved teal enamel
board with exactly FIG.alarm_tags = 300 calm cream windows (10 rows x 30 cols, COLS = NT / ROWS, throws otherwise). Violet fabric wall, violet epoxy floor.

## Camera and light
Camera at the origin, eye 1.34 m (raised from 1.2 so the chair top sits under the board's bottom row), fov 58, pitch -4.
Console arcs centred on the camera (R 3.5 to 4.12). Wall and board are a cylinder R 3.4 centred at z -1.2 so the board sweeps
toward the lens at both sides; the field's half angle is solved in code so the outer columns land 100 px from the frame sides.
Key: TXT.deckRig with CH.rigSpec (KEY_SCALE 0.8), light az -40 el 42. Studio (CH.studioOpts, recoloured) for env and print_ban
room; environment then replaced by a CubeCamera capture from the chair's place (chair hidden) through PMREM. Three warm point
lights in front of the console for the board's spill. 2D halation (screen blend of a blurred copy, alpha 0.34) in develop.

## Type
Headline top left on the plain upper wall (top 124, width 920, fit 76 to 84, 2 lines). Dek on the console fascia, left of the chair
(left 82, top 828, width 500, 25 px). Checks throw if: a window projects under the headline, behind the chair rect, or off frame;
the chair is under a third of frame height; the dek runs into the chair, the desk lip or the console kick.
Seats: kick/count a 0.6, hook a 0.38, dek a 0.36, footWash 0.45 (tuned down; the wall is already quiet).

## Built here
Chair: own build (kit exec chair read as a slab): cushion() puffs a roundedBox (seat dome with a dent and pale wear vertex colours,
back with 4 channels + seam tubes, headrest pillow), piping tubes, navy shell wrapped to the back curve, chrome loop arms with
leather pads, 5 star tube base with twin casters, gas column and shroud. Floor reflection: mirrored clone of the chair fading in 0.35 m.
Board: InstancedMesh bezels (cast alu teal) and lenses (MeshBasic, radial frosted cream map, per-instance colour 0.84 to 1.0).
NOTE: TXT.roundedBox(..., null) returns the geometry itself (not a mesh); and InstancedMesh needs frustumCulled = false here.

## Motion
chair-swivel swing (y, 0.16 rad, 7.5 s) + its reflection, three steam wisps (fn), board-breath (fn, lens colour 1 +/- 0.06, never a blink).
Probe: ok, changed_share 0.0731.

## Renders
3: first look, windows missing (roundedBox null bug), kit chair a slab, cove strip in type. 4: own chair, ceiling out of frame.
7: windows visible, eye 1.34, dek re-seated off the kick edge (qa strike fixed). 9: curved board centred in front of lens, channel seams.
10: lens moved proud of bezel (was hidden). 11: deeper glossier leather, more halation. Stopped at six renders.
Gates on 11: qa pass (WARN, 0 fails, 1 warn: "TXT: ROOM IN FRAME [r1]" verdict note), value_register pass (vivid 0.720, grey mid 0.009, near black 0.001).

## Still weak
- The chair still reads a little stylised/toy: big soft slabs in mint turquoise, flat top lighting on the seat; no creasing.
- The board, shot square on, can read as a grid or chart at 432 px; it is a wall so elevation is honest, but a stranger might say chart.
- Lower left floor is an empty violet field (only footer furniture there).
- Self score 7.

## Round 1 rework (r1-slide-09.json 5.9, flow must_fix + weakest frame, gates-r1 "windows merge into 1 piece")
Backup of the round 1 slide: out/2026-12-30/work/slide-09.r1.html.
Changes, all in one pass, then tuning:
- Camera off the room's axis and swung left: FROM [0.85, 1.2, 0.15] look [-0.25, 1.24, -5], fov 58, eye 1.2. The wall now runs far left to near right.
- Board: NB = 5 separate banks x ROWS 10 x BC 6 = FIG.alarm_tags (throws unless NT % (ROWS*NB) == 0; counts checked twice).
  Each bank a brushed steel frame + teal enamel face + hooded brow, tilted 0.07 rad toward the room, set tangent on the wall arc.
  Bank pitch DPH solved so outer edges stand 96 px inside both frame sides. Steel pilasters (0.09 m) between and beside banks,
  only bank height (floor-to-ceiling navy pilasters read as bars and threw blue shadows across the headline). A check throws if
  neighbouring banks come within 30 px on screen. At 432 px the five banks read apart.
- Ceiling raised to 4.6 and the soffit dropped: the soffit's lower edge ran through the headline (qa FAIL "text struck by a drawn rule").
- Floor: 600 mm access tiles under a clear coat (roughness 0.14, clearcoat 1, transparent 0.8, renderOrder -1) over a mirrored copy of the
  console and chair (group scale y -1). Studio sweep dropped to y -7 under it. Env re-captured by a CubeCamera low in front of the console
  (0.5, 0.45, -1.8), so the floor carries the lit windows across the lower third.
- Console: rolled oak bullnose torus, navy lino inset worksurface, 18 unmarked push buttons (amber, teal, cream), steel trim.
- Mug and headset 1.5x; headset moved left of the mug (was hidden behind the chair).
- Chair rebuilt: cushions now from an evenly tessellated box rounded in code (TXT.roundedBox faces are one quad, so no puff ever showed:
  that was the clay slab look). Back: 4 puffed channels, lumbar roll, shoulder taper, wrap; seat: dome, deep dent, waterfall front, side
  bolsters; crease + grain bump maps per part (txSurface false so the maps stay); worn vertex colour; graphite arm brackets with plates;
  twin caster hoods and a contact blob under each caster; turned -0.62 rad. Warm spot over the chair from upper left.
- Dek top set in code between the desk lip and the kick (measured); dek 24 px, width 540.
Renders this round: 6 successful (15 to 20; 12 to 14 were throws from my own checks, fixed).
Gates on 20: qa pass (WARN, 0 fails, 1 warn: "TXT: ROOM IN FRAME [r1]" verdict note), value_register pass (vivid 0.665, grey mid 0.012, near black 0.002).
Motion probe: ok, changed_share 0.0681 (chair swivel + reflection, steam, board breath).
Still weak: the banks' saturated blue cast shadows on the wall are heavy; chair leather is a little mint and glossy rather than worn;
the board reflection in the floor is environment-mapped (plausible, not exact). Self score 7.8.

## Round 2 rebuild (r2-slide-09.json 7.1: banks square to camera mid wall; windows flat cream squares)
Backup of the round 2 slide: out/2026-12-30/work/slide-09.r2.html. Kept the chair build, the mug, headset, glossy mirrored floor, film rig.
- The annunciator IS the wall now: round room, wall R 2.9 centred at z -1.8, ceiling 2.86. NB 10 banks x ROWS 6 x BC 5 = FIG.alarm_tags
  (throws otherwise), spread round a 250 degree arc (PH0 -6), so about 5 banks show and the outer two are cut by both frame edges
  (a check throws unless the outer banks in frame are cut, at least 3 whole banks and 5 banks in all show, and not every bank shows).
  Windows that fall past the frame edges are still built and counted (copy says more than 300 tags).
- Camera FROM [1.5,1.2,0.6] LOOKAT [-1.2,1.36,-5], fov 62: near the open side, swung left, so banks recede left and loom right.
- Each window: chamfered ExtrudeGeometry bezel (frame with a hole, cast alu), recessed frosted lamp (MeshBasic, per instance warm
  to cool cream, k 0.74 to 0.90), pillowed transparent clearcoat glass lens over it. Tiles wider than tall (row pitch 0.16).
- Dark indigo mullions floor to ceiling between banks; two door teal cabinets under each bank; teal cornice with inset panel and
  steel lip up to the ceiling. Six warm point lights in front of the banks for spill. Banks, mullions, bezels, lamps in the floor mirror.
- Console re-centred on the room (horseshoe, arc -100 to 56 deg, R 1.45 to 2.05, top 0.8). Chair at [1.04,-2.45], rot 0.02.
- Type: headline unchanged top left over the violet ceiling; dek 24 px width 520 on the fascia (measured at -42 deg).
- Floor texture turned 0.55 rad (a grout line struck the site line, qa FAIL, fixed). footWash a 0.7. Leather gloss down (clearcoat 0.32).
Renders: 4 successful this round (24 to 27; 21 to 23 were throws from my own checks).
Gates on 27: qa pass (WARN, 0 fails, 3 warns: ROOM IN FRAME verdict note; worst point contrast 4.1 on site line, 2.6 on cite ids
over the floor reflection). value_register pass (vivid 0.473, grey mid 0.063, near black 0.032). Probe ok, changed_share 0.0507.
Still weak: cabinet band and cornice are plain teal fields; lamps evenly lit so the tile grid is regular; ceiling is plain violet.
Self score 8.

## Round 3 repair (r3-slide-09.json 7.6 + art_review.r1 slide 9: 300 not countable in frame; chair inflated; flat cabinets)
Backup of the round 3 slide: out/2026-12-30/work/slide-09.r3.html. Camera, console, chair place, type seats, copy, washes unchanged.
- Board: NB 5 banks x ROWS 10 x BC 6 = FIG.alarm_tags (throws otherwise), DPH 20 deg, PH0 -18.5, rows 1.55 to 2.6 m, ceiling 3.0.
  Layout solved offline with out/2026-12-30/work/tmp09/proj.py (python copy of the camera). NF 3 blank louvred panels (steel slats,
  no windows) each side carry the curved wall past both frame edges, so the room still wraps.
- New checks (throw): every window's four bezel corners project inside the frame with a 24 px margin; all NT counted per bank;
  no window centre under the headline or behind the chair rect. Old "outer banks must be cut" checks removed.
- Mullions: brushed steel (0x56628a, metal 0.7, rough 0.42, env 0.32) plus six weak point lights at the mullions; first try
  (0xb8c4d8, metal 0.92, 0.6 lights) blew out white.
- Cabinets: raised door field in a routed seam, recessed dark finger pull under a steel lip, steel kick plate.
- Chair: one continuous back with the headrest grown out of it (no slab pillow): lumbar 0.085, recline 0.08, head taper, three
  sunk stitched seams (pinch) with thicker lighter piping tubes; seat puff 0.045, dish 0.055, crease ripple; bump 5 to 2.2;
  pan tucked under the seat; turned rotation.y 0.5 (about 20 deg past the lens).
Renders: 5 (28 to 32). Gates on 32: qa pass (WARN, 0 fails, 1 warn ROOM IN FRAME verdict note, no contrast warns),
value_register pass (vivid 0.394, grey mid 0.073, near black 0.014). Probe ok, changed_share 0.0488.
Still weak: windows are small (about 26 px wide at 1080) so counting needs the full size; chair still reads near frontal so
the lumbar S shows only in shading; glare blooms on the middle banks; seat front edge is a little layered.
Self score 8.
