# Slide 01 notes (artist, round 1)

## Concept
Concept 1 from `runs/carousel/2026-12-28/briefs/slide-01.concepts.md`, changed after render 1: the sweeper's shadow goes on a
**panelled MSE retaining wall** beside the ramp, not on the ground. At a 1 m eye a shadow on the ground is squashed to a thin band
(render 1 showed it). On a wall facing the camera it reads as a full silhouette. The lit WRONG WAY sign stands close on the right
shoulder in front of the wall. A low sun from the left throws the side profile of the out-of-frame street sweeper (hopper, cab with
beacon bump, a round gutter broom under the cab) up the wall beside it.

## Camera, light, type
- Camera: 50 degree fov, eye at [0.1, 1.0, 0] in the lane. CH.aim puts the sign's face centre at px (872, 296).
- Key: TXT.deckRig with light { az -80, el 3.6 }, key radius 3 (hard shadow), rigSpec shadow size 24, map 4096, target [2.2,1.2,-10].
- World: a copy of the deck's v2explainer, sunDisc 0, clouds 0.22, zenith 0x1a54c2.
- Type: bottom left on the navy lane, under the yellow edge line. The hook is fitted to 2 lines (66 to 80 px) and the dek is
  26.5 px wide over 610 px. The hook's top is worked out so the dek ends at y 1200. CH.seat a 0.6 on hook and dek, the counter
  seat at a 0.66 (it sits over the pale wall).

## Kit and helpers
exit_ramp (flow 1, length 120), wrong_way_sign (lit 1, 44 leds, face emissive set to 0.13, colour tinted 0xffc4a6 to fight the
pink), street_sweeper (driver false), live_oak x5. Concrete footing collars at the posts. The wall is built here: a box with a
canvas panel map and bump (1.5 m panels in running bond, fin form liner, joints, rain streaks), a plinth, a rounded coping, and a
galvanized two-rail railing. The sweeper is placed by a loop that moves it left until no mesh bounding box meets the camera
frustum, at rest and at the end of its drive. The page throws if that fails or pushes it off the ramp. FIG is empty and checked.

## Motion (probe ok, changed_share 0.041)
led-wigwag (two LED banks alternate, both full at t=0), gutter-broom spin x2, sweeper-creep drive +z 0.2 m/s over 1.9 m (the
shadow slides up the wall), beacon-flash (amber point light carried by the sweeper, 0 at t=0, peaks at 22).

## Renders
1. Sign in the sky-top-left layout, sun from the left: the ground shadow is invisible at 1 m eye height. Switched to the wall.
2. Wall plus shadow: the shadow is two narrow blobs and the type sits on the pale shoulder (contrast 3.9).
3. Camera into the lane, el 5.5: bigger shadow. qa fail: the shoulder edge and the sweeper's ground shadow run through the hook's glyph band.
4. Raised the scene (sign px y 296), smaller dek, hard key radius 3: qa pass. Shadow is crisp: hopper, cab.
5. el 3.6, wall 3.3 m: the full profile climbs the wall and a round broom shows under the cab. A beacon at 70 at t=0 washed the
   shadow amber and turned the lane violet. Bad.
6. Beacon back to 0 at t=0. Final.

## Gates (render 6)
qa WARN, fails 0, warns 2 (canvas text 'WRONG' from the chassis sign texture; SKY IN FRAME verdict). value_register pass
(mid 0.278, grey mid 0.073, vivid 0.543, near black 0.011).

## Still weak
- The shadow reads as "a big truck". Only one gutter broom reads as round, and the beacons are small bumps. A stranger may not
  name it a sweeper, which suits this beat but undersells "two round brushes".
- The sign face still renders hot pink, not true sign red (grade plus emissive). Next step: cut the face emissive to about 0.06, or
  take the LED glow sprites down.
- The lower 40 percent is a plain navy lane carrying the type. It has texture but little incident, and a critic may call it an
  empty field.
- The counter's seat makes a soft blue smudge on the pale wall, top right.

