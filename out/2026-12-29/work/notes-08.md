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

## Rework round 1 (fresh artist, 2026-12-30)
Findings: r1 critic 6.4 and flow both asked for a low lens at the foot, a ramp that climbs, four countable bare rows at the
TOP, no lawn plain; gates-r1 asked for dek/src/site contrast over 4.5.

What changed (concept #1 reversed to the planned bottom-up shot, the brief's own plan):
- Ramp restated: CD 0.8, NC 9 (5 laid + FIG.months_left bare at the top), 1 in 12, RW 2.4, climbing along -z from z 0.
  ramp group rotation.x = +SLOPE. prism() mirrors its profile to -z (winding flipped).
- Bare rows: each its own raked sand bed, tones alternating light/dark so the four read as four at 432; a galvanized
  screed pipe at each row's lower edge; one pink mason line per row on two K.make('lath_stake') flagged stakes; mallet
  on the first bare bed; one paver set down loose on it.
- Waiting stack: timber pallet with 6 courses of pavers on the landing at the ramp's top (centre-left).
- Rails restored (brushed steel on posts, both walls, rail height 0.8) because they are what makes the ramp read as a
  ramp and as climbing; cheek wall coping raised to 0.3 above the surface.
- Steps: a compact flight of 4 risers (0.36 treads, bronze nosings) beside the ramp's top on the right, outer cheek wall.
- World: lower plaza of big limestone flags (own canvas texture), upper terrace with ashlar retaining face + parapet,
  hedges in rows (yaupon/boxwood), a limestone arcade with round arches, plaster gallery and terracotta tile roof
  far back (TER_Z - 70) so it stays a thin band under the dek. No lawn, no far trees, no benches, no sprinkler.
- Live oak: replaced the kit oak by an out-of-frame alphaTest leaf canopy plane (overhead, behind the lens) so only its
  dapple lands on the near paving (helps footer contrast). Rigged with an fn drift.
- Camera from (-0.3, 1.4, 1.3) look (0.45, 1.0, -5.6), fov 45. Sun az -58 el 27. Eye 1.4 is the lowest that keeps the
  far bare row >= 30 css px (check throws under 30; at eye 1.3 it was 27 to 29).
- Type: hook top left (left 80, top 132, width 660, 2 lines "The digital ramp / is due in April"), dek width 880
  4 lines, seat a 0.55; furniture seat a 0.62. qa: the contrast warns are gone (only SKY IN FRAME warn).
- Rig: canopy drift (dapple moves), 4 string lines hum, 8 stake flags swing amp 0.28. Probe ok, changed_share 0.1778.

Renders this round: 6 (+3 that threw on the row check). Last: qa WARN (fails 0, warns 1 SKY IN FRAME), value_register ok.

Still weak: the near laid pavers are big plain slabs with soft blotchy dapple (the canopy shadow is soft, not leafy); the
ramp's slope reads through the rails and the steps more than through the paving itself; eye is 1.4 m, not the brief's 0.7.

## Round 3 (fresh artist, 2026-12-30), from r2 critique 6.8
Fixes asked: (1) ramp must visibly climb, walls/rails/steps rising with it; (2) bare rows a thin stripe, bottom third blank slabs -> camera forward, last laid course + four sand beds own the middle.
What changed:
- Camera now stands ON the laid ramp, crouched: CAM_D 2.3 (d along the ramp), eye 0.8 over the paving, x 0.3, fov 50, look (1.1, eye-1.0, -CAM_D-10). Horizon kept at ~y 600 (css) so the arcade roof line stays under the dek (a higher horizon put the roof edge through the dek lines: qa FAIL "text struck by a drawn rule", render 2).
- Steps: flight now spans exactly the bare section, ST_D0 = (NC-BARE)*CD, TREAD = run/STEP_N, so each tread sits beside one bare row and rises the same way. Bronze nosings thicker.
- Sun az -100 el 40 (slightly from the front-left) so the risers fall shaded and the treads lit.
- Bare beds: screed pipes removed (they doubled every row boundary and made the count ambiguous); one pink string per row at its lower edge; beds alternate sand orange 0xdc8a52 / rust 0xa05030 with stronger tine rake marks (bump 5.5); a dark wet trench at the lip. Loose paver removed (it hid row 0); mallet moved onto row 0.
- Laid courses: square 0.4 pavers, two per course depth, running bond; nearest two courses bigger round and a hair of tilt. PAVER_T 0.08 for a taller lip. Terrace hedges lowered to 0.7.
- Checks: row depth >= 30 px each (throws), and bare-section centre in frame (corner check dropped: beds now bleed past the frame sides on purpose).
Renders: 5. Last: qa WARN (fails 0, warns 1 SKY IN FRAME), value_register ok (vivid 0.717, grey mid 0.007). Probe ok, changed_share 0.0287.
Still weak: the climb reads through the stepped flight beside and the rising rail more than through the sand itself (from on axis a 1 in 12 looks almost level); sand is very saturated and could be read as painted boards; the near two laid courses are big plain slabs with no worn corners.
Backup of render 4 state: out/2026-12-29/work/slide-08.r3-render4.html; pre-round state: out/2026-12-29/work/slide-08.r2-pre-r3.html
