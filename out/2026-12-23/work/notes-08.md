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
