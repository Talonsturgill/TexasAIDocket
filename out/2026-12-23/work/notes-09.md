# notes-09, frame 9 of 9 (CLOSE), 2026-12-23

## Concept (concept 1 of runs/carousel/2026-12-23/briefs/slide-09.concepts.md)
A lab bench at last light: the chassis slide_box full with exactly FIG.aspirates_lymphoma slides (left, cobalt), an open
milky slide_box with 25 bare ribbed slots (right, empty), the chassis microscope behind (no phone, no slide), a cobalt back
wall. Chosen because it shows both halves of the close (what was tested, what is still missing) and keeps the count drawn.

## Camera, light, world
- txthree, TXT.interior room (w 2.6, d 2.6, h 2.8, wall 0x2a74d0, shifted z +0.55 so the back wall is at z -0.75 and
  the camera stands inside; roomShare passes, "ROOM IN FRAME").
- Camera from [0.03, 1.2, 0.98] at [0.035, 1.0, -0.1], fov 30, perspective, seated eye height looking a little down.
- Key: TXT.deckRig with light { az -76, el 21 }, coloured 0xffc58a, x1.25. A hidden extruded wall slab with a window
  hole and a cross mullion at x -1.22 is the occluder, so the window's shape lands on the bench and wall as warm bands.
- Bench: TXT.roundedBox maple top (canvas grain, txSurface false: the wood class pitted it like sand), cobalt cabinet.

## Kit / chassis
- K.make('slide_box', {slots: FIG, filled: FIG}) with checks on userData.count, userData.slots, slide body count and
  frosted tab count (all throw on mismatch). Empty box: slots 25, filled 0, check count 0.
- CHASSIS DEFECT found and worked around in the slide: slide_box stands its slides with faces parallel to the box's
  long axis, all at z 0, so 34 slides overlap into ONE translucent sheet. The slide re-stands each slide (makeBasis
  x->-z, y->x, z->-y): long axis front to back, frosted end forward, faces square to the row. Frost mesh scaled to wrap
  the glass thickness and made opaque so each slide shows a white tab. Worth fixing in the chassis for other frames.
