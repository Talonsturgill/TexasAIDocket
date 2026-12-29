# notes-04, slide 4 "The sensor saw a street sweeper" (round 1 artist)

Concept (1 of 3 in runs/carousel/2026-12-28/briefs/slide-04.concepts.md): the culprit comes up the ramp. A white sweeper
drives toward a low wide lens on the navy exit ramp (flow -1, so a vehicle facing +z is the wrong-way reading), lime
CH.flag ring round it, detector pole on the right shoulder facing it, ten delineator posts (FIG.test_ramps) on the right
shoulder, dust at the brooms. Picked because it is the reveal beat and differs from frame 3 (studio balance) and frame 5 (flat wall).

Camera: FOV 58 vertical, CAM [1.8, 1.0, 0.9], CH.aim puts a point on the sweeper's front at (470, 950).
Sweeper at x -1.0 z -8.6, yaw 0.74 (three quarter, hopper reads at image left). Key az 205 el 30 (front-left of the
truck, from behind the camera), CH.KEY_SCALE 1.15. Sky: copy of the deck world with zenith 0x1b58c8, horizon 0x9fd8ff.
Type: top right, right aligned, hook left 440 top 146 width 560 (3 lines, fit 76 to 88), dek follows 16 px, width 580.
Seats: hook+dek a 0.5; .src and .tx-site a 0.66 fade 110 (that cleared qa's strike-through refusals from the shoulder edges).

Checks in code: FIG keys exactly test_ramps; posts counted back from the scene; every post's reflector band projected
inside the frame AND ray tested against the sweeper's meshes (throws naming every hidden or out of frame post).
Two beacons and two gutter brooms found by traversal or it throws.

Rig (probe ok, changed_share 0.037): two gutter brooms spin +-5.5 rad/s, beacons blink alternately (own cloned material),
an outer lime ping ring breathes, dust sprites drift.

Renders: 1 straight-on, sweeper boxy, pole struck dek, footer strike. 2 camera left, posts and detector out of frame.
(3 failed renders: posts hidden behind hopper / out of frame, fixed by moving the sweeper left and the camera right.)
8 sweeper too small, too frontal. 10 too close, cropped. 11 three quarter works, footer strikes. 12 seats fixed, qa pass, value pass.
Six renders spent; stopped.

Still weak (self 7.0): the sweeper's white enamel reads lilac and soft (dust haze over the hopper flattens it), cab is still
a boxy kit form at the eye's landing point; left upper third is plain sky; posts and detector are small at 432 px; the
San Antonio skyline is not visible (fogged out). Next: a harder warmer key on the cab corner with a navy shaded flank,
less dust over the hopper, skyline nearer or drop it, detector a little closer.
