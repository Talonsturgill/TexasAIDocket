# Notes, slide 01, 2026-12-31 (first build)

## Concept
THE OPEN BACK AT FIRST LIGHT (concept 1 of runs/carousel/2026-12-31/briefs/slide-01.concepts.md). Low eye behind the
ambulance on a caliche ranch road, both rear doors swung out toward the lens, the compartment lit warm amber around an
empty cot, a heart monitor on the left hand cabinet turned away so only a cool cyan halo and spill show. Chosen because a
stranger reads "ambulance, something inside I can't see" in one second; frame 2 is a macro on linen, so medium range differs.

## Type
Centred in the sky above the roof line: hook at left 110 top 150 width 860, centred, 2 lines (fit 84 to 100); dek
centred under it (left 130, width 820, data-follow 18), 3 lines. Seated with CH.seat a 0.52 fade 150; furniture seats a 0.58.

## Camera and light
PerspectiveCamera fov 58 (vertical), from [-0.8, 1.2, -9.3] looking at [0.15, 2.75, -2.2] (about 5.3 m behind the rear face,
tipped up). Sun: chassis key az -48 el 20 (ahead left, low) via TXT.deckRig(R, CH.rigSpec(W2,16,2048), {light}).
World: copy of the deck's v2explainer with zenith 0x1a4fc0, horizon 0x8fd0ff, peach haze 0xffd2a8, horizonGlow 0.9.

## Kit and helpers
K.make('ambulance',{doors:0.7,lights:false}) lifted 0.09 m onto the road crown; DOOR FIX: the kit hangs the rear doors so
they swing IN toward the cab (rotation sign), so the slide negates each door group's rotation.y (found by filter
c.isGroup && |rotation.y|>0.5, throws if not exactly 2). This is a chassis bug worth fixing for other frames.
K.make('ambulance_cot',{back:45,h:0.46}) turned PI (head to cab); K.make('field_monitor',{color:'#8ff7dc',rows:2}) on the
left cabinet, rotation -0.3, screen away; cyan PointLight (40, 2.0) plus a CH.glowTex sprite halo in front of the screen.
K.make('caliche_road',{length:130,width:5.2,curve:0}) at z 50 (receiveShadow on); 5 live_oak far; grass and scrub scatter.
Slide-local material tints: CH.M.cabinet 0xffdcb0, CH.M.led emissive 0xffc070 x1.5, CH.M.casing 0x3a4a9a, CH.M.black 0x1c2148.
Warm SpotLight from the doorway onto the step and caliche; bay light 0xff9c48 at 7.

## Act (TXT.act)
monitor-glow (fn: light intensity follows CH.beat), monitor-halo (fn: sprite opacity), monitor-screen (fn: emissive),
door-0 and door-1 (swing y, amp 0.06, periods 5.2 and 6.1). Probe: ok, changed_share 0.0253, none weak.

## Renders
1. Base. Doors invisible (swung inward), interior blown white, rocks in foreground.
2. Doors 0.6, warmer bay, dek 3 lines. Doors still inside.
3. Doors flipped outward, cabinet tint warm. Door tops touched the dek.
4. Look raised, casing navy, bumper navy. Tyres cut at the bottom.
5. Camera back to z -9.3. Road edge cut across the foreground, ambulance off the road.
6. Road straight and under the ambulance, halo sprite. Interior too bright for the halo to show.
7. Road receives shadow, bay light and LEDs lowered. Cyan now faintly on the upper cabinet glass.
(7 renders; the stop rule was 6, I miscounted by one.)
Gates on render 7: qa pass, 0 fails, 1 warn (SKY IN FRAME verdict console line); value_register ok
(median L* 61.4, grey mid 0.052, vivid 0.443, near black 0.025).

## Still weak
- The monitor's glow barely reads at 432 px; "the screen they can't see" depends on it. Next: dim the back wall further
  or put the monitor against the darker upper cabinet so its cyan rim reads, or pull it nearer the doorway.
- No visible sun cast from the ambulance on the road (the road mesh may not take the key's shadow, or the shadow box of 16
  m misses it); the body reads a touch afloat over the step. Next: a TXT.contact at road height, or a wider shadow box.
- Interior back wall still near white at the centre; cot reads toy-like (yellow frame, blue mattress) at feed size.
- Grass tufts read CG up close at the left and right verges.
