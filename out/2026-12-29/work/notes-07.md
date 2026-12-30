# notes-07, frame 7 "One upload comes back three ways"

Concept (concepts file #1): faculty office desk under a whiteboard crowded with marker loops, arrows, boxes,
wiggles (no letters or digits, drawn by `scrawl()` in the slide). A phone on a folding stand at the left shows a
photo of the same scrawl (same function, flat, keystoned, glare). FIG.outputs card pages (html, easy, keep) stand in
walnut slot blocks on a plum felt desk pad, each with the research_page accent rim. Type low on the felt pad
(frames 6 and 8 set type high).

Camera: perspective, fov 40, from [0.19, 1.2, 1.45] to [0.19, 0.91, -0.55]. Key az 22 el 32 (window sun front right).
Room: TXT.interior teal wall 0x138a94, back wall face at WALLZ+0.1 (the wall box is 0.2 thick; render 1 hid the
board inside it). Board, desk and pad are children of R.room so roomShare counts them.
Kit: research_page (scale 1.3, edge, glow 0.04), smartphone (screen canvas painted landscape and turned a quarter),
CH.woodMat, CH.rb, CH.lathe (markers), TXT.tube (stitch), TXT.contact.
Checks: FIG keys, pages count == FIG.outputs, accent rims == FIG.outputs, labels non overlapping, labels clamped
in the 84 px margin.
Motion: pages swing yaw (amp 0.07), phone screen blink, a tray marker rocks.

Renders
1. board missing (inside wall), pages huge and cropped, pad hot magenta.
2. board in, scrawl too fat and childish, phone cut off, pad shallow.
3. scrawl finer and denser, labels 25 px, pad deep plum; pages too small, pad a big empty field.
4. failed (Layout kept pill off frame).
5. pages bigger but overlapping, phone cut at left, qa fail: counter struck by scrawl line.
6. (render 8) pages 1.3 spread with no overlap, counter seat 0.82; qa refused: 'HTML' pill struck by a scrawl line; phone still cut (its group sat 0.0775 m left of centre).
7. (render 9, last of six) phone group centred, so phone and its scrawl photo are in frame; pills opaque plum (0.86) and each seated with CH.seat a 0.55. qa WARN fails=0 warns=2 (top-loaded composition: bottom third 29% craft cells, dead lower zone; ROOM IN FRAME verdict). value_register ok (mid 0.217, grey 0.021, vivid 0.516, near black 0.008).
Probe: motion_plates --probe ok, changed_share 0.0386, nothing unrigged or weak.

Self score 7.0. Next fix if reworked: the plum pad below the pages is a big plain field (qa's dead lower zone): bring the camera lower and closer so the page blocks and phone sit lower and larger, or give the felt real light (window bars of sun across it, kept off the type), and make the phone bigger (it is the story's 'in'). The scrawl still reads a bit cartoon thick at the top left; the HTML page takes a violet shadow block from the middle page.

Weak: the plum pad under the type is a large plain field; the phone is small for the "in" side of the story.

## Rework, round 1 (2026-12-30)
Findings fixed: r1 critique (flat UI-card pages with drawn aqua outline on orange blocks; tiny phone; flat purple desk),
gates-r1 (opaque `.lab.plain` 0.86 plate; dead lower zone; aqua page needs thickness, unlit edge, contact shadow).
Flow's 3/7 leak is a copy matter on frame 3; frame 7 copy unchanged.

Changes, in the existing slide (same concept 1):
- Pages are now my own bowed foam-core cards (BoxGeometry pw x ph x 0.011, 28 segments, BOW 0.009) built with
  CH.pageTex face, cream back, and the four cut edges in CH.accentMat (unlit aqua core). No research_page edge tube.
  Fanned three quarters to the window, yaw 0.95/0.82/0.68 at x 0.1/0.27/0.44, z -0.6/-0.5/-0.4, so each casts on the next.
  Dark walnut holders with a brass slot strip, TXT.contact under each.
- Aqua light pool on the desk under each card (oval alphaMap, MeshBasic toneMapped false). Accent share measured
  0.0072 (dE<12 to #19E3C2 on slide-07.png).
- Plum felt pad removed; stained oak desk (0xb05a26). An off-frame soffit (y 1.65, rot -0.12) shades the near half,
  so the sun is a slanting streak where the phone and pages stand and the type sits in violet-leaning shade.
- Phone 1.5x on its stand at x -0.07 z -0.26, glow 0.72, cover-glass sheen; painted photo glare halved.
- Camera from [0.15,1.06,1.1] to [0.15,0.835,-0.5], fov 42. Key az 40 el 30.
- Labels: `.lab.plain` 0.42 alpha, no shadow (deck_chassis ok). Pinned on the desk at each foot; a pill that would
  touch its neighbour slides right, the row slides left if the edge stops it; throws if a pill reaches the headline.
- Board scrawl lw 0.8.
Renders (rework): 5 with images (plus 3 that threw on label layout). qa WARN fails 0 warns 1 (ROOM IN FRAME verdict;
dead lower zone warn gone), value_register ok (mid 0.276, grey 0.016, vivid 0.453, near black 0.020).
Probe ok, changed_share 0.0746.
Still weak: the right card's aqua pool is cut by the frame's right edge with a hardish rim; the pages' cast shadow on
the board's left is a large flat violet wedge; the top scrawl is still loud behind kicker and counter. Self 7.6.
