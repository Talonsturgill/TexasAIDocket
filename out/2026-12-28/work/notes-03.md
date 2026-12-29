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
