# notes-02, WHO HOLDS THEM (frame 2 of 9, 2026-12-17)

## Concept (concepts file: out/2026-12-17/briefs/slide-02.concepts.md, pick 1)
The whole lot, K.make('fleet_lot'), one stall and one low detail crossover per listed vehicle, 4,678 in all, filled in report
order: Tesla Robotaxi cobalt (nearest, largest), Waymo limestone, 16 others mesquite, with the last FIG.total_add_2wk stalls
carrying fresh dusk gold hairpin stripes and head lines at the far fill edge. Share reads as ground area because the camera
is parallel: every car the same size.

## Camera and light
- OrthographicCamera 210 m across, raked 35 deg down, turned -9 deg off the rows (rows rise gently to the right).
- COLS 195: 24 rows, 12 double rows, lot 527 m wide (runs off both sides; bands cropped equally, so band heights stay
  proportional). Lot rotated pi so stall 0 (Tesla) is nearest the camera. LOT_Y 845 is the lot's centre on screen.
- THE SKY TRICK: a parallel camera far away only ever meets the dome below its equator (txthree skyShare counts none, qa
  printed NO SKY IN FRAME on render 4). Fix: near -3000, camera slid onto the scene, far plane clips the ground in a level
  line at HORIZON_Y 118, and far is chosen so the dome (0.92 x far) covers the frame corners (rMin = hypot(hw,hh)*1.02)
  and every row above the line meets it above its equator (rMax = offset / sin(35)). Verdict now SKY IN FRAME.
- Key: deckRig light { az -50, el 34 }, CH.KEY_SCALE 2.1, shadow half size 290 m, map 8192, normalBias 0.05.
- Fog: linear THREE.Fog 0x5b5aa8 from just past the lot's far rows to the horizon line.
- 2D in develop: cobalt wash above the horizon, a peach horizon glow band, furniture seats, hook+dek seat (a .5 / .32 hook /
  .3 dek), footWash, TXDECK.finish last.

