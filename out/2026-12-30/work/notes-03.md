# notes-03 (slide 3, The engineer)

Concept (runs/carousel/2026-12-30/briefs/slide-03.concepts.md, pick 1): THE PEN ON THE SLOPE. Turquoise enamel strip chart
recorder on a honey maple bench, low macro from the lens end of the paper. Brass pen arm writes one violet ink line down a
35 degree tilted steel writing deck; newest ink (just under the nib) dips left; older ink (down the deck, over the knurled
platen, out along the bench toward the lens) is steady. One signal pink pennant on a steel map pin stands on the steady
stretch, nearer the lens than the dip (earlier in time). No digits or letters anywhere.

Build (all in slide): case = ExtrudeGeometry side profile with 8 mm bevel (enamel physical clearcoat), steel deck,
half round hood with brass knobs, cheeks, knurled platen (canvas knurl bump) with brass sprocket rings and pins, pilot
lamp, rubber feet, vent slots. Paper = one ribbon mesh along a (z,y) path, canvas texture 1024x8192: cream-butter stock,
fibre, teal grid, sprocket holes cut via alphaTest (customDepthMaterial so holes cast), ink line from ink(s).
Checks that throw: FIG empty; flag age > 2.5x the dip length; flag on steady stretch; flag projects nearer lens (lower)
than the dip; nib/flag/dip inside the frame.
Camera: perspective fov 40, from [0.15, 0.25, 0.80], CH.aim puts the nib at screen ~(205, 575).
Light: TXT.deckRig key az -58 el 34, shadowSize 0.9, map 4096. Studio sweep in violet (wall 5a3cc0, top 2c1c96, floor
8a5ad8), fog 0.46 in 6a46c8 so the far bench melts into the haze (no hard horizon line behind the type); near meshes
fog=false. Type: top right, right aligned, hook 3 lines (fit 72 to 84), dek follows, left 636 width 374 at 28px.
Seats: furniture a 0.38, hook+dek a 0.34 fade 150 (picture already quiet there).
Rig: platen spin x 0.9 rad/s, pen arm fn small yaw about its post, pilot lamp blink, pennant swing.

Renders:
1. (attempt 2) recorder overfilled, steel deck rotated wrong (stood up as a yellow slab), type over the case. qa fail strikes.
2. (attempt 3) deck fixed, narrower case; type still struck by hood/arm; wall too pale, vivid 0.19 fail.
3. (attempt 5) violet wall, vivid ok; hood still under hook line 3; hard bench/wall horizon line.
4. (attempt 6) recorder lower-left, fog hides bench edge. qa pass (WARN), value_register pass. Weak: flat violet field in
   upper left/behind type; flag small and its pin near the claim ids; platen wrap reads as a big drum.
5. flag bigger (pin 62 mm, pennant 43 mm) and further from the lens, nib aimed higher, sweep unfogged for a wall gradient.
   Result (attempt 7): wall gradient looked better but a hard bench/wall horizon line struck the dek (qa fail x3).
6. (attempt 8, final) sweep fogged again (fog colour 6f4ad2). qa pass, verdict WARN (0 fails, 6 warns, the dek and hook
   "COULD NOT BE MEASURED" rule warns plus the ROOM IN FRAME console note). value_register pass: mid 0.599, grey 0.071,
   vivid 0.539, near black 0.000. Motion probe: ok, changed_share 0.009, unrigged [], weak [].

Self score 6.8. Still weak, in order:
- The upper 40 percent behind the type is a flat indigo haze field (fogged sweep). Turning the fog off the sweep gives a
  real lilac to indigo gradient but shows the bench's far edge as a hard horizon under the dek at y ~566. Next fix: match
  the fog colour to the wall foot (or bring the wall nearer and make the studio floor wood toned) so the gradient stays
  and the edge melts, or let a soft window light pattern fall on the wall away from the type.
- The bench right of the recorder is a soft orange/lilac haze with the big violet cast; reads blurred, not wood.
- The platen wrap and fall read as a large paper drum; the "deep loop" of the brief is only the wrap.
- Flag is clear and pink, but smaller than "huge"; its pin ends at y ~1180, just clear of the claim ids.

## Rework round (r1 findings: r1-slide-03.json, flow.json, gates-r1.md)

Findings fixed in one pass, same concept (THE PEN ON THE SLOPE), headline, dek and FIG untouched:
- Paper was three cut slabs with the ink broken at the joints: now one ribbon on one tangent continuous path (straight down
  the deck, one cubic bend over a smaller platen r 14.5 mm at (z 0, y 0.049), flat on the bench from z 0.10 to 0.70). No wrap
  round the platen. A check throws if the paper cuts the platen. Paper texture 2048x8192, holes round in metres.
