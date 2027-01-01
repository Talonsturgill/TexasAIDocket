# r2 notes, slide 09 (rework, round 2)

Findings fixed (r1-slide-09.json, flow.json entry for 7-9 craft):
- Fence comb: new plan cubic FENCE [[-3.15,-12],[-2.8,-36],[-1,-58],[9.5,-78]], runs away then swings right across the crest,
  so screen x rises every post (computed with a pinhole planner, out/2026-12-31/work/tmp09/plan.py). Far posts stand against sky.
- Horizon lowered to ~55 percent: EYE 0.6 m, PITCH 4 deg up (LOOK computed). hAt: rise to 3.4 m at 85 m, dip behind, far swells
  kept under the crest so the crest is the skyline.
- Type on sky, not wash: WORLD span 0.32, zenith 0x1850bc so the upper sky is cobalt; hook/dek seat a 0.5 fade 160 (was 0.56/130).
  Furniture seat a 0.58, foot wash a 0.4 (c10 c46 read 4.3 under the brighter front-lit road at 0.5/0.36).
- Road: own crowned cross-section mesh (25 columns): crown, two pressed wheel ruts, weedy crown tint, loose gravel berms sinking into
  grass, vertex colour + gravel speckle map + bump. Crown card grass removed; scatter avoids the road via per-2-point avoid boxes.
  Verge clumps seeded along both road edges (near 34 m). Loose gravel rocks on the near bed.
- Key moved to az 38 el 28 (behind right shoulder): the mailbox and post cast a long shadow back-left across the road, fronts lit.
- Mailbox at (0.64,-3.75), postH 1.15, whole box and flag in frame, ~55 percent of frame height.
- Ambulance on the road where it turns away past the fence end, AMB_S 33 m along; sits right of the mailbox post on the crest.
  Its act is now fn (placeAmb along the road with terrain height and pitch, YXZ order) plus lamp blinks; flag and door swing kept.

Checks in code: 31 posts == FIG.window_days; each post in frame; neighbour separation >= 1.8 post widths; no post rect overlaps the
mailbox body, door+envelope, mailbox post or ambulance; ambulance not behind mailbox; mailbox >= 1/3 frame; dek bottom 40 px above crest
and clear of mailbox.

Renders in work/render-09b: 1 (new layout, mailbox cropped right, contrast 4.1), 2 (mailbox back, deeper sky, ambulance hidden behind
post), 3-5 failed on the new ambulance-hidden check (moved it), 6 (key swung, shadow across road, contrast 4.2/4.3), 7 (seats restored).
Gates render 7: qa WARN fails 0 warns 1 (SKY IN FRAME verdict line only). value_register ok (grey mid 0.127, vivid 0.496, near black 0.009).
Motion probe ok, changed_share 0.0054.
Self score 7.8. Still weak: ambulance small at the right edge beside a tree; the lower left road is a broad pale field under the foot
wash; the camera-facing door is in cool shade; verge tufts are still blade cards up close.
