# notes-02, frame 2 "About $1.4 billion over five years"

Concept (concepts file pick 1): three torn adding machine tapes on a worn red clay laminate billing counter, heads on one
common left line, lengths from FIG.tape_ratio_* against a 1.46 m five year tape (86% of frame width), grant green stub for
the offer, printing calculator at the back right. Chosen because it keeps lengths true and is a billing desk object.

Camera: OrthographicCamera, SPAN 1.70 m, pitch 45 deg down, yaw 0 (lengths along screen x are true). Nosing at screen y 830.
Light: chassis key via CH.rig (az -50 el 36), shadow map 4096, plus HemisphereLight 0x8fb8ff/0x7a5cc8 0.35 so shade leans navy.
World: TXT.studio(CH.studioOpts) at y -0.7 for env; own painted CMU back wall (cerulean), counter top (canvas laminate +
bump), galv nosing, deep blue reeded front panel running below frame (type sits on it).
Built here: tapes (ribbon BufferGeometry, cupped, waves, head serration, end curl as a circle so max x = L exactly,
perforation row 12 mm in, greeked printed entry marks sub-pixel, no legible text); printing calculator (extruded wedge
body, 36 rounded keys, LCD, hood, smoke cover, serrated tear bar, paper stub, roll on wire cradle, feet, amber lamp, cord); pen.
Checks: ratios vs dollars (tol 1e-4), labels and hook carry FIG figures, measured on-screen lengths vs FIG (tol 0.003),
common head (0.5 px), five year span >= 0.80, inside safe margin.
Motion: roll spin x 3.2, stub swing, total key fn press, amber lamp blink.
Type: hook bottom left on the blue front at top 866, 2 lines; dek 29px follows; labels as .lab.plain pills pinned above
each tape head, offer label beside the stub in a grant green pill; "100% federally funded" pill on the wall top left.

Renders:
1. yellow studio floor behind, dek collided with claim ids, front face ended at 1245 (rule through footer). qa FAIL 5.
2. own CMU wall, taller counter, panel below frame. Camera shift sign was wrong (nosing at 935, hook on nosing).
3. sign fixed, removed galv straightedge (read as a chart axis), softened mortar, added greeked print marks. qa pass.
4. removed wear haze blobs and rain-like scratches, bigger end curls, more undulation. qa pass, vivid 0.64.
5. mottle down, 76 mm (3 inch) tape, labels 23px (qa tiny-text warn), lighter hook seat. qa pass.
6. labels 24px, three spare tape rolls stood by the machine (tie the strips to their stock), pen moved front right.
   qa WARN fails=0 warns=2 (ROOM IN FRAME verdict; worst-point contrast 4.4 on 'The money', box mean 4.8).
   value_register ok (grey mid 0.033, vivid 0.740, near black 0). Render cap reached.

Self score 7.4. Weakest: at 432 px the three white strips with dark pills above them can read as a bar chart; the
counter top is a broad flat orange field with little light variation; the calculator is clean but a little toy-like.
Next fixes if reworked: a window or blind light pattern across the counter (SpotLight .map) so the field has light;
stronger tape cast (lower key el) so the cupping and curl shadows read; give the calculator a darker bezel, worn keys,
a visible platen and a molded seam; consider making the label pills smaller or plain halo text so the tape is the hero.

Still weak: the tapes at 432 px can read as bars of a chart with label pills; machine is a bit plain/toy.

## Rework r1 (2026-12-26), fixing r1-slide-02.json and flow.json craft.weakest_frames slide 2
Findings: read as a horizontal bar chart from straight above; white box machine; untextured orange plane; label pills
stacked over strips like legends; corrugated blue lower 40 percent with nothing in it; 4.4 worst-point contrast on kicker.
Rebuild in the same file:
- Camera: ortho, yaw 0 (lengths stay true on x), pitch 45 -> 35, SPAN 1.70 -> 1.30, metal edge at screen y 1172. L5 1.10 m
  (84.6% of width), common torn head at x 82.
