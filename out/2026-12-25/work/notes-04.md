# Frame 04 notes (artist, first round)

Concept (concepts file, pick 1): standing eye shot down a peach caliche ranch road through red Rolling Plains clay; a resident seen from behind about 8 m out walks toward a small cream R panel community building at about 27 m (lit window with the grant green screen glow, blue steel door under a canopy, concrete stoop and ramp with pipe rail, blank blue sign panel, mini split on the -x gable with a turning fan, antenna mast with a small dish, service drop from a pole), pickup parked right, mesquite, a far windmill. Chosen because the walk itself is "closer"; unlike frame 3 (desk from above) and frame 5 (interior).

Camera: perspective fov 42, CAM [-0.4, 1.62, 6.4], CH.aim puts the hub point [3.0, 1.4, -20.5] at screen (640, 800). Light: chassis key az -50 el 36 (sun behind camera left, so the walker's back and the hub front are lit; casts run away and right). Sky: frame's own copy of v2win with a deeper cobalt zenith (0x0a5ec4), horizon 0x86d2ff, clouds 0.3.

Kit: caliche_road (rotated toward the hub, its material tinted 0xf0bf94 so it reads peach), pickup (CH.BLUE), utility_pole, person (resident walk seed 19, cap, back to lens), mesquite x5, windmill (wheel found by traversal, spun). Hub built in file: extruded gable walls, front wall extruded with a window hole, R panel canvas texture + bump, galvanized roof boxes with fascia, rake trim and ridge cap, rounded trims, clay dust decal at the wall base. TXT.weather grime 0.25.

Type: hook upper left (72, 150, 560 w, two lines), dek fixed at top 368 (no data-follow, the fitted hook box left a gap), label pill "Community telehealth access point" pinned above the roof ridge, left clamped at 566 to clear the dek.

Acts: screen emissive flicker (fn), window glow sprite opacity (fn), condenser fan spin 9, windmill wheel spin 3.2, near mesquite swing.

Renders
1. Pale (vivid 0.11, value_register refused), pole and wire crossed the dek (qa refused), walker 35 % of height.
2. Own deeper sky, road tinted, walker to 8 m, pole moved right of the hub. vivid 0.47, qa WARN only. Dust band too orange, window read as a white panel, dek gap.
3. Dek fixed top, dust lighter, sign panel blue. Window still white: the front wall had no hole, so the room plane was hidden. qa WARN (hook worst 4.2, dek worst 3.9), value ok.
4. Cut the window hole with a shaded reveal, windmill moved left behind the mesquite. Window read, but pale and the chair was a block.
5. Painted room (emissiveMap: amber back wall, cone, floor band), screen on a bezel and neck, chair removed, front gutter and downspouts with splash blocks, kit bench by the door.
6. Screen emissive down to 2.3 so it holds green. Final: qa WARN 0 fail 3 warn (SKY IN FRAME verdict note; hook worst point 4.2, box mean 4.7; dek worst point 3.9, box mean 4.4), value_register ok (vivid 0.453, grey mid 0.044, near black 0.002). Acceptance check in code: hub width share and walker height share computed and thrown under 1/3 and 1/5 (window.__frame04).

Self score 7.8. Next if reworked: give the walker a carried bag or a bent arm (hands option) so the walk reads less stiff; add grime streaks or a second tone on the hub's long wall; consider a darker seat under the dek's lowest line to lift its worst point past 4.5.

Weak: kit person's arms hang stiff in the walk pose (from behind, under a third of the height); hub wall reads a little clean.
