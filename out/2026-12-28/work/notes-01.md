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
