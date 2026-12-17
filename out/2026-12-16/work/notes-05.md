# notes, frame 5 (THE PERSON), 2026-12-16

Concept (concepts file no. 1): a man on the sidewalk at the rear door of his own parked silver blue sedan, one hand on its roof,
looking up at the one Falcon whose lens is the frame's only dusk gold. Picked because only this beat makes a private person and
his own car the subject of the camera.

Type: headline high left in the violet sky (fit 58 to 76, 4 lines, width 640), dek follows 22 px under it (26 px, width 560).
Seated with one CH.seat over .hook and .dek (a 0.42, fade 170), footWash a 0.36.

Camera and light: street frame turned about y (angle A computed from TXT.sunDir) so the deck key az -70 el 14 comes from the
camera's left and a little behind. Eye [1.6, 1.55, 6.2] street frame, FOV 32, CH.aim puts the man's head at (500, 850).
World: v2watch with a deeper zenith (0x231a6c). Hemisphere 0x9c8ae8 / 0x4a2f7a 0.35. A cool LED CH.flood from an off frame kit
streetlight behind the camera on the right; a far kit streetlight with a CH.lampGlow at z -95 near the vanishing point.

Kit and helpers: road (parkway 0, asphalt tinted plum), sedan CH.CAR (plate text meshes hidden, glass recoloured 0x3a3478 so
it carries the sky), person (seed 7, look_up, headPitch, hands rest on the roof edge), plate_reader CH.POLE state on ir 0,
streetlight x2, ranch_house limestone x3, mailbox brick, live_oak x2 behind houses, cedar_elm x9 far left horizon.
CH.boot, CH.stage, CH.rigSpec/rigOpts, CH.unacne, CH.flood, CH.lampGlow, CH.aim, CH.project, CH.rectOf, CH.develop, CH.seat.

CHASSIS NOTE: the chassis header says plate_reader userData.lens is the lens mesh; it is a POINT {x,y,z} in the pole's frame (the
kit merges the head). This slide lays its own accent disc (r 0.022) on the head's face at that point, tilted -0.14 with the head.

Renders:
- 1 to 4: errors (lens mesh lookup, then my own check that the lens sat under the type: pole was straight behind the man).
- 5: first image. Near black 0.27 (huge dark live oak, black rear glass), far streetlight arm struck the dek. Car too close.
- 6: oak removed, far streetlight pushed to z -95, gates pass. Car still a big blob at lower left.
- 7: tried the man in the street at the driver's door; car became huge, pole hidden behind house. Reverted.
- 8: camera back to 11 m, FOV 32: car, man, pole all read. qa pass (1 warn, sky in frame), value_register ok.
- 9: near streetlight moved off frame (its base showed at the right edge), LED flood narrowed into a pool, headPitch -0.6.

Still weak: the sedan's rear is a little toy-like close up; the lens is small at 432 px (the glow carries it).
- 9 result: near streetlight gone from frame; headPitch -0.6 barely visible from behind; LED pool not visible.
- 10 (last of six): headPitch -0.85 (head now visibly tipped up toward the lens), lens glow 1.0 m, LED flood i 320 angle 0.26.
  qa pass (fails 0, warns 1: sky in frame verdict), value_register ok (near black 0.031, grey mid 0.030, vivid 0.808).

Self score 7.5. Weakest, for a rework: the sedan's rear fills the lower left as a smooth, toy-like slab (big flat trunk, large
red lamp bar, a pale blank plate beside the c76 furniture); the LED pool still does not read on the sidewalk; the lens is a small
gold dot at 432 px, carried by its glow. Next moves: pull the car's rear a step further from the camera or crop it harder at the
left edge, add a cool pool decal/spot under the man, and add bounce detail (grime, reflections) to the trunk.

## Rework round (r1 critique 5.6: car a primitive slab, man/lens/car not one line of sight; gate: lens rendered #E88887)

Concept kept (concepts no. 1). Type unchanged: headline high left in the violet sky (4 lines, width 640), dek follows under it.
Pre-rework slide saved at out/2026-12-16/tmp/slide-05.r1.html.

