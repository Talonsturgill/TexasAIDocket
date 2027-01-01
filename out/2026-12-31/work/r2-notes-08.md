# r2-notes-08, slide 8 "Behavior analysts have to ask first" (round 2 rework)

Findings fixed in one pass (r1-slide-08.json, flow.json weakest_frames slide 8, flow cuttable note on 8):
- Laptop was a near black slab: now the kit laptop in 'silver' with its shell swapped for a brushed aluminium
  MeshPhysical (metalness 0.62, roughness 0.42, a streaked roughness/bump map, anisotropy 0.45, env 0.5). Reads as a
  thin pale clamshell with a lit front lip, hinge line and sleep LED under the clipboard.
- Lower 40 % navy field is gone: table repainted buttercup (worn to maple at the rim), a cobalt wool felt mat under the
  laptop runs to the frame foot so the footer sits on saturated felt, not a black band. value_register: near black
  0.001, grey mid 0.019, vivid 0.663.
- Camera dropped to a child's eye: FROM [0.04, TOP+0.23, 0.44], FOV 42, clipboard centre aimed to (560, 880). The
  clipboard and pen are large in the lower half, the back wall fills the top 40 %.
- Type moved onto the wall, top left (hook left 72 top 150 width 572, 2 lines, fit 64 to 82; dek same column). Top
  left cell chosen so frames 7, 8, 9 are not three in a row in the top middle cell (distinct_check max run).
  Wall is cerulean eggshell 0x2f6fd4 (a buttercup wall would not hold white type), crossed by the window's soft
  mullion shadows; a thin mint wainscot and cream rail show just above the table line.
- Toys: blocks are painted beech (grain under the paint, chipped corners back to raw beech in map and bump, rounder
  bevel, matte 0.52 roughness), triangle UVs fixed; ring stacker rings are CH.woodMat lacquered wood.
- Contact shadow halos were the olive blotches: TXT.contact opacities cut to 0.3 to 0.4 with tight layers, the key's
  shadow map does the casting. Window gobo holes enlarged (hw 0.85, hh 0.75) so the table is sunlit.
- Chrome clip: metalness 1, roughness 0.1.
- Copy: new dek set word for word ("The ambulance line is about telling you. ..."), src "c43 c44 c5". The new dek makes
  the contrast with the ambulance rule explicit, which is what flow.json asked for before 8 could stay.

Checks in code: FIG empty; laptop shut (lid height over the mat); pen tip on the signature line; clipboard top below
the dek foot +30; dek foot above the rail line; clipboard visible height >= 0.31 H (it is ~484 px = 0.36 H); no toy
rect crosses the dek; laptop front lip above the footer band.

Renders (render-08b): attempts 1 to 4 were my own throws (shell match, toy into type twice) and do not count; 5 new
layout; 6 brushed lid, chrome, bigger sun (dek contrast warn 4.1); 7 darker wall (contrast ok), lid still mirror blue;
8 contact halos cut, lid duller; 9 felt mat, triangle UVs. Final: qa pass, 0 fails, 1 warn (ROOM IN FRAME verdict);
value_register ok. Motion probe ok, changed_share 0.027 (sleep LED blink, top spin + precess, pen roll).

Still weak: the lid's top reads pale silver blue and a little streaky; a critic may call it a tray or glass. The block
chips are small at 432 px. The spinning top is cropped by the right edge.