## Kit and chassis
fleet_lot (blocks from FIG, fresh [TOT-ADD, TOT), tail = stalls - TOT = 2), painted roof caps per block (InstancedMesh
copying each block's body matrices, block paint), gold hairpin legs 0.4 m and head line 0.7 m on the fresh stalls only
(material thermo-paint-fresh, accent, emissive 1.7), streetlight poles on the head lines every 30 stalls with CH.lampGlow
sprites, TXT.ground asphalt CH.ASPHALT 1800 m, concrete curbs at both lot edges.

## Checks in code (all throw)
FIG has exactly the six keys; NT+NW+NO === dec14_total; lot.userData.count === TOT; per block instance counts ===
FIG; roof counts === FIG per block; gold head lines === total_add_2wk; dome radius range non-empty.

## Acts
Two cloud blockers (layer 1, cast only, never drawn), each placed so its shadow waits just past the right edge at t=0 and
drives left at 15 and 18 m/s; pole lamp glows blink (period 1.1 to 2.6 s, duty .72). t=0 is the still.

## Renders
1. camera up-shift sign wrong, lot too high, ground ended in frame. 2. fixed; blocks read; src overlapped site line -> .src
   wraps (max-width 540). 3. roof caps, brighter key, wider gold. 4. others pill moved to the apron (qa refused a rule
   through it); NO SKY IN FRAME found. 5. near/far sky trick; dome rim showed in corners. 6. corner-covering dome, horizon
   glow. qa WARN (3 warns: sky verdict line, busy art under two pills), value_register pass.

## Still weak
- The gold stalls read faintly (olive gold over mesquite) at 432 px; the 532 sit inside the mesquite block by fill order.
- Cars are the chassis's low detail boxes; at 5 px a car they read as cars at 1080, as texture at 432.
- Near rows run under the claim ids at the bottom left; LOT_Y 815 would lift them clear (not rendered, six renders spent).
- The horizon is a hard level line (the far clip); the peach glow softens it.

## Motion (after render 6, still unchanged at t=0)
- Plate run 1 (strict): 6% acting. The cloud blockers sat on layer 1, and three.js's shadow pass tests the MAIN camera's
  layers, so they cast nothing; only the lamp blinks acted.
- Fix: blockers on layer 0 with colorWrite false / depthWrite false (drawn nowhere, still cast). A 2.5 s test plate read
  100% acting, but the shadows sat in frame at t=0 because TXT.sunDir() returns the CHASSIS light (el 24), not this frame's
  KEY (el 34). Shadow offset now computed from KEY. The t=0 plate frame matches the scored still (no shadows).
- A full 9.5 s plate takes about 55 minutes on the shared machine (8192 shadow map, 4,678 cars x roofs, wheels, cabs).
- Plate run 2 (strict, full 9.5 s): ok, acting_share 0.894, acting_shot_share 1.0, out/2026-12-17/work/render-02/plate/.
- NOTE: the source changed after render 6 only in the cloud rig (layers, shadow offset from KEY). The t=0 plate frame is
  the same picture as render 6, but render-02/slide-02.png was made from the earlier source, so re-render before binding
  hashes. Self score 7.5: the split reads in a second, the gold stalls are the weakest read.

## REWORK, round 2 (fresh artist, 2026-12-18)
Findings fixed in one pass (r1-slide-02.json, flow.json weakest_frames, gates-r1.json type cells):
- Camera: still a parallel (ortho) camera, kept on purpose so every car is the same size and share reads as area (flow asked
  for perspective, the slide critic for a true axonometric; the axonometric is the honest one). Now CAM_EL 35, CAM_AZ +20
  (was -9), SPAN 175 m (was 210), COLS 260 (18 rows, 9 double rows, tail 2). Flanks, roofs, glass and casts now show.
- Fill order flipped: no lot rotation, so stall 0 (Tesla) is the FAR rows at the top and the last FIG.total_add_2wk stalls
  (gold) are the NEAR rows beside the apron. Ortho keeps Tesla the largest mass (9 rows vs 6 vs 3) wherever it stands.
- Cars: fleet_lot now `cars: false`; the slide builds its own low detail crossover (extruded, bevelled side profile from
  the kit crossover's proportions: body, painted roof cap, raked glass greenhouse, four wheels), instanced per block.
  Checks: per block instance counts === FIG, glass count === dec14_total, placed === dec14_total, gold heads === add.
  Glass is dark violet navy (0x2b2944), not sky blue, so the cobalt block stays the only blue.
- Mesquite: CH.OTHERS is the spine's mesquite #5E7A4A (a green), the critic's "olive" is that albedo; left as the spine set it.
- Gold: legs 0.7 m, head lines 1.2 m, emissive 0.3 (higher washed it to salmon); reads as an orange floor under the two near
  mesquite rows.
- Type: hook moved to left 80, top 900 (centre about y 959, lower third, cell [0,2]); dek width 860 follows. Pills 24 px
  seated in drive aisles inside each block (aisle before the block's middle double row).
- Apron (qa FAILED top-loaded on render 1, bottom third 37%): concrete walk + second curb, a drive lane with dashed centre
  line and plain arrows, 150 rounded repair patches and oil stains, a lamp line on the walk. Bottom band now 51% (ratio 0.75, warn).
- Horizon seam: develop samples the sky just above HORIZON_Y (84) and lays it across the clip line, so no hard band.
- Seats lighter (hook+dek a .3) so the asphalt shows; furniture seats a .6 (kicker contrast warn gone).
- Acts: cloud shadows drive (17, 20 m/s), every pole lamp blinks (lot + walk), fresh gold emissive breathes (fn, t=0 rest).
  txMotion seconds 8.
Renders: r1 layout + cars (qa FAIL top-loaded), r2 apron + gold + glass (qa WARN), r3 gold wider, tones, seats (qa WARN 2
warns: SKY IN FRAME verdict, top-loaded ratio 0.75; value_register pass).
Still weak: the gold is findable at 432 px but subtle (an orange floor under green cars, not a stripe); the apron patches
read a little like scattered tiles; lamp poles stay thin.
- Strict motion plate (rework, 8 s): ok, acting_share 0.899, acting_shot_share 1.0, 53 min, out/2026-12-17/work/render-02/plate/. Self score 8.0.
