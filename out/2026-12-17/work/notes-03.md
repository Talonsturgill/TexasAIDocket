# Frame 3 notes (FOUR REPORTS)

Concept (concepts file pick 1): tide lines on the striping plan. TXBENCH plan relief, chassis key az -60 el 24 (relief takes
the chassis key), TXLOOK.sky2d + TXLOOK.reliefLight('wonder'). The lot at the chassis scale (CH.STALL 2.7 x 5.5, 7.3 aisle),
K = 100 stalls a row, filled in the same index order as fleet_lot (pair, side, column). M = 4.3 css px per metre. Every stall
below FIG.dec14_total is striped; stalls [dec01, dec14) carry a gold thermoplastic pad (accent). Four bullnosed limestone
curbs (5.6 px half width, 6.2 px proud, scaled for read) step across their rows at stall index = each total. Beyond the last
curb, fresh unpainted asphalt is the type floor. Paint wear steps by report period (older = more worn).

Checks in code: six FIG keys; totals rise; dec14-oct29 == total_add_7wk; Date.UTC day count == days_oct29_dec14; every
stall maps back to its index; painted == dec14_total; gold == dec14-dec01; each curb's stalls-before == its total; the
type clears the last curb, the claim ids, the margin.

Type: hook bottom left on the fresh floor (2 lines), dek follows; pills (lab plain, never accent) above each curb's east run.
Motion (own window.txMotion, relief has no TXT.film): curb top highlights pulse in report order (t 0.5 to 9.6), glass-bead
glints twinkle over the gold pads; both zero at t = 0. develop(c, t) draws the baked relief, overlays, seats, TXDECK.finish.

## Renders
1. qa pass (warns: safe zone margin, busy under pill/kicker), value_register ok (vivid 0.835, grey mid 0.047).
   Weak: reads as a barcode / chart (stucco-like asphalt noise, nothing that says "parking lot"); claim ids collided with the
   site line. 
2. Fixes: finer asphalt aggregate, tyre-worn aisle lanes, light poles on round bases throwing the key's long casts
   (illustrative, uncounted), claim ids wrapped to 470 px, everything raised 20 px.
   Render 2 failed in code (pill 0 in the counter band); pills moved to the west run, left aligned at x 72.
3. qa FAIL top-loaded (bottom third 22% craft: the type floor at the bottom was dead); poles read as scratches.
   REWORK: the tide now RISES. y = Y0 - (z - Z0) * M, stall 0 off the bottom, Dec 14 curb at y ~560, Oct 29 at ~1190;
   the type sits top left on the unpainted fresh lot above the high water mark (the quiet this picture makes). Poles removed.
   Added thermoplastic one-way aisle arrows (no lettering), bolder wheel stops.
4. qa FAIL: pills 'November 16th' / 'December 1st' struck by aisle arrows. Fix: no arrows behind the pills; wheel stops
   shortened (they read as a rail); per-line paint wear; a key pool (keyMask) on the gold band.
5. Pills given an opaque navy pill background (rgba(20,32,94,0.9)) to knock out the row edge behind 'December 1st': qa pass
   (WARN only), value_register ok.
6. Curbs taller (9.5 px proud, 6 px half width), castLength 55, a stronger warm soft-light wash from the upper left.
   qa pass, 0 fails, 6 warns (safe zone 80 px on the hook at x 72, busy art under the site line, claim ids and
   October 29th pill over the striping, console FRAME03 lines). value_register ok: vivid 0.852, grey mid 0.047,
   near black 0.005.
Self score about 7.5. Weakest: at 432 px the stepped curbs over the striping can read as a stepped chart rather than a
lot; the top 40 % (unpainted fresh asphalt under the type) is a plain violet field. Next: real lot furniture on the
unpainted lot (a concrete island nose, a drain grate) without implying future stalls; a more visible key pool.
Motion: develop() runs TXDECK.finish per frame, so the plate is slow (~2 s a frame).
Motion plate (--strict): ok, acting_share 0.968, acting_shot_share 1.0, 285 frames, 18 min (TXDECK.finish per frame is the
cost). Plate at out/2026-12-17/work/render-03/plate/slide-03-plate.mp4.

