# Frame 4 notes, TESLA ROBOTAXI (2026-12-17)

## Concept (concept 1 of out/2026-12-17/briefs/slide-04.concepts.md, the directors room plan)
A woman in the bluebonnet shirt (CH.WOMAN, pose look_up, headPitch -0.62) on the wonder studio sweep between two
plate_stack columns: left, the October 29th stack of FIG.oct29_tesla plates stopping near her hip; right, the
December 14th stack of FIG.dec14_tesla plates rising past her head, its top FIG.tesla_add_2wk plates edged in the
accent. Picked because two whole stacks against a person of known height read "2.1 times" in a second; neighbours are
a plan relief (3) and a drone aerial on the lot (5), this is a studio eye-level medium shot.

## Camera and light
Perspective, fov 28, from [0.1, 1.45, 6.9] to [0.1, 1.25, 0]. Key turned to az -55, el 30 (front left), so her turned
back and the stacks' near faces take the key; casts run back and right across the sweep. TXT.studio with
CH.studioOpts() widened to w 14, d 11, h 7, radius 1.6. Fog 0.004.

## Build
- Stacks: K.make('plate_stack') with bands of 23 plates each (bandsOf), each band drifted a few mm and up to about
  0.6 deg in yaw (drift) so the edges step like a hand stacked pile. Short stack at x -0.8, z 0.4, yaw 0.55; tall
  at x 0.8, z -0.35, yaw 0.3 (staggered depths so the two do not line up like bars in a chart).
- The top plate of each stack is its own one-plate plate_stack set down askew (0.5 and -0.45 rad), counted in the
  stack. The tall stack's top plate is gold and counted in the gold.
- Grey sides: tint 0xd2dcff, metalness 0.6, roughness 0.26, clearcoat 0.6 (txSurface 'brushed'). Gold sides:
  metalness 0.72, roughness 0.3, emissive accent 0.04 at rest.
- Checks that throw: FIG keys exact; dec14 - dec01 == add_2wk; round(dec14/oct29, 1) == multiple; Oct 29 to Dec 14
  day count == days; short stack count == oct29; grey == dec01; gold == add_2wk; tall total == dec14; tall height
  == dec14 mm.
- Pills `lab plain` (not the accent) pinned from the projected stack tops: October 29th right of the short top,
  December 14th above the tall top.
- Type: headline top left at left 80, top 146, width 500, fitText 54 to 70 over 4 lines; dek data-follow 22, width
  440, 25 px. This is the quiet column above the short stack and left of her head. Seats: hook+dek a 0.5 fade 150,
  dek a 0.3 fade 70, pills a 0.3, furniture a 0.5, footWash a 0.3.
- Motion: TXT.act fn 'newest-plate' (the gold top plate lifts 16 cm and turns once every 3.2 s, at rest for the
  first 45 percent); TXT.act fn 'october-count' and 'december-count': a ring of emissive light (cool white on grey
  bands, accent on gold bands, gaussian half width 7 cm) climbs each stack at the same 0.45 m/s, so the December
  stack takes 2.1 times as long to count. It ramps in over 0.4 s so t = 0 is the still.
- Plate 1 (gold-breath fn) measured 0 percent acting: sound_motion_check masks rows 0.13 to 0.21 and 0.58 to 0.76,
  decodes at 10 fps 270 wide and needs a 14 grey level change in 3 percent of a block's pixels in 2 blocks per
  frame pair; a slow emissive breath and a plate inside the masked top row never register. Replaced by the scans.
  develop(cx, t) draws the GL canvas, seats and washes; TXT.film wraps develop + TXDECK.finish; the still ends with
  TXDECK.finish(cx).

## Renders
1. First build, stacks in line at z 0, metalness 0.85: stacks read peach and paper like, gold read brick red, dek
   contrast warn 3.4.
