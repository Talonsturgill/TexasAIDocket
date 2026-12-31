# notes-07, frame 7 of 9 (2026-12-30), "It scored 75 percent. They didn't keep it"

Concept (concepts file pick 1): two cutaway coke drums on a cobalt sweep over a butter floor, set at two depths instead of side by side.
- Near drum (D1 [-6,0,4]) is big and runs off the top left. Its coke is a displaced porous mass: a top heightfield over the half disc behind a section plane at z = 0.38 r, a section face with strata, pores and needle glints, and wet foam bubbles on top. A thin glowing turquoise rod with two end caps (plus a wall ring) sits at ONE flat height (LEVEL1, 0.36 of the shell). The foam humps above it and dips below it, and code checks that it crosses both ways. That is the "level guess" the beat is about. Drips and tide lines on the wall above it show where the coke stood before.
- Far drum (D2 [11,0,-70]): coke in the lower 22 percent with a bored hole. A drill stem hangs from a teal yoke, and its head throws two water blades with spray sprites.
- Score: kit score_lamps (right = FIG.score_right, of = FIG.score_of, w 6.2) turned 0.3 rad on a navy steel plinth with brass trim, bolts and feet. Code checks lit = 3 and lit + dark = 4 against FIG.
- Kit pickup (white) at the far drum's foot, for scale.
Camera: fov 40, from [3,3,42], look [2,13.2,-6] (about 12 degrees up), so the far drum's top lands under the type.
Light: CH.rig deck key (az -48, el 38), shadow size 110, target [3,8,-28]. Studio w300 d280 h150, radius 26, top 0x1636a8.
Type: top right, right aligned, hook 3 lines (fit 62 to 78), dek 4 lines at 28 px, inside the 80 px margin. A 2D cobalt sky gradient behind the type (masked off the near drum from x 330 to 470), then a hook and dek seat at a 0.26. Furniture seats at 0.36 (kicker 0.6, site line 0.5).
Act: drill-stem spin 3.2 rad/s, two spray pulses, foam bob on the near drum. Probe ok, changed_share 0.0066 (not weak).

Renders: 1, a throw (the foam did not dip below the level, so the dips were fixed). 2, everything too close, the far drum ran under the type. 3, duplicate (edit script failed). 4, recomposed in depth, pickup too close. 5, lamps moved, coke level lowered, qa kicker strike. 6, cobalt top, plinth, tide marks: qa pass. 7, sky gradient masked off the drum. Final: qa WARN 0 fail 4 warn, value_register ok.
qa warns (final): site line worst point 3.2, dek worst point 3.0 (box 4.1), c21 c38 low contrast about 2.8 and worst point 2.4.

Still weak:
- The lamp bar (turquoise face, brass rims) on its plinth still reads a little toy or UI-widget. The lit lamps read as pale cream discs against the cream floor, not glowing.
- The coke texture reads as purple gravel and glitter more than glossy porous carbon.
- The far drum is small, so its water jet is a small detail.
- The interior orange above the near coke is a big plain area, with only tide marks on it.
- Next fix: put the lamps against a darker backing, or raise their emissive and bloom, and build the coke with larger pore cavities.