- Composition flipped: headline, dek and the 100% pill high on the deep cerulean block wall (#2462ab); counter fills the
  middle; the blue front is only a short footer band now (reeds removed).
- Tapes: order back to front offer, two, five. 38-step sawtooth torn head (one tooth root on the head exactly), cupped,
  buckled humps lifting off the laminate (5 year three humps up to 22 mm, 2 year one), free end in a tightening spiral
  roll whose max x is solved to equal L exactly, printed entries as glyphless digit blocks; green offer stub lifts at tail.
- Counter: wood grain print laminate in red clay, wear, scratches, a few chips to the core, brushed aluminium T edge with
  four dents, galvanized cove strip at the wall.
- Machine: crank adding machine, cream sloped body over a blue moulded lower shell (seam), keys on stems, register window
  with blank wheel bands (no LCD, no lamp), paper bail with rollers, chrome crank with red knob.
- Labels at each tape's torn end: five right aligned under its end, two in a two line pill right of its end, offer right of
  the stub; fed pill under the dek. All inside 80 px (checked, throws).
- Seats: kick/count 0.6, hook+dek 0.42. qa now WARN 0 fails, 1 warn (ROOM IN FRAME verdict only), no contrast warn.
- Motion: crank swing, roll spin, stub swing, total key fn.
Renders: r7 big rebuild (qa warns: 80 px margin on hook and two label, dek 4.3), r8 margins/seat/edge dots fixed (clean),
r9 key and body tone down, edge cooler. value_register ok (grey mid 0.045, vivid 0.73, near black 0).
Self score 8.0. Still weak: counter lit evenly (no window light variation); keys still bright and a bit toy at 432 px;
spare rolls read plain; the offer stub is honest but tiny.
r10: motion_plates --strict (3 s) refused: 28% of frames act (crank, roll, stub, key too small on screen). The first
strict run at full 9.5 s was killed by the 30 min background cap (machine shared by nine artists; ~19 min per 3 s plate).
Fix: the tapes themselves act via TXT.act fn and geo.userData.flex(dc, hs, ls): each buckle breathes and creeps along its
strip (five 2.4 s, two 1.9 s), the green stub's tail flaps (1.3 s), crank amp 0.5. t = 0 is exactly the still (r10 look
render unchanged, qa clean, value_register ok).
r10 plate: motion_plates --strict --seconds 3 PASS, acting_share 0.793, acting_shot_share 1.0 (plate in
work/render-02/plate/, 3 s, not the full 9.5 s, because a full plate outlasts the 30 min cap on the shared machine).
Final: 4 look renders this round (r7 to r10), qa WARN 0 fails 1 warn (ROOM IN FRAME verdict), value_register ok. Self 8.0.

## Rebuild r2 (2026-12-26), after r2-slide-02.json (6.6, overhead strips still read as a bar chart)
Concept: concepts file option 3 reworked so the lengths stay true: a LOW AXONOMETRIC raking along the counter instead of
the overhead view. Parallel camera pitch 28 deg, yaw 32 deg, SPAN 1.05 m. A parallel projection scales every length in one
direction by one factor, so the three strips (all along world x, heads on one line at x = HEAD) still compare truly; the
strips now run corner to corner from upper left (torn heads near the machine) to lower right (rolled ends), heads staggered
on a diagonal head line, so no shared vertical axis and no bar reading. L5 = 0.84 * SPAN / cos(yaw) (span 0.84 of width).
Checks added: each tape bbox starts on HEAD (0.5 mm), screen lengths measured as Euclidean distance (ratio tol 0.003),
strips parallel on screen (0.01 rad), head points collinear (1 px), horizontal span >= 0.80, inside 64 px.
Humps raised (five up to 34 mm, two 24 mm), curls bigger (r 38 / 30 mm) so the paper reads in profile with casts.
Machine moved to back left behind the heads, turned 0.5 rad to face the camera, keys and deck toned down. Spare rolls back
middle, pen front right. Type moved to TOP RIGHT, right aligned, on the cerulean wall (wall is tallest on the right at this
yaw); 100% pill under the dek. Labels: offer pill right of the green stub, two year and five year two line pills just
above each strip's rolled end. Window SpotLight with pane map added (key 1.9 + spot 2.2) but the pane pattern does not show.
Renders: r12 (a failed one before it: five year tape past safe margin, L5 0.86 -> 0.84), r13 labels 22 px and five label
moved (overlapped strip), r14 labels back to 24 px above tape ends (qa clean), r15 five label two lines.
Final: qa WARN 0 fails 1 warn (ROOM IN FRAME verdict), value_register ok (grey mid 0.078, vivid 0.614, near black 0).
motion_plates not run (per showrunner). TXT.film rig unchanged (crank, roll, stub, key, tape flex).
Self 7.8. Still weak: the two value pills stack at the right like a small legend and the five pill grazes the big hump;
counter light is even (window pool not visible); machine key deck still a little toy at 432 px.
