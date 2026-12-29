# notes-08, frame 8 (The people), round 1 artist

Concept (concepts file no. 1, THE NIGHT DESK): a traffic operations room at night, frontal three quarter. A station
clock, the deck's `wall_clock` scaled 6x (about 2 m dial), on a violet painted wall, hands posed from
FIG.closing_hour and FIG.closing_minute and checked against FIG (throws). Below it one lit console: two silver backed
monitors turned toward a seated operator (kit person, sit_read, hat none, teal shirt, left hand rest, right hand on
the mouse), a teal desk lamp throwing a warm pool, a coral mug, papers, a coral alert beacon on the left corner. A
second station on the right edge is dark (monitors off, chair empty): one station awake.

Deviation from the planned picture, on purpose: the plan asked for the operator close, face and hands lit. Standing
charge 2 forbids a kit person at face scale, so the operator is kept small (head to feet about 300 px of 1350, face
about 40 px) and the clock is the largest object (about 420 px tall, a throw checks at least 22 percent of H).

Type: hook left column on the wall, top 232, width 470, 3 lines; dek follows at 28 px, width 440. Clock on the right
half of the same wall. Seated with CH.seat(.hook,.dek); furniture seated one by one; TXLOOK.footWash.

Camera: fov 30 from [0.9, 3.15, 9.9], CH.aim puts the operator's eye at (560, 960).
Light: TXT.interior (wall recoloured, txSurface 'paint' so the walls are smooth, not blotchy), deckRig az -40 el 52 at
0.6x, hemisphere violet fill, desk lamp spot + a warm wall wash spot (makes the magenta glow under the clock), two cool
point lights between monitors and face, coral point light at the beacon. Carpet tile in teal.

Motion: clock second hand (fn, real speed), alert lens blink and alert light blink (1.2 s), two screen glow lights
breathe (fn). Probe: ok, changed_share 0.0098, not weak.

Renders: 1 (clock cut off, cowboy hat, room too close), 2 failed (OPX before init, not counted), 3 (pulled back, clock
whole, wall top hidden by RH 7.5, desk2 off frame), 4 (smooth wall paint, desk2 brought in, carpet darker), 5 (camera
higher, alert light lower). Gates on the last: qa pass, 0 fails, 1 warn (ROOM IN FRAME verdict, not a defect);
value_register ok (mid 0.425, near black 0.034, grey 0.006, vivid 0.810).

Still weak: the station is small and the desk's plain wood front owns the lower third; the wall is a large plain field
(only the clock, rail and wainscot break it); the operator is a kit figure, generic at 1080. Next: a modesty panel /
richer console front, a few more objects on the desk where the eye lands, a cool screen spill onto the desk top.
