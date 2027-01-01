# r3-notes-04, 2026-12-31, frame 4, round 3 REBUILD (new concept)

Findings: r1 5.9, r2 5.8, both "tiled 200 pad count reads as a bar chart / UI panel". Showrunner asked for one large tactile
subject in real depth, count checked in code, type out of the far left third or low, no heavy cobalt block.

## Concept: THE OPEN PAD BOOK
One thick book of stick on heart monitor pads lies open on the cerulean sweep, perspective camera from the front at a raking
three quarter. Pages curl up from the fore edges and dive into the gutter (gull wing cross section). Far page = Without AI
(FIG.caught_before clips), near page = With AI (FIG.caught_with clips). Filled row by row from each page's outer edge, partial
row at the right end, so the two bare blocks (29 and 8) meet across the gutter. Leads run along each row's lane (gutter side)
to the book's right edge, drop over it and off the frame right. One object, continuous pages, cover, page block edges with
layer stripes, headbands. Dek unchanged; "Each clipped pad is one percent." stays true.

## Build
- Page block: ExtrudeGeometry of the cross section along x; caps and fore edges striped (canvas textures, 3.2 mm layers).
- Liners: custom strip surface on the curve (teal 0x14ad9b). Cover violet cloth 0x3f2fa6. Floor #2a84de.
- Pads/clips: lathe pads and clips from r2, baked into world matrices (bake()) and K.merge'd; tilted to the page normal.
- Camera: TXT.frame perspective fov 30, el 47, az 11; Newton solve of distance and look z so the far cover edge is at y 196
  and the near cover edge 20 px above the hook. Type: hook low left (top computed so dek bottom = 1196).
- Checks: FIG keys, whole counts, with > before, 100 pads/page, clips/leads/distinct clipped pads == figure per page, every
  pad inside frame and above the hook, no pill covers a pad, pill A clear of kicker, pill B clear of hook.
- Acts: emissive count wave per clip row (fn), pulse on the last clip per page. TXT.film 9.5 s.

## Renders (render-04c)
1 failed: gutter margin 0.028 < 0.03 (PW 0.62 -> 0.63).
2 first look: reads as a book, but liners invisible (wrong winding, block top showing), leads fanned as loose hairs off right.
3 liner DoubleSide (showed dark: back faces), floor/wall darker for type contrast, HUMP 0.03, el 41, leads gathered.
4 winding fixed (teal liner lit), trunk cable + yoke per page. Leads fan in the air, right cap dark blue slab.
5 HUMP 0.046 exp 1.9, key moved front right (az 46 el 40) so the right page edges light and casts fall back left, leads lie
  on the floor into the yoke, headbands cream.
6 KEY_SCALE 1.3, clips 0xf2b000, liner 0x0e9c8c, foam emissive off; then (7, final) gel ring 0x8fb4d8 and gel 0x9fd2ea so
  each pad shows its ring and stud. 6 successful renders, stop rule.
motion probe: ok, changed_share 0.011 (row count wave fn per clip row + last clip pulse per page).

## Gates (final)
qa WARN 0 fails, warns: ROOM IN FRAME verdict line, site line worst-point 4.4 (box 4.8), kicker worst 4.1 (box 4.5),
c38 c39 worst 3.8 (box 4.2). value_register ok (median L* 58.5, grey mid 0.000, vivid 0.885, near black 0.000).

## Still weak
- The pages still read fairly flat: the gull wing hump is subtle at el 41; a deeper curl or a lifted fore-edge corner
  (dog-ear) on the near page would sell the paper more.
- Pads are ~40 px at 1080 (every one of 200 must stay countable), so at 432 the pages read as dotted sheets.
- Lead fans on the right are busy; the two yokes sit at the frame edge. Clips a touch pale in the key.
- Right side of the frame is empty cerulean apart from the harness.
