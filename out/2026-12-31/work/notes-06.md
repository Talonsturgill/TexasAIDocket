# Slide 06 notes (artist, first build)

## Concept
The toy fleet on the Texas board: exactly FIG.providers (745) die cast toy ambulances parked nose to tail in even rows on a thick golden plywood Texas map board lying on cobalt wool felt. Picked over a dispatch lamp board (reads as UI) and a real depot aerial (turns to grain). See runs/carousel/2026-12-31/briefs/slide-06.concepts.md.

## Build
- Outline: TXGeo.outline + texasProjection, mainland ring only (islands dropped), scaled to BOARD_W 2.4 m, extruded 0.045 m with a 6 mm bevel, CH.woodMat golden birch.
- Packing: each row is a band; runs where the whole band is land take floor() toys centred in the run. Toy length L is searched down (0.09 to 0.03 m, 10 row phases) until the count is exactly FIG.providers. Throws on count mismatch (every InstancedMesh count), on any toy corner off the board, on any toy in the type box, on no gap, and if the fleet owns under 0.34 of frame height.
- Toy: built in the slide (no kit toy exists): rounded box module, cab extruded from a side profile with bevel, raked windshield, side glass, cobalt stripe + cerulean pinline, light bar, corner lamps, chrome front bumper, grille, headlamps, rear door seam and windows, roof unit, four tyres with chrome hubs. Merged per material with K.merge, one InstancedMesh per material (11 draw calls). Rows alternate direction; tiny seeded jitter.
- Camera: CH.ortho parallel, EL 47 deg, YAW 9 deg from due south; frustum fitted so the board spans x 30 to 1050 with its low point at y 1206.
- Light: TXT.sky(R, W) (deck world, IBL), deckRig key az -60 el 31 (turned for this frame), tight shadow bias for the small scale, KEY_SCALE 1.18. A soft warm SpotLight pool; a second SpotLight with a four pane sash gobo lays a window patch on the open felt at the lower left.
- Type: hook top right, right aligned, 3 lines (left 556, width 444, fit 64 to 80); dek 27 px right aligned under it (left 624, width 376) beside the Panhandle. CH.seat on hook+dek, kicker and counter.
- Motion: TXT.act fn on the lit lamp InstancedMesh (plus additive halo InstancedMesh driven by it) (light bars of toys switch on in a seeded order, flashing), TXT.act blink on the clear centre lamps. TXT.film with develop.

## Renders
1. Failed: toys in type box (yaw 14 leaned the Panhandle into the type).
2. Draft (check off): strong picture, but blotchy felt, type over the Panhandle.
3. YAW 0, felt finer: reads flat, like a chart; felt streaky.
4. Studio instead of sky: massively overexposed. Reverted.
5. Sky back, YAW 9 EL 47, board 45 mm, type reflowed: clean; felt streaky, empty lower left.
6. Isotropic felt, window sash light patch at lower left: good morning feel; patch too large, touched c32 c34.
7. Smaller warmer patch, key 1.18: c32 c34 contrast warn 4.0.
8. Draft flag removed; type clash check now per box (hook, dek) not their union; footer seats added (.src, .tx-site). qa WARN with fails=0, warns=1 (NO SKY IN FRAME only); value_register ok (mid 0.691, grey 0.018, vivid 0.714, near black 0).
9. Motion: first probe changed_share 0.0009 (tiny lamps). Added one additive red halo per answering toy (zero scale at rest) and a faster start ramp: probe changed_share 0.0046, ok, weak []. Verification render identical register numbers.

## Self score 7.8
Weakest: at 432 px the fleet reads as a white textured fill inside Texas rather than 745 separate ambulances; each toy is about 26 px long at 1080, which is the price of showing all 745 at once. Also the felt has a faint vertical streak in the upper left, and the window patch reads lavender rather than warm on cobalt.
Next, if reworked: tighten nose to tail gap (KX 1.10) and row pitch (KZ 0.66) for a larger L; crop the lower felt so the board sits larger; warm the window patch.

## Known warnings
- qa warn "NO SKY IN FRAME": the camera looks down at a tabletop; TXT.sky is there for the IBL. TXT.studio in its place overexposed the frame.
