# Frame 7 notes, THE AUTHORIZATION (c137 c138)

## Concept
Concept 1 of `out/2026-12-17/briefs/slide-07.concepts.md`: the lot's entry checkpoint from the arriving lane, boom raised
across the cobalt sky, booth unmanned, lane empty, the full fleet_lot beyond. Chosen because the raised arm over an empty
lane says both halves of the headline (nothing to pay, nothing that comes down) and it is an outdoor medium shot between
frame 6 (plan relief) and frame 8 (macro).

## Camera and light
- Perspective, fov 38, camera in the arriving lane's left side at about 3 m eye, looking -z; CH.aim puts the boom hub at
  screen (600, 905). Local frame = world (no set rotation): the deck key az -60 el 24 already sits behind the camera's
  left, so the booth front and left faces take it and casts run away and right across the lane.
- TXT.sky(R, TXT.V2_WORLD.wonder), TXT.ground asphalt in CH.ASPHALT, CH.pool on the gate, CH.rigSpec map 4096 size 34.

## Kit and chassis
- K.make('checkpoint_gate', { boom: 0.62 (about 53 deg), reader 'lit', lit, beacon false }) (beacon off so no amber
  near the accent). The arm group is found by its rotation.z; K.make's centring shift is recovered from it (M()).
- K.make('fleet_lot') with the three coded blocks from FIG (Tesla cobalt, Waymo limestone, others mesquite), cols 150,
  rotated so rows run away from the gate; the entry lane looks down the aisle at the cobalt / limestone boundary.
  Throws if lot.userData.count != FIG.dec14_total or the blocks do not sum to it.
- chain_link_fence 1.8 m off both sides at the boom line, pavement_bar lane edge dashes, a hand built condenser fan.
- Checks: FIG keys exact; blocks sum; lot count; the raised boom spans at least 360 px of frame width (throws).

## Type
Headline top left in the sky, forced break "No fee." / "No expiry." (a br, no word changed), fit 96 to 138, dek follows
at 27 px, width 540, all in the quiet left sky; the boom owns the right. CH.seat on hook+dek and dek, furniture seats.

## Motion
TXT.act: boom swing z amp 0.022 period 2.4, reader screen blink, condenser fan spin 9 rad/s. develop(cx, t) holds all 2D
work; TXT.film(R, { develop, seconds 9.5 }).

## Renders
1. First build. Headline broke "No fee. No / expiry."; booth glass black (lit false); lot started 16 m past the gate so
   near car ends read as boxes; contrast warn 3.0 on the dek over the horizon.
2. br in the headline, booth lit, lot to -44 m, dek seat strengthened. Contrast warn cleared. Lot still boxy at the near
   row ends; a streetlight poked into the dek; a white curb read as a stray plank.
3. Lot to -62 m, streetlights and curb removed. Lot now a thin distant band; the middle of the frame is an empty asphalt
   plain. Weakest: the lot does not read as full.
4. Eye to 4.6 m, lot to -36 m, a 1.25 m boxwood hedge (K.make shrub) along the lot front. Lot reads fuller but the
   horizon rose into the dek: qa REFUSED on drawn rules crossing the dek glyph band.
5. Eye 4.0 m, boom hub aimed at (612, 985) so the horizon drops under the dek; hook fit 92 to 118, dek 26 px width 610.
   qa pass. Lot rows still ran away from the camera so every row read as a container bar with honey ends.
6. Lot turned (rotation PI, cols 300): rows cross the view, every car shows its nose and gap, the coded blocks lie in
   depth (cobalt nearest, limestone, mesquite in the fog). Lot paint and cab glass clearcoat cut so no gold glare reads as
   the accent. Booth glass replaced (the lit room was a flat beige card): a canvas glass holding the sky, two streaks, a
   dim warm room with a counter line and stool back. Hedge gap only the drive. qa pass (1 warn: sky in frame verdict),
   value_register ok (vivid 0.714, grey mid 0.059, near black 0.076).

## Still weak
- The lot's cars are the chassis's low detail boxes; at this distance they read as cars but a critic may call the near
  rows boxy. The nearest rows are all cobalt (the blocks fill in index order).
