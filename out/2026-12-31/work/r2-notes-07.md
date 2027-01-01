# r2-notes-07, rework of slide 7 (2026-12-31), round 2

Findings fixed (r1-slide-07.json, flow.json the_turn):
1. Orange board gone. Board is now flat sawn pale ash, honey varnish (color 0xe6c07a, material 'ash-board-varnished-wood'),
   grain painted at the board's own aspect (4096 x ~3800, repeat [2,1], anisotropy 16): stroked cathedral ring contours
   around three piths (periodic arch so the repeat has no seam, rings never cross), 2600 hairline grain strokes, 9000
   pores, two pin knots, varnish scuffs. Board 2.9 x 1.35 m, 14 mm rounded edge, runs off left, right and bottom.
   Accent measure (out/2026-12-31/work/accent07.py, CIE76 at 216x270): share within 12 Lab of #FF5A1F = 0.0111, all
   of it inside the tag's box (x 131 to 149, y 199 to 239 at thumb). Nothing else orange.
2. Tag colour: tag material MeshStandard, color 0x5a1a06, emissive ACCENT 0.92, toneMapped false (bars emissive 0.62).
   Reads on screen within 0.4 Lab of the accent at its closest. Tag enlarged to 74 x 122 mm.
3. Icon panel read: camera fov 34 (was 24), turned 31 degrees (was 20), 1.95 m out (was 3.05), so the board recedes and
   the tagged key (lower right) is nearest and largest. Rest swings differ per key (piv.rotation.z 0.04 to 0.1 either
   way, key yaw up to 0.45). Rubber heads thicker (10.5 mm extrude, 2.8 mm bevel). Light lower and raking: az -55 el 24.
   Labels use the quieter .lab.plain pill at 24 px (cyan pills were the UI card read). The tagged key's label sits to
   the right of its tag (text-align left) so the bottom clears the footer; CH.seat('#lab6', a 0.26, fade 26) knocks
   the grain out behind it (qa had refused a ring line striking through it).
Kept: every word, FIG, all checks, seven keys six bare one tagged, motion rig (key swings, tag swing and turn).

Renders in render-07b: 1 baseline (as left), 2 pale ash blown out, 3 honey but board bottom edge struck the site line,
4 per-pixel rings made chevrons with a seam, 5 stroked rings crossed (spaghetti), 6 non-crossing rings (ring struck
label 6), 7 hairline grain + label nudge (still struck), 8 seat on '.lab' made a slab (reverted), 9 seat on '#lab6'
only: qa WARN fails 0 warns 4 (ROOM IN FRAME verdict; worst-point contrast 4.3 Counties, 4.4 Emergency districts,
4.3 c9 c8 c17), value_register ok (grey mid 0.126, vivid 0.335, near black 0.000).
Motion probe: ok, changed_share 0.0355, none unrigged or weak.

Still weak: the ash grain reads soft and sparse at full size (rings like faint ruled lines), the board is pale so the
keys sit on a light field with soft lavender shadow blobs; keys still modest (about 200 px tall at 1080). Next: denser
ring spacing with more contrast, keys at S 1.4.
Self score 7.6.