# Repair round 1 (fresh artist, 2026-12-29)
Findings fixed: r1-slide-01.json (ultramarine carpet road, type on the road, shadow on a wall, pink sign, lavender posts, woodgrain wall)
and the ruling (sign and posts own the right side from a camera about 1 m up, true red, the sweeper's long shadow across the asphalt
toward the sign's foot with two round brooms, sweeper out of frame, no lime, headline in the sky).

## What the frame is now
- Camera [1.8, 1.0, 0], fov 38, CH.aim puts the sign face centre at (800, 318). Yaw about 13 deg right, pitch about -1 deg.
- Sign: kit wrong_way_sign scaled 1.25 (oversize ramp sign) at [4.3, -6.6] on the right verge, yaw -0.42. Face colour multiplier
  0xdccac4, emissive 0.03, clearcoat 0, specularIntensity 0.12, roughness 0.62. THE PINK WAS SPECULAR: a sun behind the camera
  mirrors straight off a glossy face into the lens. Killing the specular gives true sign red (sampled 249,6,20) and a white legend.
- Asphalt: lane and both shoulders repainted in this file (canvas map, bump, roughness map): navy tinted grey aggregate, polished
  wheel paths, oil drip line, crack seal, a patch. The kit's caliche shoulders became asphalt (throws unless 2 found).
- Rig: W2 copy of the deck world. Key az -14 el 9, radius 0.6, i 5.6. Fill cut to 0.42 (0x8088e0), ambient 0.26, rim 1.1: the
  stock indigo fill and ambient turned every shadowed surface pure ultramarine (3,46,157). Shadow camera 16 m square at 4096 and
  target [0.2,1,-3]: a 9 deg sun stretches texels 6x along the ground, a 40 m camera smeared every edge into blur.
- Sweeper: kit street_sweeper, driver false, yaw 100 deg, placed behind the camera by solving where the brooms' shadows land
  (SHADOW_AT [3.4,-8.0] at the end of its creep). Its gutter brooms ride raised on arms (x 1.3, y 1.9, z 3.7), each turned square to
  the sun, with a solid lathe core inside the bristles (the instanced bristles alone cast an almost empty lace shadow).
  Frustum check throws if any mesh meets the frame or holds the camera, at rest and at the end of the creep.
- Type: hook left 80 top 150 width 470 (fitted 3 lines), dek under it, both over the open sky, CH.seat 0.58. Oaks moved far right.
- Motion: led-wigwag (two banks), gutter-broom spin x2 (the bristly shadow edges flicker), sweeper-creep 0.05 m/s over 0.5 m (the
  shadow slides toward the sign), beacon-flash amber point light. Probe ok, changed_share 0.037.

## Renders (this round)
1. Camera on the shoulder, sun behind: sign face washed pale pink (specular), shadow invisible, asphalt still kit blue.
2. Specular off: sign true red. Asphalt still ultramarine, shadow lost in the blue.
3. Moved camera, warmed asphalt base: road now navy grey. No sweeper shadow visible in frame.
   Diagnostic (not a still, out/2026-12-28/work/diag01): overhead camera showed the brooms' shadows were lace (sparse bristles) and the
   body shadow fell left of the frame. Wrote out/2026-12-28/work/tmp/shadowsim.py, a box and disc shadow projector into this camera,
   to choose sun, heading and broom height without renders.
4. Failed render (creep drove a broom into the camera); start the creep back by its span.
5. Shadow in frame: body band from the left, two round broom shadows, but soft edged.
6. Tight shadow camera: hard, bristly broom edges. qa WARN 0 fails, value_register pass.

## Gates (render 6)
qa WARN, fails 0, warns 3: canvas text 'WRONG' (the chassis sign texture), SKY IN FRAME verdict, worst point contrast 4.4 on the
dek's first line (box mean 5.4). value_register pass (mid 0.626, grey mid 0.016, vivid 0.690, near black 0.009).

## Still weak (next artist start here)
- The shadow reads as two round brushes and a dark mass, but the cab and hopper profile is not readable: the body's shadow is a
  band at the far left edge and its top contour lands off frame. The physics fights it: at a 1 m eye a ground shadow is squashed
  by height/distance, and a 3 m truck behind the camera floods the foreground. The sim shows a stepped cab and hopper top only
  if the shadow tip sits 8 to 10 m out, which puts the tip behind the sign.
- The near broom shadow is large and partly under the footer wash, so at 432 px it can read as a blob.
- Near asphalt chips still read a little blotchy. The counter sits over the sign's battery box.

# Round 3 rebuild (final art round, 2026-12-29)
Ruling: keep the big true red sign and type in the sky; the shadow must read as a strange machine at 432 px; the place must read
as an exit ramp; the LED border must look lit; counter clear; oaks rooted; large motion. r2 critique (6.8) fixed in one rebuild.

## What the frame is now (slide rewritten; r2 version kept at out/2026-12-28/work/slide-01.r2.html)
- THE SHADOW IS ON A WALL THAT FACES THE CAMERA. Camera [1.2, 1.3, 4.5], fov 44, at the top (street end) of the ramp, where a wrong
  way driver enters. The lane falls away at 14 percent, straight to z -6, then curves left (radius 6) under a precast panel MSE
  retaining wall across the view (face z -16.4, top y 0.9) with its return along the right (x 6.5). All ramp geometry is built in the
  slide: centre line P(s), nearest(x,z) and H(x,z) give every height; a height field apron (pale caliche concrete, saw joints), the
  lane ribbon (navy aggregate asphalt), bevelled raised edge lines (white right, yellow far left), raised markers, a W-beam guardrail
  on posts and blockouts along the right shoulder, rounded coping, galvanized pipe railing on the right only (kept out of the dek).
- THE SHADOW'S OWNER is a flat outline (ShapeGeometry, DoubleSide, castShadow) of the sweeper's side profile, sized from the kit
  street_sweeper's userData.size (throws if the kit size drifts): ribbed hopper with hinge, chassis with wheel arches and a raised belly,
  raked cab with door and quarter window holes, mirror, exhaust stack, steps, two beacons, tyres, the gutter broom on its arm out front
  and the main broom under the belly, each broom a separate bristly star disc that spins about its hub. It stands parallel to the wall
  at z -3, off frame left, placed back along the sun from where the rear wheel's shadow must land (SH_REAR_X 0.6, lifted SH_LIFT 0.28 so
  the wheels sit on the wall foot, rolled to the foot's slope). Parallel planes, so the shadow is its exact copy. Frustum check throws
  at rest and at the end of the slide.
- Light: KEY az -50 el 13 (low sun behind the camera's left), key radius 0.25, shadow camera 30 m at 4096 aimed at [-2,0,-8].
  The shade side was lavender: every non-sun light is scaled by SKY_SHARE 0.32 and scene.environmentIntensity by ENV_SHARE 0.22,
  wall envMapIntensity 0.12. Now the shadow is deep navy on warm caliche.
- Sign: wrong_way_sign bottom 2.12, solar false (nothing under the counter), scale 1.25 at [3.6,-2.0], yaw -0.14, aimed to (800,330).
  Face specular killed as in round 2 (true red). LED lamps get additive glow sprites, an additive blurred bloom ring over the border,
  a red PointLight below the face (spill on the posts and footings) and an additive red pool on the concrete at the foot.
- Oaks: two, far right on the high ground behind the wall (x 30 and 41), kept out of the type.
- Type: hook left 80 top 122 width 500 (3 lines), dek 24 px under it, both over sky, CH.seat 0.6.

## Motion (probe ok, changed_share 0.142)
sweeper-shadow-slide (fn, outline moves +x at 0.3 m/s, the shadow travels along the wall toward the sign, about 2.8 m over 9.5 s),
broom-0 and broom-1 spin about their hubs (the bristly shadow discs turn), led-wigwag (two LED banks alternate, spill, pool and bloom
follow).

## Renders this round (6)
1. New concept works: truck profile on the wall. Oaks filled the sky behind the type, sign orange (spill light in front of the face,
   bloom too strong), pink ground, shadow pale lavender, qa refused (railing and canopy edges through the dek).
2. Sign true red, oaks moved, railing off the left. Shadow still lavender. qa refused (canopy edge in the dek band).
3. Sky light cut (SKY_SHARE): shadow darker, qa pass. Brooms small.
4. Brooms bigger and spikier, belly raised so the main broom shows, beacons larger, env cut: shadow deep navy.
5. Gutter broom moved forward off the front tyre.
6. Shadow shifted 0.3 m left so the gutter broom sits fully on the front wall. Final.

## Gates (render 6)
qa WARN, fails 0, warns 3: canvas text 'WRONG' (chassis sign texture), SKY IN FRAME verdict, worst point contrast 4.3 on the dek's first
line (box mean 5.4). value_register pass (mid 0.524, grey mid 0.136, vivid 0.424, near black 0.128).

## Still weak
- At 432 px the brooms can be read as two extra hairy wheels; the shadow says "a truck with something round and bristly", not yet
  "street sweeper" by itself (fine for the question beat, frame 4 answers).
- The lower right concrete apron is plain and carries a broad pink spill; the near lane is a dark navy field under the footer.
- The bevelled white edge line reads as a low curb near the camera.
