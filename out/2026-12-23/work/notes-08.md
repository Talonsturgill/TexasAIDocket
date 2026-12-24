# notes-08, frame 8 of 9, THE COUNTER-IMAGE ("Not every form of lymphoma.")

## Concept (concept 1 of runs/carousel/2026-12-23/briefs/slide-08.concepts.md)
One county standing, the state lying flat. All 254 counties from assets/geo/tx-counties.topo.json through
TXGeo.texasProjection (fitted to a world-space extent [[-500,-500],[500,500]], so map_check treats it as a world-space
map; a screen-sized extent made map_check refuse the 3D-pinned College Station pill as MISPLACED) are separate
ExtrudeGeometry clay tiles (TILE 0.10, bevel inset so neighbours meet in V seams). Brazos (checked: College Station
from TXGeo.place falls inside it via d3.geoContains) is a violet-glaze column TILE+1.35 tall, its wall thinned by
Douglas-Peucker (eps 0.012). The chassis glass_slide at 14x scale lies on top as the marker (glass made more opaque,
pale cyan, so it reads on clay). Built in txthree, not txbench, so the camera rakes and parts act.

## Camera, light, world
- Perspective fov 30, LOOK [-2.45,0,3.15], CAM = LOOK + [1.5,15.3,16.3]: high over the Gulf from the south, whole state visible.
- Key az -62 el 24 (low south west) via TXT.deckRig with CH.rigSpec(W,16,4096); long violet shadow NE off the column.
- TXT.studio(R, CH.studioOpts + w/d 120, y -0.06) as the room (TXT.sky gave "NO SKY IN FRAME"); a textured cerulean
  "gulf-glaze" plane (radial gradient plus fine mottle) and a far plane under the state.
- Type bottom left over the open Gulf: hook left 80 top 800 width 620 (2 lines), dek follows, width 640, 24px.
  Seats: CH.seat on hook+dek a 0.5 fade 160, hook a 0.25; label pill seated; footWash a 0.3.
- Label: `.lab plain` "College Station", pinned left of and above the column top via CH.project.

## Acting (TXT.act)
- one-place-ping: a pale ring spreading from Brazos over the state and fading (opacity 0 at t=0).
- marker-slide: the glass slide lifts a few cm and turns +-0.22 rad.
- brazos-glaze: the column's emissive breathes (0 at t=0).
TXT.film(R, { develop, seconds 9.5 }) before TXDECK.finish.

## Renders
1. camera far too close (5 units): column huge, state unreadable; qa refused on hook contrast and seam rules in dek.
2. failed: map_check MISPLACED (screen-space projection) and label offscreen. Fixed with world-space extent, label left.
3. state readable, type overflowed into the footer, flat screen-blue field.
4. state lifted, Gulf textured, TXT.sky warned NO SKY IN FRAME; East Texas cropped.
5. studio instead of sky, camera pulled back: whole state; column thin, slide invisible.
6. shorter column, larger slide, DP facets: slide visible but nearly transparent.
7. glass made pale cyan and more opaque, label moved up. Final.

## Gates (render 7)
qa WARN fails=0 warns=2: "top-loaded composition: the bottom third carries 73% ..." and "TXT: ROOM IN FRAME [r1]. A
verdict, not a defect". value_register ok (mid 0.700, grey mid 0.007, vivid 0.777, near black 0).

## Still weak
- The Brazos column is about 35 px wide and reads close to a 3D bar-chart pin; its wall still shows thin vertical
  light and dark facet stripes. The slide on top is small at 432 px.