- Line said nothing in one read: wobble cut to 3.5 mm-share, the line runs steady at u 0.30 and swings out to u 0.82 in one
  sag just above the pen (SAG0 0.03, widths 0.042 / 0.05); the pen is climbing back out of it. Ink 17 px wide.
- Flag pale candy pink: pennant now MeshStandard color 0x4a0a28, emissive 0xff3c8a at 0.86, toneMapped false. Measured with
  layout_check.accent_coverage: 0.0026 (floor 0.002), renders #FB158A, Lab 6.9 from #FF2E88.
- Flag where no dip had started: flag stands on the bench paper at z 0.115, age 0.347 m past the pen, on the steady stretch;
  checks throw if it is not past 2x the sag length or not nearer the lens than the dip.
- Flat violet to peach void: a violet painted wall at z -0.46 (txSurface false, no blotch) with a mullioned window on the left
  (cobalt to butter sky, MeshBasic) over the hood, and the maple bench grain at repeat [14, 20] so it reads as wood.
- Margins: hook left 524 w 470, dek left 620 w 374 (right edge 994). Furniture seats kick 0.66, count 0.45, site 0.72, src 0.68.
- Bench/wall line used to strike the dek: wall brought to z -0.46 so the line falls at y ~740, under the dek.
Camera: perspective fov 44 from [-0.10, 0.25, 0.75], nib aimed at (300, 540); recorder right edge ~590 px, flag base ~(159, 1083).
Light unchanged (deckRig key az -58 el 34). Fog 0.12. Meshes added with TXT.add.
Renders this round: 5 (plus probe throws that print projections, not counted).
 r1 horizon struck dek (qa FAIL); r2 qa pass; r3 window in, kicker 2.7 on pale sky; r4 deeper sky, seats up, qa pass 0 warns
 but the room note; r5 sash tone, bigger ink well. Final: qa WARN 0 fails 1 warn (ROOM IN FRAME note), value_register pass
 (mid 0.510, grey 0.075, vivid 0.504, near black 0.001). Motion probe ok, changed_share 0.0061, unrigged [], weak [].
Still weak: the camera is not the critic's few-cm macro (a low macro put the flag off the frame bottom with type top right);
the recorder still reads a little toy-like (hood a plain half cylinder, the right cheek a rounded box with a lamp); the sash
clips pale; the near paper is a large pale area; pen arm is mid-size, not huge. Self score 7.6.

## Rebuild round (round 3, after r2 6.2): THE MACRO, new slide at the same path

Findings taken: r1/r2 critiques (camera never moved to the macro; recorder a toy of boxes; pen arm a bar with no nib or
contact; the trace a wobble/S with no single dip; nothing said which way time runs) and flow.json must_fix[3] (trace
should run level then drop visibly after the flag). Copy, headline, dek, FIG ({}) untouched. Time order per the
showrunner: newest ink at the nib, the dip just behind the nib, the flag on the older level stretch nearer the lens.

Build (all in the slide, no kit models):
- Camera perspective fov 44 from [-0.045, 0.05, 0.15] (5 cm over the paper at its lens end), CH.aim nib -> (560, 955).
- Paper: one ribbon on a (z,y) path, out of a chrome slot in the housing face, over a sunk knurled platen with brass
  sprocket wheels, flat down a steel writing table toward the lens; canvas 2048x8192 with teal grid, round sprocket holes
  (alphaTest + customDepthMaterial), violet ink, and a roughness map that makes only the newest 35 mm of ink glossy/wet.
  Blank paper ahead of the nib, ink only behind it (time direction), a wet ink bead mesh at the nib.
- Ink function ink(age): level at u 0.36 (tiny wobble), one smooth trough to u 0.80 between age 0 and 0.078 m, the nib
  partway back up (S 0.42) so the pen is climbing out of the sag. Flag at age 0.101 on the level stretch.
  Checks that throw: FIG non-empty; flag age <= trough + 0.02; flag not on the level line; trough depth <= 0.33;
  screen order not nib above dip above flag; nib/dip/flag base/flag top outside the 80 px margins; paper cutting platen.
- Pen arm: a galvanometer lever hung from a cast brass hub (four chrome screws, ruby jewel bearing) on the housing face,
  sloping down toward the lens; tapered bevelled brass plate with a lightening slot (ExtrudeGeometry), glass ink capsule
  with violet ink and brass caps, capillary tube, plumb brass pen sleeve and chrome cone nib. Sleeve/nib/tube built in
  world then arm.attach()ed so the nib is plumb.
- Housing: turquoise enamel body, deep cobalt (0x0a4682) face with enamel frame, brass knobs and amber pilot lamp moved
  to the left (out of the type). Side rails turquoise enamel with chrome guide lips. Room: violet wall, window off left,
  maple bench, TXT.studio violet sweep.
