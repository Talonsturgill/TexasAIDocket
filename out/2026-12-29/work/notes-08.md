# notes-08, frame 8 "The digital ramp is due in April"

Concept (runs/carousel/2026-12-29/briefs/slide-08.concepts.md #1): stand on the upper campus walk and look down a limestone ramp
beside stone steps; the four nearest courses (FIG.months_left) are bare raked sand between string lines, a pallet of pavers and
a mallet waiting. Why: a bottom up view (the plan) foreshortens the top rows to ~9 px each at 432 so they can't be counted;
from the top they are the biggest thing in the frame.

Camera: eye 1.6 m on the upper walk, ~3 m behind the first bare row, looking down the ramp, fov ~55. Light: noon-ish sun az -75 el 38
from the left so the live oak beyond the steps throws dapple across the ramp. World: TXT.worlds v2people tuned bluer.
Type: top right in sky.

## Build (as shipped from the first draft)
- Kit/chassis: CH.boot, CH.stage (fov 54), TXT.sky(R, W2) with W2 = v2people tuned to a deep blue noon (zenith 0x1a3fbe, sunDisc 0),
  TXT.deckRig light az -38 el 34 (behind-left of the lens, so rails/walls cast forward and the stair nosings read), CH.rigSpec(W2, 28, 4096).
  K.make live_oak (framing tree top left at -13.5,-9 plus far oaks on the left/centre horizon), shrub hedge, bench x3 on the cross walk.
  TXT.ground lawn at y = -RISE, TXT.scatter grass (green colours), TXT.roundedBox pavers/sand beds/steps, ExtrudeGeometry prisms for the
  ashlar cheek walls and segmented coping, TXT.tube handrails and mason lines, TXT.lathe mallet.
- Camera from (-0.3, 1.6, 3.45) looking at (-1.6, 0.93, -9.5). Horizon ~y 620; bare rows y ~1010 to 1220; steps lower left with bronze nosings.
- FIG checks (throw): exactly months_left bare row groups, laid + bare = NC courses, every bare row projects >= 34 px tall and in frame.
- Rig: live oak swing (z, amp 0.018, 4.2 s), sprinkler arm spin (3.2 rad/s; sprinkler at 5,-9.5 is small/maybe off frame),
  five mason lines 'fn' hum. Probe: ok, changed_share 0.0426.
- Type: hook top right in the sky (left 352, w 648, right aligned, fit 80 to 92, 2 lines), dek follows, CH.seat a 0.42 fade 150.

## Renders
1. first draft from top of ramp: horizon under the dek (qa rule strike), steps out of frame, pallet cut off, coping read as wood.
2. lower pitch, wider hook: steps still hidden, oak shade put whole ramp in violet; qa pass on rule but safe margin warn.
3. hook inside 80 px margin, 6 risers, trees made to cast: oak shade still over ramp; steps read as flat planes.
4. sun turned to az -38 el 34, oak moved back, coping ashlar: ramp sunlit; steps weak.
5. bronze stair nosing strips (steps now read), benches on cross walk. qa WARN.
6. paver stack moved into frame: it struck the site line (qa FAIL) and hid the first bare row -> removed.
7. (gate fix verify) stack removed, green turf tufts. qa WARN (contrast 3.6 to 4.1 worst point on dek/site/src), value_register ok.

## Still weak
- Mid ground lawn is a plain flat green field with tufts; the far horizon is bare apart from three oaks.
- Laid pavers read slightly pale and uniform under the pink grade; the oak in the top left is a dark cut out.
- The "waiting stack of pavers" from the plan is not in frame (no place for it that does not hide row 0 or strike the footer).
- Sprinkler rig likely off frame; motion is carried by the oak sway and the line hum.
