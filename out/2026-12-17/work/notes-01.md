# Frame 1 notes, 2026-12-17 (artist, first build)

## Concept (concepts file: out/2026-12-17/briefs/slide-01.concepts.md, pick A)
The lot from the lead stall. A sensor-roofed kit crossover, cobalt solid clearcoat, nose toward a 3.4 m camera in a
freshly striped stall at the front edge of a lot of exactly FIG.dec14_total stalls, every stall holding one vehicle.
Rows rake off at 18 degrees into a peach haze under a cobalt sky. Chosen because a stranger gets "one robotaxi, thousands
more behind it" in a second, and the headline's question sits on a field of identical cars. Neighbour frame 2 is the lot
from above, so this keeps a perspective camera at stall level.

Paint choice: every car is the deck's cobalt (the brief's plan for the lead car, and "identical crossovers" for the field).
FIG on this frame carries only the total, so the field is NOT split into company coding blocks here; frame 2 does that.
A critic may read all-cobalt as "all Tesla" once frame 2's coding is known. The alternative would be an uncoded paint;
the brief asked for cobalt, so cobalt stands.

## Camera, light, world
- Set group in lot-local metres (rows along +x), turned so the camera bearing is world az -130, lead car at the origin.
- Camera 10.6 m from the lead car, 3.4 m high, fov 38, CH.aim puts the lead car's centre at (560, 1035). Horizon near y 565.
- World: deck v2wonder via TXT.sky(R, W with clouds 0.06) (clouds off so the clearcoat carries clean sky).
- Key: TXT.deckRig light override { az -75, el 12 }, CH.KEY_SCALE 1.35. Honey from the left and slightly ahead,
  casts run to the lower right.
- SHADOW FRUSTUM: CH.rigSpec(W, 26, 4096), target 14 m ahead, distance 60, shadowFar 140. A frustum of 80 m (size 80,
  distance 120) put the WHOLE scene in shadow (key had no effect, renders 2 to 4 identical). Proved by a tmp copy with
  castShadow off. Outside the 26 m frustum the far field is lit unshadowed, with instanced contact shades under each car.
- Ground: TXT.ground asphalt 0x5c4878, size 2600, tile 2.4.

## Kit and chassis
- K.make('fleet_lot', { blocks:[{n: TOTAL, color: CH.TESLA}], cols 120, wear 0.32, stops false }); checks
  lot.userData.stalls === TOTAL and count === TOTAL, throws otherwise.
- Near field: every stall in view within 125 m has its lot car hidden (instance matrix scaled to 0) and carries the kit
  crossover (sensors true, metallic 0) instanced from one K.make prototype, mesh by mesh. Lead car is its own K.make.
- Check: nearList + farList + lead === FIG.dec14_total, lamps === TOTAL, throws on mismatch.
- Fresh stripes on the lead stall: TXT.roundedBox 0.112 x 0.008 bead white 'thermoplastic-paint'.
- Paint material ('v-paint') txSurface = false: the surface pass mottle read as frost on every hood.
- Type: hook left 80 top 150 width 880, fit 70 to 92, 3 lines in the sky; dek follows (28 px, width 720).
  Seats: hook+dek a 0.5 fade 170, dek a 0.34, site a 0.7, src a 0.45, footWash 0.34.