- THE LENS (new): a depth pass (ShaderMaterial override, readRenderTargetPixels 540x675) gives each pixel a circle of
  confusion: sharp 0.085 to 0.275 m from the lens, kf 0.75 behind, kn 0.12 in front; three blurred copies (3.5, 9,
  22 px at 1080) are masked over the sharp frame inside develop(), so it runs every film frame. Edges clamped into a pad.
- Light: deckRig key az -112 el 32 (left and a little behind), shadowSize 0.5, map 4096. Seats: furniture 0.45 to 0.7,
  hook+dek a 0.5 fade 150.
- Rig: platen spin x 1.2, pen-arm fn tremble (rotateY about the hub), pilot lamp blink, pennant swing y.
- Type: unchanged, top right, right aligned; it now sits on the soft cobalt housing face.

Renders this round: 6 (plus 4 that threw on my own checks before drawing).
 1 macro first light: line too lateral, arm edge-on on a rail post, type on a cream band (qa FAIL contrast/strike).
 2 arm rehung from the housing hub, platen sunk, cobalt face: qa WARN; the dip read as a step to the side.
 3 one trough, key moved behind-left, bigger nib: qa FAIL (housing face edge struck the dek).
 4 camera lowered, pennant flies left away from the trough, arm sharper, blur edge clamp: qa FAIL (bezel edges behind dek).
 5 housing blurred harder (kf 0.75, 22 px), chrome bezels to enamel, knobs/lamp left, longer trough: qa WARN; flag too
   near and its pin head over the nib.
 6 (final) level line at u 0.36, flag farther and shorter (pin 19 mm, pennant 0.86): qa pass WARN 0 fails 1 warn (ROOM
   IN FRAME console note), value_register pass (median L* 52.7, mid 0.467, grey 0.043, vivid 0.413, near black 0.000).
 Motion probe: ok, changed_share 0.0196, unrigged [], weak [].
Self score 7.8. Still weak: the dip is a lateral excursion seen foreshortened, so it reads as the line swerving right
and back rather than dropping; the top half is a soft violet/cobalt blur field (housing face) holding the type, which a
judge may call an empty field; the arm's lit top reads olive-dark under the back-left key.

## Round 3 REPAIR on the round 2 frame (2026-12-31)
Start file kept at work/slide-03.r4-start.html. Type place and copy unchanged (hook top right, right aligned, dek under it).
Changes:
- Trace: ink(age) is exactly level (u 0.30) for age >= SAG_LEN 0.085 m, then one sag f = x^2 to u 0.80 at the nib (still
  falling as the pen writes). Throws: trace doubles back (monotone scan), sag not ending at nib, pennant age <= SAG_LEN + 0.04
  ("the pennant sits after the sag begins"), flag off the level, screen order nib < dip < flag, left paper edge out of frame.
- Fixed a long standing mismatch: world x of nib/flag/dip now uses the same printed-field map as the ink (uX with MARGIN 0.075),
  so the nib sits on the end of the line.
- Pen: galvo arm hung from an enamel bridge (two brass standards on the rails, brass hub) over blank paper ahead of the nib:
  tapered bevelled brass lever with lightening slot, ruby jewel, three domed screws on the collar, small turned counterweight,
  glass ink capsule with violet ink, capillary, plumb brass sleeve, chrome cone nib, wet ink bead, soft contact shadow decal.
- Paper narrowed to 0.19 m (case 0.28) so both edges, sprocket holes and the right rail all fit left of the dek; grid alpha and
  widths raised so it reads at 432. Rail seams and slotted domed screws on both rails.
- Camera FROM [-0.07, 0.24, 0.60] (was [-0.10,0.25,0.75]); aim puts the paper's left edge at the nib row at (44, 560).
- Wall moved to z -0.64 (horizon at y ~700, below dek) after the old wall shadow and the right rail struck the dek's last line.
- Pen tremble reduced to 0.007+0.004 rad so the nib stays on its line in the film.
Renders: 6 successful (34-37, 39, 40) plus 2 thrown on own checks / a debug throw. Final qa pass WARN 0 fails 1 warn (ROOM IN
FRAME console note); value_register pass (L* 63.9, grey 0.104, vivid 0.465, near black 0.001). Motion probe ok, changed_share
0.0075, unrigged [], weak [].
Self score 7.6. Still weak: the sag is a lateral swerve to the right; a stranger may read "the line turns" rather than "dips".
Brass still reads a little orange and smooth; the bridge beam merges with the hood; the lever's cast is not visible on the paper
under the left-front key (az -58 el 34).