- The boom stands at about 53 degrees, a partial raise, so it can cross a third of the frame.
- Lower left is plain asphalt and the fence; the island's foot runs under the claim ids.

## Motion plate
`motion_plates.py --strict` on render 6: ok, 285 frames over 9.5 s, acting_share 0.915, acting_shot_share 1.0.
It took 57 minutes, about 12 s a frame, because develop runs the full TXDECK.finish grade on every frame. A first run
under `timeout 900` was killed partway and left a 2.3 s clip; it was run again with no timeout.

## Self score 8.0
Concept and composition hold: the raised boom crosses the sky on the right, the type sits in the quiet left sky, the
full lot runs to the fog. What keeps it under 8.5 is the lot's low detail cars and the large plain lower left.

## Round 2 rework (fresh artist, 2026-12-18)
Findings: r1 critic 7.3 (lot built from boxes, read as a tray of bricks; boom floating beside a thin post with no
counterweight housing; wanted door, step, blank payment window, grime, a long low key throwing the boom's cast across the lane
toward the camera); flow.json 7.5 (lot untextured boxes; chain link a flat diamond texture). Type kept top left as ordered.
Changes, in one pass plus three follow ups:
- Lot: every stall whose centre projects inside the frame (margin 90 px, within 420 m) now holds the kit crossover
  (seeds 3/5/8 per coding paint, metallic false, no sensors), instanced part by part from the low detail car's own matrix
  (lot.matrixWorld x body matrix x part matrix), as frames 1 and 5 do; the low detail car is zeroed there and stays only
  outside the frame. Throws unless kit + low detail == FIG.dec14_total and kit >= 200.
- Key turned with TXT.deckRig light { az 150, el 15 }: a long low honey key from beyond the gate on the lane side, so booth,
  cabinet, boom and hedges cast long violet shadows toward the camera across the asphalt; the lane lies warm. Shadow box 46 m.
- Operator: kit cabinet at z -2.1 (hidden behind the booth) and the kit reader pedestal (the "thin post") hidden; a new
  operator brought to the island nose (model z 1.5): bolted base plate, rounded cabinet, lid lip, door seam, louvres, hasp,
  a cast pivot boss, and a cast counterweight with side plates on the arm's tail. The kit arm moved there; nose bollard hidden
  so the hub reads. Pivot recomputed; the boom-span check still holds (it bleeds off the right edge now).
- Booth: a door on the left wall (glazed upper, kick plate, lever) and a concrete step; a blank payment window on the front's
  lane end (dark sash frame, brushed steel shelf on brackets) with the card reader under it (its green screen is the blink);
  a seeded grime film climbing the base front and left wall.
- Chain link fences replaced with clipped boxwood hedge runs (K.make shrub) along the same line.
- Gate contact moved to an invisible island proxy: the kit footprint included the arm's reach and laid a dark blot on the lane.
- Camera [-3.6, 4.0, 16.6], pivot aimed at (630, 968): keeps the island's edge off the site line (render 1 of this round was
  refused for a drawn rule through texasaidocket.com) and Math.random replaced by a seeded LCG (refused as unseeded).
- txMotion seconds 9.5 -> 8 (fleet_lot rule). Acting parts: boom swing, reader blink, condenser fan spin.
Renders this round: 4 (1 refused: unseeded random + site line struck; 2 key turned; 3 operator forward; 4 nose bollard off).
Gates on render 4: qa pass, 0 fails 1 warn (SKY IN FRAME verdict); value_register ok (vivid 0.579, grey mid 0.111, near black 0.065).
Still weak: the right quarter of lane asphalt is plain; the boom's own cast is one of several long diagonals, not a lone
striped bar; the nearest lot rows are all cobalt (blocks fill in index order). Door is on a wall seen nearly edge on.
Self score 8.3.

Motion plate (round 2, after render 4): motion_plates.py --strict ok, 240 frames over 8.0 s, acting_share 0.911, acting_shot_share 1.0, 77 min on the shared CPU.