## Motion
- TXT.act spin on 'lead-lidar' (a dark band with three lit windows round the lead car's dome, 4.2 rad/s).
- TXT.act fn 'roof-lamp-wave': one roof status lamp per vehicle (InstancedMesh, TOTAL of them), a wave of light runs out
  from the lead stall at 38 m/s, lamps behind it stay lit; at t = 0 only the lead car's lamp is lit.
- develop(cx, t) does drawImage, seats, footWash, TXDECK.finish; TXT.film(R, { develop, seconds: 9.5 }).

## Renders
1. First look: strong sea of cars, but flat blue, no casts; site line struck by a stall stripe (qa FAIL).
2. Key az -60 el 15, camera closer, clouds 0.06, stronger seats: qa pass, same flat look.
3. metallic 0.2 (still 0.55 metalness in kit, any truthy value): no change.
4. metallic 0: no change. Diagnosed the shadow frustum (above) in tmp.
5. Shadow fix, VIEW_AZ -18 (lead car centred, neighbours either side), key az -75 el 12: casts and lit flanks appear.
6. Key x1.35, warmer asphalt, paint surface pass off, hook seat 0.5: qa WARN 0 fails 1 warn (sky in frame verdict),
   value_register ok (near black 0.180, vivid 0.772, grey mid 0.030).

## Still weak
- Nearly monochrome cobalt; the honey key reads lavender on blue paint. A warmer, lower key or a peach bounce on the
  asphalt would sell the wonder tone.
- The kit sensor stack (white pad, dark dome) is chunky and reads a little toy at this size.
- The lead car is not distinct from its neighbours; its fresh stripes are hidden under the car body.
- A neighbour's blank plate sits just left of the site line (qa passes).
- Motion plate: see the end of this file.

## Render 7 (after the six, to verify a code change before the plate)
- Plate text mesh ('v-platetext') left off every car and the lead car: blank plates, no glyph marks.
- Key colour 0xffc890 (warmer honey). Seats and foot wash painted once on a transparent sheet laid over every frame.
- Film: shadowMap.autoUpdate false after the still, GL at 1080 x 1350 for film frames. The first plate run with the
  full cost (13.8 M triangles, 208 instanced kit crossovers at 57.7 k triangles each, shadow pass every frame, seven
  canvas blurs a frame) ran over an hour on a shared machine without finishing and was killed.
- qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (near black 0.180, vivid 0.776, grey mid 0.027).

## Motion plate, run 1 (strict): FAILED, 0% of frames act
- The one-shot lamp wave (tiny roof lamps) and the small lidar ring do not register at the check's 270 px analysis
  width (scripts/sound_motion_check.py: 32 px blocks, 3% of a block's pixels past 14 grey levels, 2 blocks, half the
  frames). Note the check masks reel rows 0.58 to 0.76 and 0.13 to 0.21, which on this plate is roughly plate y 820 to
  1170, i.e. the lead car's roof and hood: acting has to happen in the second and third rows or at the bottom.

## Render 8 and plate run 2
- Added a status band (MeshBasic sleeve, instanced) round the middle of every near car's sensor dome, lead car
  included; at rest it is dark navy like the dome. 'status-ripple' fn: every lamp and band lights in rings running out
  from the lead stall, period 2 s, 18 m apart, faded in over 0.5 s so t = 0 is the still with all lights at rest.
- Still: unchanged look, qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (near black 0.182, vivid 0.776).
- Plate run 2 (strict): ok, acting_share 0.904, acting_shot_share 1.0, 285 frames, about 23 minutes on the shared
  machine. Plate: out/2026-12-17/work/render-01/plate/slide-01-plate.mp4.

## Final state
- 8 still renders (2 spent on the shadow frustum bug, 2 past the six cap: one to verify the plate-text and film-cost
  edit, one to verify the status band rig before the strict plate).
- Self score 7.5. Weakest: an all cobalt field under a key that reads lavender, so the wonder tone's honey and peach
  live only in the horizon band; the kit sensor stack (white pad, dark dome) reads a little toy at the lead car's size.
- Next fixes if reworked: warmer and lower key or a peach bounce on the asphalt; a slightly lower camera so the lead
  car's nose and fresh stripes own the bottom edge; consider whether all cobalt reads as "all Tesla" beside frame 2.

## Repair round 2 (rework artist), from r1-slide-01.json (7.0) and flow.json
Findings: side glass read as orange wood grain, windscreens as flat opaque navy slabs; cars overlapped with no stall to
point at; footer sat on the lead car's bumper; lead car not separated from the cobalt field. Type place unchanged (top band).

Changes, one pass (renders 9 to 12 in render-01):
- ROOT CAUSE of the wood grain: the kit crossover's glass material is named 'v-coat', and txsurface's word table reads
  'coat' as FABRIC. Every 'v-coat', 'glass' or 'wscreen' mesh on the lead car and the instanced near field now takes a
  frame-built MeshPhysical glass ('v-glass-tint', txSurface false, receiveShadow false): dark tint 0x0b1222, metalness 0,
  ior 2.3 (lead) / 1.9 (field), clearcoat 1, its own equirect env (cobalt zenith, lavender mid sky, peach horizon, violet
  below); the lead car's env adds a honey band of low sun across the upper sky. The kit fix (rename v-coat or add a
  glass word) is a machine queue item, not this frame's.
- Camera: CAM_D 10.6 -> 13.6, FOV 38 -> 33, HERO_AT (545, 968); camera height is SOLVED from HORIZON_Y 528 so the horizon
  stays under the dek (about 3.4 m). Lead car's nose, plate blank and wheels now clear the footer; stall lines show in front.
- Stall wear 0.32 -> 0.14 (crisp white lines); near-car jitter cut (yaw 0.035 -> 0.012 rad, position 0.16/0.2 -> 0.06/0.08 m).
- Peach rim: SpotLight 0xffb48c i 4.2, cone atan(3/26), hung about 55 deg high behind and right of the lead car, no shadow
  (a first placement at 33 deg mirrored a white glare off the neighbour's hood; moved up).
- Dek width 720 -> 880 (two lines). txMotion seconds 9.5 -> 8 (fleet_lot rule).
- Gates on render 12: qa WARN fails 0 warns 1 (SKY IN FRAME verdict), value_register ok (near black 0.065, vivid 0.747,
  grey mid 0.032).

Still weak: the honey streak on the lead windscreen reads as a pale lavender band, not clearly honey; the paired rows sit
back to back (the chassis lot has no aisle between a pair), so cars behind the lead row still overlap in depth; white
sensor pads read a little toy at feed size; the key's hood hotspot is a large white bloom.
- Strict motion plate (round 2): ok, 240 frames at 8.0 s, acting_share 0.949, acting_shot_share 1.0, about 43 minutes on
  the shared machine. Plate: out/2026-12-17/work/render-01/plate/slide-01-plate.mp4. Self score 8.0.
