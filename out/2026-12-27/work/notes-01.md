# notes-01, frame 1 of 9, 2026-12-27 (poolguard, LOOK V2 watch)

## Concept (from runs/carousel/2026-12-27/briefs/slide-01.concepts.md, pick 1)
The empty stand at dusk. A city pool seen wide from a raised shallow end corner. FIG.models (19) swim rings drift on lit
turquoise water and the tall white lifeguard_chair on the near right deck stands empty, umbrella up, rescue tube hung.
Picked because the empty chair and all 19 rings both read at 432 px. Frame 2 is a flat close quilt, so a deep wide
outdoor perspective is unlike it.

## Camera, light, type
- PerspectiveCamera fov 42, eye [0, 3.0, 0], look [-1.6, 2.72, -20]. The horizon sits near y 650, so the sky holds the type.
- The chair is placed by ray: the deck point under screen CHAIR_PX [884, 1196]; the pool is laid out from it (right coping
  1.35 m left of the chair, 10 x 18.5 m, near end 3.4 m nearer than the chair). Chair rotation.y -1.08 (faces the water).
- Light: the chassis key az -62 el 16 (no override), v2watch copy with key 0xffd2b0 i 4.8, fill i 1.1, horizonGlow 1.25.
- Type: hook top left (left 72, top 148, width 560, 3 lines, fit 80 to 98), dek data-follow 22, width 520, 29 px, all in
  the violet sky above the tree line. CH.seat on .hook,.dek a 0.5 fade 150, furniture seats a 0.5, footWash 0.45.

## Build
- Kit: lifeguard_chair (empty, checked: no person or child inside), pool_ring x 19 (+ a mirrored submerged half each, kit
  tag renamed so the count stays 19), chain_link_fence x 8, palm x 4, crape_myrtle x 5, live_oak x 2 (right side only),
  shrub yaupon hedge x 10 behind the fence, K.finish.chrome pool ladder (TXT.tube rails, rounded steps).
- Built in file: deck slabs round the pool hole (canvas cool deck texture, 'conc-pad'), tiled walls with a cobalt mosaic
  waterline band, sloped floor with 25 cm tile grid and four navy lane lines with T ends, Voronoi caustic emissive layer,
  bullnose cast stone coping, 8 underwater lenses with 6 point lights, transparent clearcoat water with a ripple normal map,
  a deeper tint plane. No TXT.ground (it would cover the basin), so no pebbles; TXT.contact(chair, {dirt:false}).
- Checks that throw: FIG keys exactly `models`, integer; rings placed == FIG.models; scene pool_ring count == FIG.models;
  no ring colour green-leaning or near the accent; every ring's projected edges inside the frame and above y 1240.
  Placement: deterministic first seed (from 1919) whose greedy fill seats all 19 with world spacing 1.25 m, screen boxes not
  overlapping, out of the stand's screen box and clear of the claim ids corner.
- Act: 19 rings bob, drift and turn (fn), water ripple and caustic offsets drift (fn), 6 underwater lights pulse, rescue tube
  swings. TXT.film seconds 9.5. Probe: ok, changed_share 0.1698, no unrigged, no weak.

## Renders (successful)
1. First picture: worked; rings clumped and overlapping in the far rows, qa warned dek crossed live oak tops.
2. Screen-space ring spacing, lower myrtles, palm moved: rings distinct; qa still flagged the dek over the left oaks.
3. Left oaks removed, hedge behind fence, chair raised a little: qa pass (worst contrast 4.0 warn on dek).
4. Submerged ring halves (rings now float), seat 0.5, palm moved off "AI?": qa pass, 1 warn (sky in frame verdict only),
   value_register ok (vivid 0.692, grey mid 0.013, near black 0.023).

## Still weak
- The chair is seen from its back three quarter, a thin white tube frame; the empty seat reads but not strongly, and the
  umbrella crown bleeds off the right edge.
- The deck right of the pool is a broad plain pink field; the chair's cast falls mostly off frame right.
- Underwater lenses are not visible from this angle (the near right wall is foreshortened).