- K.make('microscope', {phone:false, slide:false}); throws if userData.phone.
- Acting: 'next-slide' fn (a new slide comes down into the empty box's first slot, hidden at t=0), 'empty-lid' swing,
  'scope-lamp' pulse. TXT.film(R, {develop, seconds 9.5}).

## Type
Top left on the cobalt wall: hook 3 lines (fit 60 to 76) at top 150 width 560, dek 24px width 560 following. The bench
edge falls just under the dek (an earlier camera put it through the dek and qa refused "text struck by a drawn rule").

## Renders
1. Scale wrong (camera 0.56 m from boxes), glass slides invisible.
2. Camera pulled back, room shifted; full box cropped, slides a fuzzy sheet, scope dominant.
3. Raised camera, slides frosted up; '09 / 09' struck by the eyepiece (qa FAIL).
4. Box rotated; slides still one sheet (found the chassis orientation defect); dek struck by bench edge (qa FAIL).
5. Re-stood slides, lowered camera, wider dek: qa WARN 0 fails, value_register ok. Full box reads full.
6. Full box moved in from the left edge. qa WARN fails 0 warns 1 (room verdict only), value_register ok
   (grey mid 0.086, vivid 0.535, near black 0.041).

## Still weak
- The microscope is the biggest, brightest thing; at true scale it out-shouts the two boxes, which are the subject.
- The slides read as a white mass of tabs, not stained glass; no violet stain shows.
- Box walls are plain plastic slabs; bench grain reads a little blurred.
- Next fix: microscope further back/right and darker enamel, or crop it to stage and arm; show the smears.

## Motion plate
- First strict plate run was cut by a 900 s timeout at 2.1 s of clip; measured on that partial clip: 10% of frames acting
  (the next-slide was hidden most of that window, the lid swing 0.12 rad and lamp pulse 0.08 were too small).
- Rig strengthened (t = 0 picture unchanged, plate still png byte-identical in size): next-slide visible from 0.3 s on a
  3.2 s loop dropping 0.13 m with a tilt; empty lid swing amp 0.32; lamp pulse 0.35 plus emissive breathing; the
  microscope stage and condenser bob 12 mm on a 3.2 s focus cycle; the four focus knobs rotate.
- A second strict run was started in the background and had not finished when the coordinator stopped plate runs
  (nine at once starving the GPU). The plate is NOT yet verified: re-run it in Phase 19b with
  `python3 scripts/carousel/motion_plates.py out/2026-12-23/slides/slide-09.html --out-dir out/2026-12-23/work/render-09/plate --strict`.

- UPDATE: the background strict run finished after hand back with exit 0 (passes). Log: out/2026-12-23/work/render-09/plate.log

## Round 2 (rework, fresh artist, 2026-12-24)
Findings addressed: r1-slide-09 (boxes plain extrusions, white plates with no smear, box-built microscope in focus, window
missing), flow weakest_frames 9 (primitive boxes, hard wall/desk band, scope a lesser copy of 1's), flow cross_frame
[5,8,9] (dark furniture smudges on a light peach desk), flow cross_frame [4,9] (no warm key, flat mid blue).
No copy, figure or claim id changed. No display string changed (nothing to sync in copy.json).

What changed (same concept 1, rebuilt staging):
- Camera low and close over the full box: from [-0.1, 1.17, 0.78] at [0.08, 0.975, -0.08], fov 38. Full box at
  [-0.03, 0.22] ry 0.5 is the lower-left hero, ~60% of the width, all 34 slides in frame (crop check: 34 caps countable).
- Slides re-stood UPRIGHT, frosted end up, stained face toward the lens (basis x->-y, y->-x, z->-z): each shows a
  violet/rose smear above the rim and a white frosted cap. Glass transparent 0.3, depthWrite false; smear opacity 1,
  renderOrder 2. Checks throw unless bodies, frosted tabs and smears each equal FIG.aspirates_lymphoma, plus the old
  userData.count / slots checks.
- Both boxes remoulded around the chassis slide_box (its straight walls and flat lid hidden, floor/ribs/slides kept):
  one translucent polypropylene shell (rounded corners r 7 mm, bevelled, transmission 0.35 cobalt / 0.55 milk), a rolled
  rim lip, three hinge knuckles, a hinged lid on a pivot with an inner skirt, a front latch tab.
- The window is IN SHOT, top right below the counter: a cast-shadowing plaster wall (z -0.42) with an opening
  x 0.26..0.84, y bench+0.07..0.31, jambs, a sill, mullion and transom (rounded), a warm sky pane behind it (unlit,
  casts nothing). Key az 135 el 18, colour 0xffcfa0, x0.75: the window's shape lies across the bench in warm patches.
  A warm spot from the opening (no shadow) pools light on the empty box and its ribs.
- Bench is now a plum-violet epoxy resin top (0x8a46d4, rough 0.62), so the footer sits on a mid-dark saturated field;
  furniture seats lightened to a 0.28 fade 60, the footWash removed (no dark halo on a light ground).
- Microscope pushed to [0.53, -0.34]: only its stage edge and base corner at the right edge, behind the window light.
- Room: TXT.interior moved to z +0.25 (its back wall behind the sky pane).
- Rig unchanged in kind (next-slide fn into the empty box's first slot, empty-lid swing on the new lid pivot, scope lamp
  pulse, stage bob, knobs). The scope parts are now mostly out of frame; the plate still has next-slide and lid in view.
  Plate NOT run this round (coordinator); showrunner to run motion_plates --strict.

Renders this round: 6.
1. too close, box cropped, bench blown white by a glossy backlit top; pane hidden inside the room wall. qa FAIL (site
   contrast 1.9).
2. pulled back a little; still cropped; lid crossed the dek. qa FAIL (site contrast).
3. camera raised; window showed but filled the top right under the counter (counter contrast 1.8). qa pass WARN.
4. camera back, window shortened below the counter: whole box in frame; qa WARN (bottom third dead).
5. full box forward to fill the lower frame, plum bench; qa WARN room verdict only.
6. key az 135, warm bounce spot on the empty box, key x0.75. qa WARN (fails 0, warns 1: ROOM IN FRAME verdict),
   value_register ok (mid 0.375, grey mid 0.004, near black 0.003, vivid 0.857).

Still weak:
- The full box stands in cool shade; the window's warm patches fall beside it, not across its slides.
- The smear is a speckle texture; at feed size the row reads as violet glass, not as cells.
- The full box's open lid is a large flat cobalt panel behind it on the left.
- Palette leans heavily blue/violet; the window is the only warm light event.

## Round 3 (rebuild, concept 2, fresh artist, 2026-12-24)
Built CONCEPT 2, the courier case at the door, as a new slide at the same path (round 2 backed up in
runs/carousel/2026-12-23/round2/). No copy string, figure or claim id changed. Nothing to sync in copy.json.
The dek is unchanged word for word; only its CSS changed (24px, width 540).

Picture: a receiving counter (plum epoxy top on a cobalt cabinet) in the corner of the lab beside a door in the right
wall. Hero: a teal moulded courier case (built in the slide at true size 40 x 30 cm, nothing in the kit fits): hollow
shell from rounded extrusions, mould rib, gasket lip, a violet foam insert cut with 4 x 7 flat slide cutouts each with
a finger notch, ALL EMPTY (check throws if any slide sits in the case at rest), an egg crate pad in the lid, two open
latches, a rubber fold down handle on mounts. Beside it a white temperature logger (green LED) and a gel cold pack.
In front of it, lower right, the study's own slide box (chassis slide_box remoulded as in round 2, lid now hidden so
no flat lid panel) with exactly FIG.aspirates_lymphoma slides; checks throw on userData.count, slots, slide bodies,
frosted tabs and smears. Smear texture replaced by a smoother feathered violet/rose canvas. No microscope (frame 1's
bench; acceptance "the microscope carries no phone" is met by having none). No cabinet or drawer (frame 8).

Camera: perspective fov 42 from [-0.78, 1.47, 0.98] at [0.06, 0.84, -0.24], standing three quarter, about 25 deg down.
Light: TXT.deckRig key az -55 el 36 (the deck's own bearing), colour 0xffcf9e, map 4096, size 1.6; a warm non casting
spot from the doorway onto the counter. Room: TXT.interior 3.0 x 3.0 x 2.8 at z -0.15, violet vinyl floor plane over it,
my own extruded plaster right wall (x 0.45) with a door opening z -1.25..-0.4, painted jambs and head, aluminium
threshold, a violet steel leaf swung out against the outside wall, an unlit courtyard pane outside at x 0.79.
Type: bottom left column, hook left 72 top 690 width 560 (fit 62..80, 3 lines), dek 24px width 540 following, all on
the quiet plum counter; the case sits upper right, the slide box lower right.
Film rig (plate NOT run, per coordinator): next-slide fn drops a slide into one foam cutout (hidden at t=0), logger LED
blink, two latches swing, case lid swing 0.06, door leaf swing (mostly hidden now).

Renders this round: 6.
1. case far too close, type struck by the case edge (qa FAIL "text struck by a drawn rule"), door wall built mirrored.
2. pulled back, key moved to the deck bearing: case reads well; qa FAIL top-loaded (bottom third dead).
3. type to a bottom left column, slide box brought forward lower right, door wall mapping fixed: qa WARN.
4. door leaf rehung, box lid dropped. qa WARN (bottom third warn).
5. courtyard pane brought inside the door's view, gel pack moved. qa WARN.
6. leaf swung out against the outside wall, courtyard repainted warm, gel pack lower right. qa WARN, fails 0,
   warns 4 (ROOM IN FRAME verdict; worst point contrast 4.3 hook, 4.1 kicker, 4.2 counter). value_register ok
   (mid 0.765, grey mid 0.001, near black 0.012, vivid 0.924).

Still weak (next artist start here):
- THE DOORWAY: the opening behind the lid still reads as a lavender panel, not a bright warm door to outside. The
  courtyard pane (MeshBasic, peach gradient) does not seem to show; the lavender may be the room's right wall (x 1.5)
  or the grade. Crop slide-09.png x 900..1520, y 0..300 and check: the pane is at x RIGHT_X+0.34, rotated -PI/2.
  If the outside showed warm and bright, "from other institutions" would read beyond the case.
- The egg crate pad reads as polka dots; lower amplitude or a proper pyramid foam.
- The 34 slides read as a white comb with blue stripes; smears only faintly violet at feed size.
- The palette is cool (teal, violet, cobalt); the only warm is meant to be the doorway.
Self score 7.3.

## Round 4 hard-fail (fresh artist, 2026-12-24)
Worked from the round 2 slide (the deck's selected version, identical to runs/carousel/2026-12-23/round4pre/slide-09.html),
not the round 3 courier case. Fixed the two r2 fixes; copy, FIG, claim ids, camera, type and rig unchanged. No gold used
(the frame had none before either).
- Empty box moved forward into the window's warm pool: EMPTY_AT [0.26,-0.22] -> [0.18, 0.0], ry 0.35. Its shell is now
  clear polypropylene (transmission 0.82, rough 0.14) and remould() takes `wallRibs`: a full height rib comb moulded on
  the inside of the front and back walls (2 x (slots+1) instanced ribs, warm white 0xfff4ea, check throws on count), so
  the bare slots read as a row of lit ridges behind the clear wall. The bounce spot is stronger (2.6, angle 0.36,
  distance 2.2) and aimed 5 cm behind the box centre, so the box stands in the middle of the pool.
- Slides: glass opacity 0.16 (34 stacked layers no longer go opaque lavender), a polished sea green edge strip on each
  long edge ('slide-glass-edge'), the frosted end a matte slightly translucent physical material (not paper white),
  and a new smear: four shared canvas variants of a smooth feathered tongue (rose CH.CYTO body, CH.NUCLEUS veil, soft
  blurred cell fringe), placed below a clear glass band under the label. Counts of bodies, tabs, smears still checked.
- Site line seat on its own (a 0.34 fade 110) after qa warned worst-point contrast 4.1 on the site over the pool.
Renders this round: 4. Final: qa WARN fails 0 warns 1 (ROOM IN FRAME verdict only); value_register ok (mid 0.318,
grey mid 0.004, near black 0.005, vivid 0.821). Motion plate not run (coordinator); rig unchanged in kind, the
next-slide still drops into the empty box's first slot.
Still weak: at feed size the smears read as a soft violet band through the row rather than 34 separate smears; the
microscope corner at the right edge is still a pale slab; the full box's open lid is a large flat cobalt panel.
Self score 8.0.

## Round 6 hard-fail (fresh artist, 2026-12-24)
Worked IN PLACE on the live r2 slide (same concept, camera, type corner, copy, FIG, claim ids, rig). The rejected r5 attempt
(runs/carousel/2026-12-23/round5/) was read for what not to repeat: its opaque full-height white frost tabs and a merged
violet smear band; its empty-box move and inner rib comb DID land with the r5 critic, so both were ported.
No gold in this frame before or after (accent rule untouched). Motion plate NOT run (per prompt); rig unchanged in kind.

What changed (r5 fix 1, the boxes and slides):
- Full box turned to ry 0.2 (FULL_RY, was 0.5) so the row runs squarer to the lens and each slide gets its own strip.
- Each slide: clear glass (opacity 0.12), a bright polished edge strip on both long edges ('slide-glass-edge', emissive
  sea white), a matte frosted label end (20 mm, true size), and one of six feathered smear canvases (rose body, violet veil,
  cell fringe) set just under the label, varying a little in length and seat per slide. The checks on bodies, tabs,
  smears and userData.count/slots still throw on a mismatch with FIG.aspirates_lymphoma. At 1080 each slide reads as a
  glass leaf with its own smear; the 34 can be counted by their bright edges.
- Shell: 3 mm moulded walls, a lighter cobalt (0x2f62f2, transmission 0.1, rough 0.38), a clearcoated pale rim (rim 0x7c9cff)
  as the key highlight, a steel hinge pin and bigger knuckles, a violet canvas contact shadow under each box (plus
  TXT.contact). A cool front fill (dir light 1.1) and a warm bench bounce point light grade the box front.
- Empty box at [0.18, 0.0] ry 0.35, clear shell (transmission 0.82) with the inner rib comb (wallRibs), in the warm pool.

What changed (r5 fix 2, scope and window):
- Chassis microscope at [0.37, -0.25] ry -0.45, enamel 0x5446c8, no phone, no slide, under/in front of the window, its
  head cropped by the frame top under the counter. Soft focus in develop(): a blurred, slightly hazed copy of the frame
  through a feathered mask on CH.rectOf(scope), with the empty box's rect cut back out so it stays sharp.
- Window: 0.74 m wide, three lights by two (two mullions, a transom, glazing bars), jambs and head, a casing on the
  wall face, a sill with nose and an apron. Outside pane toned down (colour 0xe2d6dc) so it reads peach sky, not blown.
- Shaft: a SpotLight with a canvas gobo of six panes from off-frame right (1.05, 2.35, 0.35) at the wall behind the
  headline. IT DOES NOT READ: on the saturated blue plaster a warm light barely registers and the type seat covers it;
  it only lifts the top centre of the wall. A lighter, warmer plaster (0x5277e2) plus a lighter hook seat made qa refuse
  "text struck by a drawn rule" (the plaster mottle under brighter light), so that render was reverted.
- Dek width 560 -> 470 (copy unchanged, 7 lines) so it clears the window sill and empty lid (qa strike fail otherwise).
- Seats: hook+dek a 0.4 fade 150, dek a 0.3; counter a 0.38; site a 0.5 fade 110.

Renders this round: 6.
1. scope in, slides re-dressed, shaft: qa FAIL (dek struck at the sill/lid line; scope shadow band across the wall).
2. shaft raised over the scope: qa FAIL (dek strike, contrast 3.5).
3. shaft warmer/softer: qa FAIL (dek struck by sill and lid edge, site 2.9).
4. dek 470 wide, site seat up: qa WARN fails 0 warns 2; value_register ok.
5. lighter plaster, shaft on the headline: qa FAIL (strikes from wall mottle). Reverted.
6. = render 4: qa WARN fails 0 warns 2 (ROOM IN FRAME verdict; site worst point 3.9, box mean 5.4); value_register ok
   (mid 0.575, grey mid 0.003, near black 0.016, vivid 0.806).

Still weak (next artist start here):
- The warm shaft on the wall behind the type is not visible; the upper left is still one blue field. A shaft needs a
  less saturated wall where it lands, or a different light path, and qa's strike detector bites on the plaster mottle.
- The full box's open lid is a big flat cobalt panel on the left.
- At 432 px the slides read as a white comb of labels over violet; the count is clear only at 1080.
- The microscope is large and saturated; it may compete with the boxes despite the blur.
Self score 7.8.

## Round 7 hard-fail (fresh artist, 2026-12-24)
Worked IN PLACE on the live r6 slide (backup of the r6 file: out/2026-12-23/tmp/slide-09.r6.html; round 6 backup in
runs/carousel/2026-12-23/round6/). Same concept 1, type top left (hook/dek CSS unchanged), copy, FIG, claim ids, checks and
rig unchanged in kind. No gold in this frame before or after. Motion plate NOT run (per prompt).

r6 fix 1 (full box fans, slides read as glass, count at 432):
- FULL_RY 0.2 -> 0.45 (about 15 to 20 degrees more, the right end recedes) at FULL_AT [-0.05, 0.24]: the row now fans in
  depth and each slide shows its face at an angle.
- Frosted end cut from 20 mm to an 11 mm cap at the top (frost mesh scale.x 0.55, re-seated at the top end); the clear glass
  band and the violet smear now show beneath it. Polished edge strips thicker (1.3 x 1.1 mm) and brighter (emissive 0.8).
  At 432 the row reads as separate glass leaves with white caps; countable at 1080.
r6 fix 2 (empty box forward and larger, warm shaft across it and onto the wall behind the type):
- Camera stepped back: CAM [-0.1, 1.2, 0.92] LOOK [0.07, 0.975, -0.06] (fov 38). EMPTY_AT [0.18, 0.0] -> [0.16, 0.12],
  ry 0.5: it is now about the full box's size on screen, the second subject. Shell 0xcfc4ec transmission 0.45 (was blown
  white at 0.82), slot ribs peach 0xffd4b0 so the bare slots catch warm light. Old warm bounce spot set to 0.
- THE SHAFT, rebuilt: a SpotLight from a side window off frame right, (2.4, 1.6, 1.2) -> (0, 1.05, -0.15), angle 0.17,
  penumbra 0.12, colour 0xff7a48, intensity 160, casting, with a canvas gobo of three tall lights and VERTICAL mullions only.
  The window wall is now blue violet 0x5a60e2 (warm light only reads as magenta on a wall with some red in it) and flat
  (txSurface false). The microscope casts no shadow (soft background) so the shaft reaches the wall.
- WHY vertical only and the measured gobo: qa canvas_rules (.claude/skills/carousel-engine/qa.py) flags any row in a text
  line's glyph band with an unbroken one-em run more than 28 grey levels off the band median. A mullion shadow edge or a pane
  edge inside the type column fails "text struck by a drawn rule" on every line (renders 1 to 4). Measured on render 4:
  gobo u 0.676 lands at screen x 195, u 0.857 at x 600 (about 2240 px per u), so the outer light was sized to u 0.605..0.9:
  one lit pane spans the whole type column, its mullion shadow falls in the left margin (x 0 to 40).
- Seats: hook+dek one seat a 0.42 fade 190 (the extra dek seat removed).

Renders this round: 6.
1. fan + caps + empty forward, wide gobo cone: qa FAIL (transom shadow across the dek), empty box blown, full box cropped left.
2. camera back, narrow cone: qa FAIL (pane edges in the type column).
3. vertical mullions only, darker wall: qa FAIL (pane edge at x 195 inside the column).
4. flat wall: same FAIL (it was the pane edge, not the surface).
5. gobo re-sized from the measured mapping: qa WARN, fails 0.
6. gobo lower panes brighter (more stripe on bench and box): qa WARN fails 0 warns 2 (ROOM IN FRAME verdict; site line
   worst point 4.0, box mean 6.7); value_register ok (mid 0.723, grey mid 0.003, near black 0.007, vivid 0.814).

Still weak (next artist start here):
- The shaft on the wall reads as a soft magenta glow with a rounded top (the spot cone's circle) and one dark margin band, not
  crisp window panes. Widening the angle moves the panes; re-measure the u mapping after any change to angle or target.
- The empty box is pale and milky with a hot spot on its lid; the warm stripes across it and the bench are faint.
- The full box's left end and lid touch the left edge; the microscope head is still blocky under its blur.
Self score 7.8.

## Round 8 hard-fail recompose (fresh artist, 2026-12-24)
Built CONCEPT 2 (the courier case at the door) as a new slide at the same path, by order of the showrunner (concept 1 was
stuck at 6.9 to 7.5 over four builds). Started from the round 3 courier case (runs/carousel/2026-12-23/round3/slide-09.html,
critic 6.7) and its r3 findings, plus the round 7 remould/slide dressing. The r7 live file is backed up at
out/2026-12-23/tmp/slide-09.r7-live.html. Copy, FIG, claim ids unchanged; hook/dek CSS identical to r7 (top left, hook
left 80 top 150 width 560, fit 60..76 3 lines; dek width 470 24px). No gold anywhere. Motion plate NOT run (per prompt).

Picture: a lilac laminate receiving counter against a lilac painted wall (flat, txSurface false, a soft warm non casting
wash on it behind the type), an open doorway at the right edge with a warm yard pane outside. Hero, right half: a teal
moulded courier case built in the slide at true size 40 x 30 x 12.5 cm: hollow shell, two flank ribs, rolled rim, recessed
draw latches (dark pockets, nylon bodies with rubber grips, steel hooks) thrown open, a rubber handle on bosses, a pressure
valve, a 9 knuckle piano hinge with steel pin, lid open past upright with a proper egg crate pad (no offset term, so no
"scales"), a lighter lavender die cut foam insert with 4 x 7 slide pockets over a deep indigo floor, every pocket EMPTY
(check throws). A blank card tag (extruded, chamfered, eyelet, string) hangs from the handle. A quilted gel pack (welded
flange, 2 x 4 puffed cells) on the counter between. Foreground, lower centre: the chassis slide_box remoulded (r7 remould)
with exactly FIG.aspirates_lymphoma slides upright, frosted caps 16 mm, glass edges tinted and dimmed so the caps read as a
row of separate white tabs over the dark lid; checks throw on userData.count, slots, bodies, tabs, smears.
Camera: perspective fov 42 from [-0.3, 1.28, 1.1] to [0.1, 1.02, -0.1] (38 cm above the counter, about 15 deg down).
Placed with a small projection helper out/2026-12-23/tmp/r8/proj.py + search.py (keeps the case right of x 0.52 above the
dek line, lid top below the counter, box clear of both footers, the counter's back edge below the dek).
Light: deckRig key az 100 el 24 (through the doorway side), colour 0xffcfa2; the back wall, trim and door leaf cast NO
shadow (otherwise the wall blacked out the key); cool front fill; door spill spot 1.2; wall wash spot 3.0 (pink, no edge).
Film rig: next-slide fn into one pocket (hidden at t=0), tag swing + turn, latches swing, case lid, door leaf, box lid.

Defects found: TXT.snapshot's surface pass rebuilds a plain SphereGeometry from its parameters (radius 1 m), so a sphere
deformed in place became a 1 m translucent ball round the camera (frame washed blue). Set mesh.userData.txBevel = false on
any deformed primitive. Also Object.assign(mesh, {position}) throws (read only).

Renders this round (successful): 8 (one debug). Final: qa pass WARN fails 0 warns 1 (ROOM IN FRAME verdict only);
value_register ok (median L* 42.3, mid 0.705, grey mid 0.001, near black 0.005, vivid 0.948).
Self score 7.6.
Still weak (next artist start here):
- Palette is all blue/violet/teal; the warm door light is only a strip at the right edge, the key reads pink not warm.
- The 34 slides are seen nearly edge on: countable white caps at 1080, a fine comb at 432; no violet smear shows.
- The case front sits in fill light and reads a little flat; foam pockets are seen at a shallow angle.
- Lower left counter is plain (the footer's quiet).

## Panel round 2 (fresh artist, 2026-12-24)
Live slide was the round 7 window version (same bytes as runs/carousel/2026-12-23/panel_r1/slide-09.html); the round 8
courier case is not live. One change answering all three judges and the critic: crop the jamb, glass slides, shaft from
the full box onto the empty box, box turned toward camera. Copy, FIG, claim ids, film rig untouched. No gold in this frame
(none before either).
- WIN x0 0.22 -> 0.66, x1 0.96 -> 1.4: the window and its white jamb/casing are now past the right edge (projected x0 at
  about screen x 1150 of 1080). The wall behind the boxes is plain plaster with the blurred scope.
- FULL_RY 0.45 -> 0.19 (about 15 deg toward camera): slide faces and smears show.
- Slides: glass 0xc8f2ea opacity 0.2; edge highlight now a hairline (1.05 x 0.45 mm), aqua 0xb4f4e6, emissive 0.22,
  opacity 0.75 (was a 1.3 mm white emissive bar, the "white tabs" picket). Frost cap unchanged (11 mm).
- Light: the old right spot keeps only a soft warm wall wash (SHAFT_I*0.45, penumbra 1, no gobo, no cast, aimed at the wall
  behind the type). New warm shaft SpotLight 0xffb070 SHAFT_I*0.42, angle 0.17, penumbra 0.25, from (-1.75, 1.7, 0.5)
  (window off frame left) to (0.1, bench+0.03, 0.06), gobo of three vertical panes, casts: stripes run across the full box
  and the bench onto the empty box. Empty box shell 0xcfc4ec -> 0xb9aef2 (was blown white).
- .src seat a 0.28 -> 0.55 fade 80 (render 1 had c7 c15 at worst 3.1).
Renders: baseline + 3. Final qa pass WARN fails 0 warns 1 (ROOM IN FRAME verdict only); value_register ok (median L* 41.7,
mid 0.658, grey mid 0.000, near black 0.008, vivid 0.901). Ground band residual std (16 px box blur): 35.0 / 15.2 / 40.8.
Self score 8.0.
Still weak: the warm shaft reads pink on the violet bench rather than amber; lower right bench is a bright pink pool from the
fill; the scope is soft and plain behind.