## Rework round 1 (fresh artist, 2026-12-31)
Findings fixed (r1-slide-07.json, 5.8): recomposed to the planned pair, drums at one scale; a lamp bar that read as a box; coke that read as noise; "they didn't keep it" not shown; a bare butter floor.
- Composition: two kit coke_drum (cut) at x = -9.2 and +9.2, rotation.y +-0.2 toward the lens. They fill the frame edge to edge and run past the top. Camera fov 44, from [0,10.4,40], look [0,13.6,0]. Key is CH.rig default (az -48, el 38), shadow size 70, target [0,10,0]. Studio w320 d300 h170, top 0x1636a8.
- Type: a cobalt column between the drums, top centre. Hook left 350, width 380, centred, 4 lines (fit 56 to 72). Dek 26 px, 5 lines. A 2D cobalt gradient masked to x 300 to 780 down to y 820, then CH.seat a 0.3.
- Left drum: coke to 0.42 of the shell. makeCoke was reworked: displaced section face with low frequency strata and big cavities (pitAt), glossy physical material (clearcoat 0.55, txSurface off), froth bubbles crowded on the crests, 70 needle glints, 46 broken lumps. Code checks the foam crosses the level both ways. The level the model guessed is now a dull painted teal ring on the inner wall (no glow).
- Right drum: coke at 0.2 with a bored hole of r 1.2 (rough, darker wall). Drill stem, nozzles, two water blades, two spray sprites.
- Deck: a yellow grated steel deck at y 7.6 bridging the drums. It has oxide channels, joists, columns with base plates and knee braces, and a yellow handrail with a toe board.
- Score: a lamp bar built in the slide (no kit score_lamps), scaled 1.32, rotation.y -0.22. Galvanised base plate with nuts, a cast plinth, a navy cast back frame with bolts, and four cast cup housings with hoods, lens and wire guards (rim, front ring, four bent wires, boss). Lit lenses are amber-warm white with glow sprites. A cable runs to a junction box. Code checks lit = FIG.score_right and lit + dark = FIG.score_of.
- "They didn't keep it": the level probe (galvanised rod, flange, turquoise head) leans against the left drum's wall. Beside it stands its empty stand with two open clamps. Its cable is unplugged and coiled on the grating, plug loose. The drum's probe nozzle is open, its blind flange off.
- Ground: a warm concrete pad (conc-pad) with only receding joints (horizontal ones were cut because they struck the src line), cracks, a coke stain film under the left drum and a short galvanised drain trench between the deck columns.
- No pickup (the critic called it a toy). No pink.
- Act: drill-stem spin 3.2, spray pulses, foam bob, and a slow pulse on the three lit lamp glows (they stay lit). Probe: ok, changed_share 0.0258.
- Renders: 1, recomposed (lamps tiny, trench struck src). 2, bigger lamps, coke cavities larger. 3, navy back frame so the lit lamps read, coke heap added, trench moved. 4, probe moved off the lamps. 5, probe leaned on the drum. 6, heap dropped, horizontal joints dropped. 7 and 8 were gate only: qa found a 0.5 px canvas edge through the site line (the deck's long shadow), so a feathered blur knock-out of the ground behind the site line went into develop. Final: qa WARN 0 fail 3 warn, value_register ok.
- qa warns (final): ROOM IN FRAME verdict, site line worst point 3.7 (box 5.0), dek worst point 4.4 (box 5.0).
Still weak:
- The lamp bar's navy back frame plus four lamps could still read as a panel or widget at 432 px. Tilting it more, or showing the housings' depth, is the next fix.
- The blur knock-out behind the site line shows as a faint frosted patch.
- The coke still reads somewhat as glittery violet gravel.
- The shadowed strip under the deck and the plain concrete below it are quiet, but still a little empty.

## Rework round 2 (fresh artist, 2026-12-31, after panel round 1, all three judges named 7 the weakest)
Findings (score-craft/reader/integrity, r3-slide-07): drums read as blurred orange silos with no cut edge, coke as purple glitter, the jet sprayed sideways, the lamps were a small plate about 1/10 of the width, a dark band under the platform, the dropped model not legible.
Rebuilt camera and layout (same concept 1, the planned pair):
- Drums: kit coke_drum cut, d 12 h 30, at x = +-12.3, each turned to face the lens (atan2(DX, 80) + 0.04). Whole from skirt to flange, sharp, no blur.
- Camera: fov 31.4, from [0,18,80], look [0,20,0] (nearly level, so the verticals stay true). Key: deck rig az -48 el 38, shadow size 84, target [0,14,0]. Studio w340 d320 h120, wall 0x3c8ae6, top 0x1838a6.
- Cut edge: three extruded layers (alu jacket 0.07, mineral wool to 0.25, bright steel to the wall 0.45 m) on both cut planes, full profile. Reads as a bright rim; the layers are only visible at full size.
- Inside wall: ring weld seams (no verticals), inner colour 0xc4643f rougher, a residue drip film above the coke in both drums (cut to 34 drips, it read as a barcode).
- Coke: MeshStandard roughness 0.96, metalness 0, a pore map and bump (UV per metre), vertex colours black violet, no glints, no clearcoat. Foam crown matte. Code checks the crown crosses LEVEL1 both ways.
- Level: a turquoise rod with steel caps strung across the left drum's opening at LEVEL1, plus the painted ring on the wall.
- Bore: in the right drum, a cylinder r 2.2 at zb = 0.38r - 0.9 drilled to y 9.4, opening into the section as a wet channel (cW lerp). The drill stem comes down from the flange; the head sits 3.4 m above the floor, two jets at 1.08 rad BELOW horizontal (code throws if they do not point down), spray sprites where they hit and a mist on the floor, chunks falling.
- Score: four separate cast lamp housings on trunnion yokes on a galv rail at the deck's front edge, S 2.85, RH 1.12. Code checks lit = FIG.score_right and lit + dark = FIG.score_of, and throws unless the bar spans 0.27 to 0.42 of the frame width (it spans about a third). A navy operator shelter on the deck behind them, so the lit lenses read against dark.
- Deck at y 11 on oxide columns, back X brace, a two flight yellow stair with a landing (it gives scale), a heap of cut coke on the pad under it (kept left of the site line, which it struck before).
- Type: hook top centre on the cobalt sweep above the drums (left 72, top 146, width 936, 2 lines, fit 60 to 92); dek in the column between the domes (left 392, width 296, 24 px, follow 30). A 2D cobalt deepening across the top 640 css and a soft one down the column, then CH.seat (hook/dek 0.3, furniture 0.22, site 0.45).
- No probe-on-the-deck prop this round (the r3 critic asked for it, the three judges did not). The dropped model is told by the dek and the dark fourth lamp.
- Act: drill spin 3.2, three spray pulses, falling chunks fn, foam bob, lamp glow pulses. Probe ok, changed_share 0.0266.
- Renders this round: 6. 1, new layout (hook hit kicker, cyan sweep, empty pale column). 2, cobalt studio, deck lowered, heap: site line struck by a shadow edge. 3, shelter behind lamps, level rod, wider bore: the column wash showed as a panel and the strike stayed. 4, wash softened, heap moved: qa pass. 5, stair, darker coke. 6, fewer drips, bigger spray and glow.
- Final: qa WARN 0 fail 3 warn (ROOM IN FRAME verdict, dek worst point 3.6 box 4.6, c21 c38 worst point 2.9 box 4.8). value_register ok (vivid 0.565, grey 0.070, near black 0.099).
Still weak:
- The orange back walls are still large plain areas. Seams and drips help, but a critic may call them flat.
- The jets read as two white blades, a little like a claw, more than as water.
- The cut edge layers are only legible at full size. At 432 px they show as one pale rim.
- Under the deck, the horizon glow is pale cream behind the stair.
Before the rework: out/2026-12-30/work/render-07/before-r2.png. Previous slide backed up at out/2026-12-30/work/slide-07.r1rework.bak.html.