2. Metalness 0.5, askew top plates, stronger dek seat: dek warn cleared; stacks read as pale paper reams.
3. Staggered stack depths and yaws (breaks the bar chart line up), metalness 0.8: depth better, stacks still warm.
4. Grey sides metalness 0.92 cool tint: mauve brown, worse.
5. Metalness 0.6, cool tint, clearcoat: clean lavender silver stacks with a vivid gold top. Kept.
6. Rig only (count scans replace the gold breath); the still measured identical.

## Gates (render 5)
qa pass, fails 0, warns 1 (console note "TXT: ROOM IN FRAME [r1]", a verdict, not a defect). value_register ok:
median L* 55.5, grey mid 0.040, vivid 0.632, near black 0.005.

## Still weak
- The stacks could read as paper reams or a 3D bar chart: at this distance a plate is under a device pixel, the
  top faces are edge on from eye height, so nothing says "license plate" but the dek. A fix: a slightly higher
  camera (about 2 m) with an embossed rim and slot decal on each top plate, or a closer crop where the band steps
  show plate edges.
- The type block is the classic top left column; it is where this picture is quiet, but a critic may call it the
  default.
- The woman's hair reads as one dark mass from behind.

## Motion plate (strict)
Plate 2 with the count scans: ok, acting_share 0.851, acting_shot_share 1.0, 285 frames, 9.5 s
(out/2026-12-17/work/render-04/plate/slide-04-plate.mp4). A plate takes about 29 minutes here with nine artists
rendering at once; run it in the background with a long timeout (the 30 minute default killed one run).

## Self score
7.8. Weakest: the stacks can read as paper reams or a 3D bar chart, since nothing at this distance says
"license plate" but the dek.

## Rework, round 2 (fresh artist, findings r1-slide-04.json 7.5, gates-r1 type cell [0,0] kept per repair order)
Changes in one pass, then tuned:
- Plates: both stacks turned long edge (0.305 m) to camera (short yaw 0.16, tall -0.14); bands of 7 plates (was 23)
  with 6 mm / 5 mm / 0.026 rad drift and a per band shade jitter (0.9 to 1.0) so the column steps like stacked stock.
  Grey sides cool aluminium 0xc0cef2, metalness 0.32, clearcoat 0.8, anisotropy 0.7, env 0.65 (higher metalness
  reflects the peach sweep and turns mauve or pink). Gold sides: accent map kept, metalness 0.12, clearcoat 1.0,
  env 1.2 (metalness 0.38 to 0.72 rendered orange red, the dielectric clearcoat brings it back to the accent hue).
- Short stack's top plate dressed with an embossed rim (rounded ring inset 8 mm, bevelled) and two mounting slots
  (violet asphalt, no text). The tall top is above eye height, so it is not dressed.
- Camera raised to y 1.72 (look 1.22), x shifted to -0.08 so the short top face shows and the woman clears the dek.
- Key turned to az 48, el 32 (front right): the woman is turned to a lost profile (rotation 1.98) toward the tall
  stack at the same depth (tall z -0.02, woman 0.16, 0.3), so her upturned jaw and cheek take the key. Casts now run
  to the lower left across the sweep.
- Type seat lightened from a 0.5 fade 150 (the navy blob) to a 0.4 fade 220 with a dek 0.3 fade 100.
- December 14th pill moved 50 px left into the safe zone.
Renders r2-1..r2-4: r2-1 gold orange, contrast 3.5/3.2; r2-2 metal gold more orange; r2-3 dielectric gold reads
accent; r2-4 cool silver sides, kept. Gates r2-4: qa pass fails 0 warns 3 (ROOM IN FRAME verdict; worst-point contrast
4.4 headline, 4.5 dek, box means 6.2 and 5.4). value_register ok (L* 61.4, grey mid 0.053, vivid 0.601, near black 0.002).
Still weak: the face in lost profile is small but readable as the kit face (hair a helmet); the stacks are honest
columns that at a glance may still read as pale reams; a small cast smudge where the askew top plate shades the gold.
Motion plate (strict, after r2-4): ok, acting_share 0.809, acting_shot_share 1.0, 285 frames, 9.5 s, about 42 min
(out/2026-12-17/work/render-04/plate/slide-04-plate.mp4). Self score after rework 8.0.
