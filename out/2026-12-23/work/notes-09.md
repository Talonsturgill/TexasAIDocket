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