Camera: moved into the street behind and LEFT of the car, long lens. EYE [-0.8, 2.0, 8.4] street frame, FOV 26, CH.aim puts the
man's head at (625, 745). Car rear three quarter: side, wheels, door seams, mirror read; the car fills lower left to centre.
Layout: CAR [1.16,0,-4.4] (rotated PI), MAN [2.4,0.19,-3.9] at the rear door, POLE [4.3,0,-5.4] on the lawn edge ahead right.
Triangle: plate low left (~420,1100), man centre, lens high right (~900,540).

Car finish (all added to the kit sedan before it is placed, via raycasts onto the body so nothing floats):
- trunk lid shut line (TXT.tube r 0.002, plum 0x3a2e4c) along the deck, over the corner, down beside the lamps, under the plate;
- recessed plate pocket (roundedBox 0.40x0.21, 0x231c33), two cool plate lamps (emissive 0xeef2ff) + a 0.5 point light, an
  unlettered chrome badge oval; plate text meshes still hidden (blank plate);
- glass tinted 0x241d48, opacity 0.7, env 2.6, so the cabin shows: rear seat back, two head rests, front seats (fabric 0x3a2f52);
- satin bumper/diffuser recoloured to textured plum 0x4a3f5e (no black bar).
Man: handShape ['rest', null] with the hand point on the roof skin (CAR.x+0.6, y 1.43), headPitch -1.2: hand flat on the roof,
head visibly tipped up at the lens.
Pole: head yawed at the rear plate; KIT DEFECT (not edited, shared file): plate_reader sets head rotation.x = -tilt, which RAISES
+z, so a head aimed down needs a negative kit tilt. TILT computed from a probe pole's lens point; a check throws if the lens axis
misses the plate by more than 0.25 m.
Lens colour: the deck grade shifts an unlit pixel (accent rendered #FC925A, 17 Lab off). Lens material = clone of CH.accentMat
(same name, toneMapped false, fog false) with colour LENS_PRE 0xc69a7e, measured to render as the accent; disc r 0.027; glow
sprite (CH.ACCENT, 1.9 m) sits behind the disc so it never tints it. After TXDECK.finish the slide reads a 3x3 at the lens and
throws past 12 Lab units. Measured on the final PNG: closest lens pixel 214,142,104, 4.0 Lab off #E0956A; 1862 px within 12.
Dropped: the far streetlight (it stood at the vanishing point, now the left edge under the dek); road-kit posts above 2.5 m hidden.
Houses pushed back (h1 [21,0,-36], h2 [20,0,-62]) so the roof no longer crosses the dek (qa had flagged edges in the dek band).

Renders this round: baseline (r1 look), then 3 failed (lens aim check sign, tolerance, lens under type), then 5 good.
Final gates: qa pass, fails 0, warns 1 (SKY IN FRAME verdict); value_register ok (near black 0.052, grey mid 0.041, vivid 0.677).
Self score 7.8. Still weak: the lens is a small gold point at 432 px (glow carries it); the shut line reads a touch like a drawn
outline; one black trim stalk still pokes above the roof at the car's left (kit B-pillar trim, merged by material, not separable);
lower left road is a little empty around c76.

## REBUILD round (concept 2, THE KITCHEN WINDOW), after r1 5.6 / r2 6.8 on concept 1 and the gate note (lens #E88887)

Pre-rebuild slide kept at out/2026-12-16/tmp/slide-05.r2-before-rebuild.html.
Concept: from inside a lit kitchen at deep dusk, a man (kit person seed 3, pose stand, both hands handShape 'rest' on the counter
edge, headPitch 0.12, body yawed 0.22 toward the car, cream long sleeve shirt) seen from behind and to his left looks out of
the window over the sink at his silver blue sedan (CH.CAR, plate text hidden, glass 0x2a2156) at the curb; across the street the
one Falcon (CH.POLE, yaw and kit tilt computed so its head axis passes within 0.4 m of the car, check throws) looks back at the
car and the house, its lens the only accent.
Type: headline top left across the quiet violet wall above the window (width 880, fit 60 to 82, 3 lines), dek follows (27 px,
width 820), CH.seat a 0.36 fade 170. Window top at y 572 (CH.aim on the window head), dek ends ~488.
House frame: window wall inside face z 0, kitchen z > 0, yard 0.45 m below floor; the whole frame turned by A so the coral key
comes from across the street on the camera's left. Camera EYE [-0.3, 1.86, 3.75], FOV 42.
Room: TXT.interior(w 5.2, d 7, h 4.2, wall 0x8470d6, window null); its back wall and skirt removed and replaced by four
BoxGeometry wall pieces in one material (coplanar, no seams) around the opening; its floor plane hidden (it covered the yard);
room re-parented into a `house` group turned by A. Kitchen built by hand (no kit kitchen family): painted sash frame with a
casement bar, casing, limestone sill, glazed teal tile backsplash, one extruded limestone counter slab with the sink cut through
it (bevelled), undermount brushed steel basin and drain, chrome gooseneck faucet (TXT.tube) and lever, navy painted base cabinets
with pulls, a glazed green mug and a glass jar on the sill. Lights: warm can SpotLight over the counter (0xffc78f, 30, angle 0.5),
violet PointLight fill 3.2, hemisphere 0x8f7ee6/0x4a2f7a 0.3, deck rig.
Outside: lawn ground at yard level, kit road (parkway 0) centre z -10.6, near curb CH.flood LED (i 420) from a kit streetlight
off frame left, live oak behind the pole (the lens reads against its dark canopy), two limestone ranch houses, eight cedar elms,
brick mailbox, a concrete front walk.
Lens: CH.accentMat clone (same name, toneMapped false, fog false) with LENS_PRE 0xc69a7e (r2 measurement), disc r 0.034 on the
kit head (userData.head) at its face; two accent glow sprites behind it (3.2 m and 1.0 m). Post-finish 3x3 Lab check at the
projected lens, throws past 12 (passes). Measured on the PNG: exact #E0956A pixels at the lens, 4358 px within 30 RGB.

Renders this round (successful): 1 window too tight, pole off frame, near black 0.378; 2 FOV 48, gates pass but lens tiny and
man cut off; 3 FOV 42, man out of frame, seam lines on the wall; 4 man moved in (seed 3), qa FAIL: text-shadow halo over an
uneven lit wall read as rules through hook/dek, sink edge through site line; 5 wall wash added (too light, still fails);
6 one-piece counter, sink narrowed so its back edge stops left of the site line; 7 wash removed, can narrowed, wall a deep even
violet: qa pass (fails 0, warns 1: SKY IN FRAME verdict), value_register ok (near black 0.085, grey mid 0.002, vivid 0.768).
print_ban --date 2026-12-16: no problem for slide 05 (its one failure is slide-02).
LESSON for qa's canvas rule detector: on a smooth lit wall, the chassis text-shadow halo between heavy glyphs differs from the
band median by over 28 grey when the wall is light or uneven, so it reads as a rule. Keep the wall behind type dark and even.

Self score 7.4. Still weak: the lens is a small gold point with glow at 432 px (it is 18 m away across the street); the faucet
cuts the car's door; the oak canopy fills the top of the window so no night sky shows through it; the car reads lilac more than
silver blue. Next moves: move the faucet to the sink's right corner, lift the oak crown so a band of violet sky shows above the
houses with the lens against the canopy edge, warm the car's body a step toward CH.CAR under the LED.

## FLOW REPAIR (2026-12-17, flow.json craft.weakest_frames slide 5)
Backup: out/2026-12-16/tmp/keep/slide-05.pre-flow.html. Renders in out/2026-12-16/work/flow-05 (7 renders, all OK).
Changes:
- Wall: wall-paint now carries a procedural troweled plaster (512 canvas, 60 swirl rings plus sand tooth) as bumpMap (scale 3),
  roughnessMap and a soft albedo mottle (about 8 percent swing), txSurface 'paint'. A cool LED spill (SpotLight 0x9fb0ff, i 11,
  dist 4, angle 0.9, penumbra 1, decay 2) from just inside the window's right head, aimed at WIN.x1+0.42, WIN.y1+0.6, pools on the
  wall right of the headline beside the right casing. Kept OFF the type on purpose: a central pool over the hook/dek (renders 4,5)
  failed qa (rules struck through hook line 3 and dek line 2, dek worst point contrast 2.0). The window head is only ~30 css px
  below the dek, so any glow above the window's centre sits under type.
- Upper cabinet tried (x 1.5 to 2.6) and removed: the window spans the full frame width, so it falls off frame right.
- Lens: the 3.2 m and 1.0 m glow sprites (placed behind the head) replaced by 0.5 m and 0.2 m sprites centred on the lens disc.
  Now a gold disc on the housing face with a tight bloom, no streetlamp halo. In-page Lab check still passes (dE <= 12).
- Faucet: moved to the sink's right back corner (SINK.x1 - 0.06), FAUCET_H 0.2, rr 0.07, lever on its left. Its top now ends
  at the sill line, it no longer cuts the car.
Gates: qa WARN fails 0 warns 1 (SKY IN FRAME verdict); value_register ok (mid 0.355); layout_check scratch
out/2026-12-16/tmp/lc05 exit 0, slide 5 detail 0.49, accent 0.0000 warning (as before: the lens is a few px); print_ban clean.
Still weak: the lens is tiny at 432 px; the spill pool's upper rim is a little crisp; shirt still washed pink (r3 note).

## PANEL 2 REWORK (2026-12-17, critique tmp/panel/panel-r1-slide-05.json, render dir work/panel2-05)
Followed the reader judge's fix (it overrides the craft judge's "scale the window out"): the kitchen window is dropped, the
frame is back on the street (concept 1). Pre-rework slide kept at out/2026-12-16/tmp/keep/slide-05.pre-panel2.html.
Picture: camera on the sidewalk just ahead of his car's front bumper, eye 1.3 m, FOV 40, CH.aim puts the lens at (850, 440).
Car CH.CAR unrotated at [-1.25,0,-0.56] (rear bumper z -3, front toward camera), cropped lower left. Man (seed 7, pose look_up,
headPitch = -(angle to lens) - 0.45, no hands) on the sidewalk at [0.1,0.19,-3.0] just behind the rear right corner, back to us.
Falcon at [1.05,0.19,-5.4] on the sidewalk, yawed and tilted (kit tilt negative, see earlier note) at AIM [-0.3,0.9,-2.6], the
car's rear quarter; check throws if the lens axis misses AIM by over 0.3 m. Lens disc r 0.031 (glass + IR ring lit) in the
pre-compensated accent LENS_PRE 0xc69a7e. ACCENT AREA: a camera-facing sprite in the same accent (flat core to 50 percent of
radius, scale 0.66 m) sits 0.16 m BEHIND the head, so the dark housing reads in silhouette against the gold; plus
CH.lampGlow 0.7 m with a 1.2 point light. Measured accent (layout_check.accent_coverage, #E0956A): 0.00255 (floor 0.002).
Glass opacity 0.93 colour 0x2a2350 (at 0.7 the roof read as an open convertible). Houses h1 [17,0,-36], h3, h4 across, mailbox
[1.9,0,-17], LED CH.flood from behind the camera at [4.5,8,3.5].
Furniture: CH.develop not used; the slide develops by hand and seats kicker/counter/src at a 0.16 fade 150 (the panel's dark
blobs came from develop's 0.52 seat) and the site line at 0.3 (at 0.16 its worst point contrast was 2.9 to 4.2).
Type: hook top left width 610 (4 lines, fit 56 to 72), dek 25 px width 540 follows 22 px under it; new dek sentence fitted.
KIT NOTE: person handShape 'rest' at a point about 0.8 m away drew detached hand pieces floating in the street; dropped hands.
Renders this round: 1 baseline, 2 camera on the sidewalk too close (car off frame, lens hidden), 3 camera in the street (car and
man behind camera), 4 lawn camera (car a sliver), 5 sidewalk camera, accent 0.00178, floating hand blobs, 6 bloom behind housing
(accent 0.00274), 7 hand rest retried (blobs again), glass opaque, 8 eye 1.3 no hands, 9 log restore only (gates).
Final gates: qa pass, fails 0, warns 1 (SKY IN FRAME verdict); value_register ok (near black 0.035, grey mid 0.006, vivid 0.799).
Self score 7.2. Still weak: the car is a cropped slab at lower left with the kit's black door seam lines; the man stands a
step off his car with no contact (no hand on it); empty violet between dek and pole; the gold bloom reads a little lamp-like.
Next: a hand on the trunk via a working kit grip (not 'rest'), camera half a metre left so more of the trunk shows.
