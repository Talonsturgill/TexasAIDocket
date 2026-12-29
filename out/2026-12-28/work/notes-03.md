# notes-03, slide 3 "One detector ramp costs 15 sign ramps" (round 1 artist)

Concept (concepts file pick 1): a brass and navy enamel beam balance, dead level, on a cerulean studio sweep. Left pan: FIG.signs_per_detector
WRONG WAY signs (kit wrong_way_sign at scale 0.25, no solar, lit 0.6) in three rows m+1, m, m-1 (6/5/4) stepping up toward the back so every face shows.
Right pan: one kit ramp_detector (height 3.0, scale 0.45). Beam level = same money. Why: only this sentence's two things on the scale.

Camera: perspective fov 30 from [0, 2.3, 15.5] looking at [0, 1.02, 0], frontal, just under the beam. Key: deck rig az -48 el 34 (CH.rigSpec size 9, 4096 map).
Studio: TXT.studio(CH.studioOpts + floor 0x3f78d8, wall 0x2a6fd0, accentStrip 0), sweep shifted +z so floor runs under the lens and the wall sits close behind.
Built in the slide: turned brass column (lathe) with flutes, collars, capital, bearing block, steel knife edge; tapered extruded navy enamel beam with brass inlay;
pointer needle on the beam over a cream arc index with navy ticks (no numerals); spun brass pans (lathe) with rolled rim, foot ring; 3 chains each
(outboard, inboard, back) of instanced torus links; two step walnut plinth with brass skirt and feet; contact shadow on the plinth only.
Type: hook bottom left over the blue floor (top 890, 2 lines, fit 72 to 88), dek follows (18). Neighbours both put type high, so this one is low.
Checks (throw): FIG keys, rows sum to FIG, signs counted on the pan, one detector, beam rotation 0, pans level, faces >= 26 px wide and not hidden
by the row in front, plinth clear of type, arc clear of kicker, balance in safe frame, dek above footer.
Rig: beam fn (damped swing 0.045 rad, period 3.1 s, pans ride it on their hangers, level at t 0); every sign face's emissive flashes in alternation (fn).

Render 1-2: errors in my top check (Box3 of partial torus). Render 3: works; detector too small, signs small, beam blue on blue, a full width contact blob
from contacting the whole balance. Render 4: ARM 1.74, PR 1.04, SS 0.25, SD 0.45, navy beam, contact on plinth only. Render 5: wall closer (sweep z 9,
radius 2) to catch casts, pan dish warmer brass.
Render 6: the 15 signs restacked as a 5-4-3-2-1 pyramid (rows from FIG as a triangular number, throws otherwise), SS 0.3, step 0.34, so every
face reads at 432 px; brass less rough, darker walnut. Render 7: detector SD 0.5 at height 2.7, so it stands as tall as the pyramid.
Motion probe: ok, changed_share 0.0666, nothing unrigged or weak.
Gates on the last render: qa pass (fails 0, warns 2: canvas raster text 'WRONG' via fillText, which is the sign's own legend from the chassis texture;
console note ROOM IN FRAME, a verdict). value_register pass (grey mid 0.008, vivid 0.929, near black 0.002).
Self score 8. Still weak: the right pan reads sparse (one slim white pole and a small cabinet), the pans' insides catch a cool teal reflection, the
lower floor under the type is a plain blue field, and the brass column is gold but a little plain. Next: a warmer env on the pan
dishes, a gleam on the column, maybe a closer camera with shorter arms so the pans fill more of the width.

## Repair round (fresh artist, 2026-12-29)
Findings fixed: r1-slide-03 (floating frontal sign pyramid, chain through it; flat single-value sweep, broken-off shadow, plain brass) and flow.json (slide 3 tie to false-alarm thread: handled by the brief's new dek; the lime ring idea is DECLINED by ruling, no lime here). Dek and claim strip now taken from the brief: dek adds "that also sends alerts", src "c3 c6 c7".
Ruling held: balance dead level, camera closer and above the pans, 15 real metal panels physically supported, detector bigger.
Build now: PIV 3.45, ARM 2.0, CHAIN 2.2, PR 1.25. Pans are spun brass bowls (lathe from an INNER profile, floorY(r) used to seat things), flared lip, bead, foot ring, 3 chains (out, in, back; nothing in front of the load).
The 15: own panel model in the slide (CH.wrongWayTex face, extruded alu blank with bevel and brushed map, LED border instanced, two back rails, four bolts), each on a galvanized stub in a navy rubber sign base, rows from FIG [3,4,4,4] back to front (KB=floor(NS/4), rest split), staggered +-0.07, stubs 5 cm taller per row back, yaw jitter +-0.31 rad, lean 0.03 to 0.13, seeded CH.rng(915).
Checks (throw): FIG keys, rows sum, each row fits the pan chord, 15 counted in the pan, 1 detector, beam level, pans same height, detector clear of the hanger, RAYCAST visibility: every panel face at least 45 percent seen from the lens (20 samples), face width >= 24 px, plinth clear of type, arc clear of kicker, balance inside 6 px of frame edge, dek above footer.
Detector: kit ramp_detector height 2.2, SD 0.8, tilt 0.16, yaw -0.18, plus a blue status lamp on the cabinet.
Camera fov 31 from [0, 8.7, 14.3] at [0, 0.75, 0] (about 25 deg above the pans). Key az 36 el 46 (front right, so the shadow falls back left onto the floor and joins the plinth), warm rim DirectionalLight 0xffc27a 1.5 from back left. Sweep floor 0x5592e6, wall 0x2c66cc, radius 3.4.
Brass env lowered (green reflections of the cyan sky were the defect); pan metalness 0.62 rough 0.42; walnut clearcoat down; capital in aged brass.
Type: hook bottom left top 868, dek follows; seats a 0.58, footWash 0.68 (contrast warns cleared except c3 c6 c7 worst point 4.2, mean 4.6).
Rig: beam rocks 0.07 rad and settles (damped), pans ride their chains; 15 panel faces + LED borders flash in alternation; detector lamp blinks. Probe ok, changed_share 0.11.
Renders this round: 7 successful (first two a leaning heap against the lip: crammed at the back rim and unreadable, then switched to panels on rubber sign bases).
Gates last render: qa pass WARN (canvas raster text WRONG from the sign texture; ROOM IN FRAME verdict; c3 c6 c7 contrast worst 4.2), value_register pass.
Still weak: at 432 px the 15 read as a red cluster of cards in staggered rows (countable at full size); the top 180 px is empty sky; pole of detector slim.
