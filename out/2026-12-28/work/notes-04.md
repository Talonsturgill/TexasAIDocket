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

## Repair round (fresh artist, 2026-12-29)
Findings fixed: r1 critique (boxy sweeper, small in the lower half, brooms crowding the footer), flow (dek repeated slide 5, so the dek is the brief's new wording, word for word).
Camera: FOV 60, eye 0.85 m, CAM = [2.15, at+0.85, SZ+7.4] (CAMX 2.15 puts the whole truck left of the vanishing point, which keeps all ten posts clear of it). Truck SX -1.2 SZ -8.6 YAW 0.9. CH.aim puts truck centre (1.55 m) at (290, 790), then a literal TXT.frame. Truck spans y 480 to 1110 (about 47 percent), cab breaks the horizon.
Light: key az = yaw deg + 42 (about 94), el 30, KEY_SCALE 2.6, key colour 0xfff6ea; fill x0.45, ambient x0.5, environmentIntensity 0.38. Cab face lit white, left flank in navy shade.
Asphalt: rw-asphalt retextured in-file (neutral aggregate, tyre polish, oil drips), colour 0x77737f, so the road reads navy grey, not ultramarine.
Road dirt: cloned white and blue sweeper materials with an onBeforeCompile caliche dust by height plus streaks (keeps the material's own hook; TXT.weather chains after). Subtle at 1080.
Ring: CH.flag rx 2.55 rz 4.35 w 0.42, unlit, toneMapped false, fog false; ping ring w 0.12 breathes. Above the footer.
Dust: six caliche sprites per broom, ahead and outside the brooms.
Posts: ten from z -11 step 2.8 on the right shoulder; the in-frame and ray occlusion check throws again (was briefly a console.error in a debug render).
Type: hook top left, 2 lines (left 80 top 140 width 720); dek right column (left 540 width 460, data-follow 20), right aligned. Seat a 0.48.
Renders this round: 10 (3 failed on the post check, 1 debug). Sequence: too close (cropped), too far, dek on the asphalt (refused: ring crossed the dek, seat turned the lime olive), final.
Gates: qa WARN 0 fail 1 warn (SKY IN FRAME verdict); value_register ok. Motion probe ok, changed_share 0.058.
Still weak: the truck is about 47 percent of the height, not two thirds, because the type needs the top 600 px. The cab roof corner touches the last dek line. Skirt dirt barely reads. Milky dust veil behind the left front wheel. Next: hook one size smaller or the dek a line shorter, then CAMD about 6.8 with aim y about 820.