## Rework, round 2 (fresh artist, 2026-12-18)
Findings: r1 critic 5.9 (plan view reads as a striped chart / barcode, hairline curbs, copper gold, opaque pill plates,
top-left type), flow weakest (barcode twin of frame 2, lane arrows, curbs lost), gates-r1 (4 opaque inline plates).
Before-rework copy of the slide: out/2026-12-17/tmp/slide-03.r1-before-rework.html.

What changed (one pass, same concept, same checks):
- CAMERA. The relief is still TXBENCH, lit by the chassis key (az -60 el 24, locked by TXBENCH) in plan, but the plan is
  now a world-metre canvas (MP 14 px/m, about 2600 x 3650, relief ~19 s) and a camera pass re-projects it through a low
  raking long lens: pitch 26 deg, distance 300 m, aim X 172 z 350, focal set so the Dec 14 curb is 11 px/m at y ~1100.
  Rays that pass a curb first take the curb (parallax march against the analytic curb height), so each curb shows a lit
  top, a shaded face and its violet cast. Far rows dissolve into TXLOOK.sky2d haze (fog z 277 clear to z 232 gone).
  Newest stalls nearest: unpainted fresh lot in front, Dec 14 curb ~y 1100, gold band, Dec 1 ~810, Nov 16 ~595, Oct 29 ~510.
- Dropped the lane arrows and wheel stops. Curbs 1.3 m proud, 1.8 m wide (scaled for read), elliptical shoulder.
  Gold pads fill each stall (inset 0.2 m), gold2 lifted toward honey (#f7bd86), base stays the accent #E0956A.
- Pills: class lab plain (TXLOOK.css), no inline background, 24 px; each sits right of its curb's step above the upper run;
  Dec 14 stands on the fresh lot in front of its curb. Code throws if a pill meets type or another pill.
- Type: still the top band but centred (hook 90..990, dek 110..970) over the haze; code throws if the dek reaches the first curb.
- New checks: every curb step projects inside x 64..1016 and the lot band y 470..1180; curb ray hits > 20000; plan size cap.
- Motion: same two actors (curb pulses in report order, gold bead glints), masks re-projected; txMotion.seconds 8.
Renders (this rework): 1 qa FAIL (Nov 16 pill struck by its curb; lot not seen past y 575 because the sky canvas was
transparent below y1, fixed by alpha 255). 2 alpha fixed. 3 qa pass, WARN only. 4 taller curbs, honey gold, pills
consistent right of step: qa pass (WARN: console line, three unmeasurable 'drawn rule' warns in the dek band at y 337-342,
nothing visible there), value_register ok (vivid 0.804, grey mid 0.030, near black 0.003).
Still weak: at 432 px the two far curbs (Oct 29, Nov 16) are thin bright lines; the gold reads salmon under the warm key
rather than honey (the accent value is fixed by the spine); the fresh foreground is quiet by design.
Motion plate (strict) after render 4: FAILED, "reads as a slideshow (11% of its frames act, 50% needed)", acting_share
0.114 (glints too small after re-projection, pulses short). Fix, t = 0 unchanged: 640 glints at 6 to 13 px scaled by
depth, curb pulses 3.4 s overlapping from t 0.25, and a third actor, the gold fill breathing (screen, 0.3 peak, 2 s period,
zero at t = 0). Render 5 (still check): qa pass WARN 0 fails, value_register ok. Plate re-run follows.
Motion plate (strict) re-run: ok, acting_share 0.962, acting_shot_share 1.0, 240 frames, 8 s, 12.7 min.
Plate: out/2026-12-17/work/render-03/plate/slide-03-plate.mp4. Self score 8.0.
