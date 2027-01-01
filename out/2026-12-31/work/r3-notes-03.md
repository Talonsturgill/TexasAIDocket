# r3-notes-03, slide 3 rework, round 3 (same slide, fixed in place)

Findings fixed: critiques/r2-slide-03.json (blanket reads as dunes, no tuck/crease at rails, thin hem; flat navy ceiling
slab behind the type) plus the showrunner's kicker clearance note. Backup of the r2 file: out/2026-12-31/backup_r2/slides.
Render dir: work/render-03c. Copy of the render-5 state: work/r3-03/slide-03.r5.html (+ png).

## What changed
- TYPE: hook top 120 -> 136 (kicker is top 80, size 24, so about 26 px of clear air). Still centred at the top; the camera
  pitch re-solves from the dek so the door header still lands under the dek.
- CEILING: the lid is now channel tufted padded vinyl, seven lengthwise rolls (rollAt, depth 0.03 m, soft cos^2 valleys,
  no drawn seam so qa sees no rule through the dek). Two warm LED light bars in the lid at x +-0.33 (anodised housing,
  diffuser lens, end caps); each bar's far end is SOLVED from the projection to stop 16 px above the hook, and a throw
  fires if that leaves under 0.2 m. A warm point light under each bar (0.95, dist 2.8) lights the rolls, so the top
  third reads as lit upholstery falling off to cobalt behind the type. A padded cobalt trim crosses the lid's far end, and
  the door header block now runs up to the roof skin (a pale wavy gap showed there before). There is a ceiling grab rail
  at x -0.62, but it lands off frame at the top right. It can't go anywhere visible without crossing the type.
- BLANKET: knees broader and rounder (XK 0.145, SIG 0.14, falloff exponent 2.6, heights 0.245/0.225). The valley is now
  one broad U (bridge 0.6 + 0.32 (x/XK)^4 of the lower knee), and the folds that crossed into it (the spike) are removed.
  The broad folds now run diagonally from each knee to the rail contact points. From z 0.02 to 0.43 the wool runs taut
  from the knee crest out to the side rail's top tube (slight catenary sag), wraps the tube (r 0.017) and hangs outside,
  pinched in toward the posts. At the lap (z -0.2 to 0.1), where the rails show bare in both bottom corners, the wool is
  tucked down between the mattress and the rail, with a crease groove and a small ridge just inside the edge.
  Cuff CT 0.04, with a thick rolled hem tube (r 0.03) at the fold. The wristband rides over the roll (lapTop includes
  the roll profile). Wool sheen 0.3 -> 0.18.
- Rig unchanged: highway drive, car falling behind, strap swing, panel lamp blink. Probe ok, changed share 0.0059.

## Renders (render-03c)
- r1 baseline (r2 picture). r2: lights, rolls, rail drape over the whole rail span: side humps, and the wavy gap at the header.
- r3: drape only beyond the knees, U valley, trim. r4: taut knee to rail, header block to the roof.
- r4b: drape over the near rails too: the corners turned to wool ripples and the rails vanished. Reverted.
- r5: tuck at the lap rails, rails visible again. r6: rolls deeper, ceiling lights stronger: the channels read at the top.
- Final gates: qa pass (0 fail, 1 warn: SKY IN FRAME verdict), value_register ok (mid 0.353, grey 0.008, near black
  0.002, vivid 0.497).

## Still weak
- The blanket still reads partly as soft mint hills. The knee to rail contact is hidden behind the thighs and the label
  paddle from this eye point, so the visible steel contact is only the lap tuck in the bottom corners.
- The rolls under the type are dimmed by the type seat, so the ceiling's form reads mainly in the top fifth.
- The fat rolled hem sits mostly under the wristband.
Self score 7.9.
