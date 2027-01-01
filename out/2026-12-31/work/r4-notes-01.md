# Slide 01, round 4 repair (2026-12-31)

Findings: art_review.r1.json slide 1 (refused: boxy navy bumper with cube caps, flat smeared cream tread plank, void
under the body, warm spill stops at the sill, flat blue door windows, smeared kick panels) and critiques/r3-slide-01.json
(7.1: spill not continuous from bay to road, top 38 percent a heavy cobalt plate). Fixed in one pass in
out/2026-12-31/slides/slide-01.html. Chassis untouched. Camera, composition, headline position and words unchanged.
`const TXT = init(THREE)`, TXT.frame, TXT.add, TXT.snapshot kept.

## Key finding about this camera
The rear axle of the kit's pickup chassis is at z -1.64 (box rear at -3.95), and the lowest ray of this camera meets the
road at about z -3.8, UNDER the step. So the road in front of the step is out of frame: everything visible below the
bumper is road under the overhang. The pool therefore lies there (z -1.35 to -4.1), brightest under the nosing in the
picture and widening toward the lens, so it reads as the doorway light carried down off the step.

## What changed
- Lifted the kit's flat plate plank (M.plate at y 0.56) and navy bar (M.black at y 0.55) and the slide's own old step
  and cube dock bumpers (throws unless exactly two kit meshes are hidden).
- New rear step assembly in a group `under` on the ambulance: tread deck (galv-steel-tread) with an instanced field of
  raised diamond lugs (cast-steel-lug, alternating 45 deg), a brushed steel edge lip, a steel channel and two hangers
  back to the rails, a rounded rubber nosing (rubber-bumper, r 0.06) with two ribs, ribbed rounded corner dock bumpers,
  a lugged stainless threshold on the sill, a rear apron (painted-steel-frame) closing the body between sill and step
  with a brushed scuff band.
- Underbody: frame rails, crossmembers, box cross-sills, axle with lathe differential and pinion, leaf springs with
  rubber bushes, a spare hung flat on a cradle, fuel tank, tailpipe with chrome tip, mud flaps, an indigo shade at the
  axle. Axle position read from the seated v-tyre bounds (throws if out of range).
- Spill: spot moved outside under the roof cap (Y1-0.14, z1-0.14), aimed at the step (intensity 46, casts shadows,
  1024 map), low warm point over the threshold, fan-shaped pool decal (soft smoothstep edges, 0xffa870, opacity 0.8).
- Door kick plates: brushed stainless, txSurface false, roughness 0.46, metalness 0.62, finer low-contrast brushing.
- Door windows: glass is now a PlaneGeometry so the whole morning-view texture shows, stronger diagonal sheen, a warm
  glint. (Render 6 showed oak blobs in the view reading as floating saucers; removed after the last render, unrendered
  but a pure deletion from the canvas texture.)
- Sky: zenith 0x1a4cc0, horizon 0x94d4ff, haze 0xffb482, horizonGlow 1.5, span 0.64. Seats lowered: hook a 0.24
  fade 220, dek a 0.38 fade 190. qa raised no contrast warning.
- Act: kept monitor glow/spill/halo/screen beat, door swing, pool breathing; added spill-light intensity breathing.
  Probe: ok, changed_share 0.0427, none weak, none unrigged.

## Renders (render-01d)
1 baseline (r3). 2 fail (axle z check too strict). 3 assembly in, but deck dark (spot inside the bay, floor shadowed
it), big shade ellipse, site-line strike fail. 4 spot outside, pool under overhang, qa pass; navy ladder of rails read
as a tray, rubber read brown. 5 rubber darker, rear apron closes the ladder, pool stronger but hard-edged (a rug).
6 soft pool, window planes. Final gates (6): qa pass, 0 fails, 1 warn (SKY IN FRAME verdict); value_register ok
(median L* 53.4, grey mid 0.065, vivid 0.552, near black 0.053).

## Still weak
- From a 0.95 m eye the tread deck top only shows as a lug edge; the rubber nosing and the dark apron make a heavy
  band across the lower third.
- The pool is a decal on road under the overhang, not a lit shadowed spill; honest reading is fine at feed size.
- Cabinet fronts and the ceiling hot spot are unchanged from round 3.
