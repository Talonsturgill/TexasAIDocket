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