- Lower 40% is plain Gulf behind the type (qa's top-loaded warn).
- Next: a closer camera cropping West Texas slightly, or a slower column with a fillet/bevel at the top edge and a
  soft violet glow pooled at its foot; a brighter specular glint on the glass slide.

## After render 7
- Render 8 (no visual change, same value_register numbers): develop now lays a precomputed seat layer (CH.seat and footWash
  blurred once into an offscreen canvas) over each GL frame, because the strict motion plate spent over 30 minutes and was
  killed at the background limit while nine plates shared the GPU.
- Strict motion plate: first run killed at the time limit, unmeasured. A second run (log render-08/plate-log.txt) was
  still running when the coordinator stopped plate reruns (they rerun one at a time in Phase 19b). I started no further runs.
  Three actors rigged: one-place-ping (fn), marker-slide (fn), brazos-glaze (fn emissive).
- Second strict plate run ended EXIT 143 (terminated by SIGTERM, no verdict printed). Motion still unmeasured; left for Phase 19b.

## Round 2 rebuild (concept 2, fresh artist)
Findings: r1 critic 4.6 rebuild (a county map with a pin reads as any Texas story, nothing says "not every form"; violet
column read as a box chart); flow critic: the picture argues location while the headline argues one type.

Concept built: ONE DRAWER OF ONE KIND. A bank of six violet enamel pathology slide cabinets (14 narrow drawers each, built
in the slide from TXT.roundedBox parts: sides, overhanging top cap, recessed plinth, dark navy inner face, runner shelves,
drawer fronts with a blank card in a holder, two pull posts and a hanging tube bail) stands on the studio sweep with its
backs at the foot of the wall. One drawer (unit 0, row 6) is pulled 0.34 m: a steel tray with a slotted liner holding a
4 x 12 grid of chassis glass_slide models, all the same violet and rose smear (seeds cycle over six, stain 1.6). Every other
drawer shut (checked in code: one open of 84). The slide count is illustrative, not a figure; FIG stays {} and the code throws
if it is not. Kept apart from frame 9: no bench, no window, no slide box, cool overhead light, standing furniture at room scale.

Camera and light: perspective fov 36 from the front left, raking high three quarter down into the drawer (CH.aim puts the
drawer at screen 330,960); TXT.studio(CH.studioOpts, wall 0x2456c4, top 0x1b2f8c); TXT.deckRig key az -38 el 52; CH.pool
cool white i 1.1 on the drawer. A 2D lens in develop: two blurred copies of the still (10 px radial from the drawer, 24 px
along the bank's run up and right) cut once from the rest pose, so the receding shut drawers go soft and the type sits on
them quiet. The mask is zero over the drawer and bail, the only moving parts, so the film reuses the layers.
Type: top right column, hook left 546 top 150 width 454 (3 lines, fit max 98), dek follows width 450 at 24 px. Seats:
furniture seats a 0.5, hook+dek a 0.55 fade 170, footWash a 0.42.
"College Station" label DROPPED (the picture no longer earns a place label): the .lab div is gone. Copy strings, kicker,
counter and claim ids c6 c9 unchanged. The brief's map acceptance lines (Texas outline, Brazos raised) no longer apply.
Acting: open-drawer-ease (fn, drawer eases 4.5 cm further out and back, period 4.6 s) and bail-swing (swing x, amp 0.55,
period 1.7 s). Motion plate NOT run this round (showrunner's order).

Renders (r2 numbering continues the render dir's attempt counter):
1. camera too close, cabinet filled the frame, type over handles: qa REFUSED (seven "text struck by a drawn rule" on the dek).
2. bank against the wall, camera back: bank still rises up right behind the type (any line below eye recedes upward); qa
   REFUSED, same strike rules.
3. added the lens layer: qa still refused (unit 1 behind the dek not blurred enough).
4. radial plus linear lens, stronger seat: qa pass WARN; card holder rims read gold (accent breach risk), tray blown out.
5. holders cool enamel, pool 1.1, blue liner, lilac floor: qa pass (WARN, only ROOM IN FRAME), value_register ok (grey mid
   0.003, vivid 0.775). Weak: all violet, blue liner hid the smears, drawer small in frame.
6. camera closer (CAM -0.86, 1.78, ZB+1.5), pale white liner (smears read violet and rose again), warm default floor back,
   radial lens 340 to 700 px: better picture, but qa REFUSED four "text struck by a drawn rule" on the dek (unit 1's drawer
   edges behind it were outside the blur).
7. (one past the six, only to clear the qa refusal) linear lens from 0.0 to 0.3 along the bank, dek seat a 0.6, kicker seat
   a 0.35: qa pass, WARN fails=0 warns=3 (ROOM IN FRAME verdict and two "COULD NOT BE MEASURED" rule notes on the dek);
   value_register ok (mid 0.611, grey mid 0.082, vivid 0.645, near black 0). Final.

Self score 7.0. Still weak, for the next hand:
- The whole bank is one saturated violet enamel; at 432 px it leans candy or toy. A second, darker enamel on the carcass
  or a satin grey steel would make it read as lab furniture.
- The depth of field is a 2D masked blur, so the near drawers of unit 0 stay sharp while unit 1 at the same depth goes
  soft; a real depth pass would be more honest optically.
- The pale lilac wash top left is the foot of the sweep wall seen past the bank (kicker contrast once warned 3.7 to 3.9).
- Motion plate unmeasured (not run this round by order); actors are open-drawer-ease (fn) and bail-swing (swing).

## Round 3 rework (fresh artist, against r2-slide-08.json, 6.8)
Findings fixed: (1) the open drawer's bed read as a flat white card printed with smears; (2) the shut drawers gave no sign
they hold other kinds. Flow.json names frame 8 only to approve its place after 7; nothing to fix there.
Changes, all in out/2026-12-23/slides/slide-08.html (concept, camera, type, copy, FIG {} and claim ids c6 c9 unchanged; no
copy string changed, nothing to sync to copy.json):
- New `tray(dg, rows, pick, flip)`: steel tray (now `brushed-steel-tray`, metalness 0.55), a navy ribbed liner
  (`navy-plastic-liner` 0x2c2f86, InstancedMesh ribs 1.1 mm at a 6.8 mm slot pitch), a steel divider strip standing proud in
  front of each row, and chassis glass_slides CLONED from six K.make prototypes (clones share glass, frost and smear texture,
  so about 300 slides cost six textures) standing on their long edge, Euler 'YXZ' (-PI/2, PI/2), smear face toward the
  camera side, frosted end to the front. ROWS 5, slides per row from the tray width; count illustrative, code throws if the
  open tray holds fewer than 60. Smear stain 3.6 (denser), frost taken to lilac 0xb9b3e6 so it does not blow out.
- Other kinds: blank cards in six tints (cream, mint, pink, sky, lilac, pale lime; no gold) on every shut drawer, open
  drawer's card cream. Three drawers ajar 4.5 to 5 cm in shade (unit 0 rows 2 and 10, unit 1 row 4), one row of slides
  each, their glass, frost and smear retinted teal, lime, blue, cyan (a warm pink tint was dropped: it read salmon, near
  the accent). Count check now: one open, three ajar, the rest shut.
- Light: carcass enamel deeper (0x3a2a9e); pool narrowed (radius 0.3, i 1.25, 0xfff6ee); directional key x0.78 so the
  bank sits a little lower than the open drawer.
Renders (attempts 17 to 22 in the render dir): 17 slides on edge on a pale liner, read white; 18 denser smear, frost
dimmed, still pale; 19 navy liner and 6.8 mm pitch, smears read violet in rows; 20 card tints saturated, ajar slides flipped
(only white top edges showed); 21 tinted glass and frost on the ajar slides, crack now shows colour (pink read salmon);
22 pink swapped for lime. Final gates: qa pass WARN fails=0 warns=1 (ROOM IN FRAME verdict only); value_register ok
(mid 0.625, grey mid 0.096, vivid 0.666, near black 0).
Self score 7.6. Still weak: the bank is still one saturated violet enamel and leans toy at 432 px; at 432 the tray's
slides read as white ribbing more than as stained glass (smears show at full size); the ajar drawers' colour is a sliver
a stranger may miss; the shadow of the open tray on the drawers below is faint. Actors unchanged (open-drawer-ease fn,
bail-swing swing); motion plate not run (showrunner's order). Round-2 file kept at out/2026-12-23/tmp/slide-08.r2.html
and runs/carousel/2026-12-23/round2/slide-08.html.
