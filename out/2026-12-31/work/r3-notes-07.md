# r3-notes-07, rework of slide 7 (2026-12-31), round 3

Findings fixed (r2-slide-07.json):
1. Frontal, evenly spaced, small keys: camera now fov 36, turned 32 degrees (from the right), 1.78 m out, eye at
   BTOP - 0.10 (just under the board top) so the board edge stays near level under the dek while the rows recede
   to the left. Keys and hooks at S 1.55 (was 1.28), spacing SP 0.262, rows YT = BTOP - 0.068, YB = BTOP - 0.29, so
   the lower row tucks up between the upper keys. Aim target [0.04, BTOP - 0.31, 0.03] at pixel (578, 818). Board runs
   off left, right and bottom. Tagged key (lower right) is nearest the lens and largest.
2. Tag twists toward the window: chain leaves the ring on the window side (-x), tag rotation y -0.5. Tag 64 x 98 mm
   (was 74 x 122) so it and its label clear the footer. Accent share within 12 Lab of #FF5A1F 0.0097 (accent07.py),
   all inside the tag box; nothing else orange.
3. Pills: dropped `.lab.plain` for the spine accent pill (`.lab`, TXLOOK.css explainer cerulean gradient, dark ink),
   24 px, border radius 22. Each pill is pinned from the rest pose geometry: blade tip via key.localToWorld for the six
   bare keys (dy 8 px), tag bottom via tag.localToWorld for Other first licenses (dy 2 px), so that pill sits right
   under the orange tag as one unit. The '#lab6' seat was removed (the pill is opaque now).
4. Wood: ring spacing h/250 (was h/160), ring alpha lower, so the rings read finer.
Footer seat a 0.42 (was 0.32) for the c9 c8 c17 contrast.
Kept: every word, headline position, FIG, all checks, TXT.frame/add/snapshot calls, motion rig (7 key swings, tag swing, tag turn).

Renders in render-07c: 1 new camera (too low, tag label struck site line, board edge on dek), 2 pulled back to 1.78 m
and eye lowered (fits), 3 nudged right + 24 px pills (Renewals 66 px from edge warn), 4 nudged right 16 px and firmer
footer seat: qa WARN fails 0 warns 1 (ROOM IN FRAME verdict only), value_register ok (grey mid 0.118, vivid 0.382,
near black 0.002). Motion probe ok, changed_share 0.0482, none unrigged or weak.

Still weak: Renewals and Cities pills sit either side of the Hospitals hook, a little crowded; the board grain still
reads as soft horizontal stripes under the key shadows. Self score 8.0.
