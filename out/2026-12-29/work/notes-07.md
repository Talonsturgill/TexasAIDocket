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
