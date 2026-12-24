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
