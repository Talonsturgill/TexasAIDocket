# Frame 02 notes (first draft artist)

## Concept (concepts file: runs/carousel/2026-12-29/briefs/slide-02.concepts.md, pick 1)
The brick on the kitchen table: kit `brick_laptop` on a pecan slab, low long lens, headphones hung over the lid's right
corner with the near cup in front of the screen, coiled cord draped over the palm rest and off across the table toward
the lens, iced tea jar back left. Chosen because the single object is a sentence of the copy (the brick) and the camera
(close, low, tabletop) differs from frame 1 (wide classroom) and frame 3 (macro on glass).

## Camera, light, type
- EYE 0.35 m above wood, FOV 24, from [0.1, 0.35, 1.6], CH.aim pins the brick's front foot to px [600, 1205].
- Key turned to az -64 el 17 via TXT.deckRig(..., { light }); spec.key.radius 2.5 (preset 12 is yard scale), shadowSize 1.3, normalBias 0.014.
- Room: TXT.studio (floor at y -0.76 under the table), wall 0xc8804e to top 0x3a2868, env 0.7, hemi 0.45.
- Type: hook top left one line (fit 74 to 92), dek follows, CH.seat a 0.44 fade 180. Checks throw if brick < H/3 or art rises into the dek.

## Kit calls / helpers
K.make brick_laptop (open 103, screen 0.48), recoloured clones of rr-abs / rr-abs-worn / rr-key; my own fat bottom shell
(LIFT 0.022) with parting line, worn corners, left ports, front latch, grille slots, masking tape. K.make headphones
(cord null) in a pivot on the lid top; lathe cup shells set DoubleSide (kit shells face inward, read as a donut from
outside). Own cord with CH.coil. Jar: lathe glass (transmission), tea, ice, lemon, an additive amber "caustic" plane.
Hidden (colorWrite false) leaf branch off left for dapple; the window occluder `win` is built but NOT added.

## Motion (probe ok, changed_share 0.0265)
reading bar steps down the screen lines (fn), headphones pivot swing (x, 0.035, 2.8 s), leaf branch fn, ice bob.

## Renders
1 fail (lid into dek). 2 first look: red flat wall, lavender table, toy laptop, donut cups. 3 fail (headphones into dek).
4 recolour, fat shell, hung headphones, jar. 5 wall to orange, glare sheen, dimmer screen. 6 cups DoubleSide (fixed donut),
seat up. 7 shader compile error (spec.key.blurSamples, removed). 8 key radius 2.5. 9 normalBias 0.003 -> 0.014: NO change.

## STILL WEAK (for the rework artist)
- **The sun never reaches the brick or the near table.** No cast shadow from brick, cord or jar; the left flank (normal
  facing the sun, dot ~0.9) renders in violet shade; the near table is mauve not pecan. Far table shows bright streaks
  (leaf dapple or softbox reflections). Not fixed by key radius or normalBias. Bisect next: remove the leaf `branch`,
  try CH.rig(TXT, R, W, 1.4, [0,0.1,0]) as the kit test did (distance 40, that test was sunlit), check if the
  surface pass or contact pass turns castShadow on the studio sweep. Once lit, the pecan, the worn corners and the hinge
  highlight should carry the frame.
- Wall is a flat orange field; wants the soft terracotta to plum gradient plus maybe a sun patch.
- Screen still reads close to a cream card; the hung cup helps.
- Jar is cropped at the left edge, the lemon reads as a flat orange disc.

## REWORK round (r2 artist), 2026-12-29
Findings: r1-slide-02.json (6.9: no world, purple table with no grain, flat orange void behind type, one cup hooked on the
screen, jar unclear), flow.json (no must_fix on 2), gates-r1.md (keep `const TXT = init(THREE);`, kept).

### THE MISSING SUN, SOLVED (measured with a headless key on/off diff, scratch in work/bis02/)
- Not a shadow: with the key's castShadow off the frame was identical; a raycast toward the sun hit nothing.
- Cause 1: `CH.woodMat` bumpScale 1.6 on the table. three's screen space bump at a grazing camera tipped the top away from
  a 17 degree sun. Now 0.035.
- Cause 2: three divides a lambert key by pi, so the preset key 4.4 at a raking angle on dark ABS and pecan added about
  0.17 linear, under the env and hemi. Key now `spec.key.i *= 2.6`, env 0.5, hemi 0.3, sun az -70 el 22 (was -64/17).
- Brick recoloured lighter so the sun reads (rr-abs 0x433a4e, worn 0x8c7a84).

### What changed
- Table now lit oiled pecan with violet contact shadows; amber caustic from the jar.
- Window occluder `win` (hidden, colorWrite false) now ADDED at x -1.2 with three slim 1.8 cm mullions only (z -1.161,
  -1.377, -1.62). A vertical mullion throws a VERTICAL bar on the upright back wall; any sill/head/transom throws a
  23 degree diagonal that qa reads as a strike through the headline (r4/r5 failed that way). Bars stay under one em
  wide, and the left bar sits clear of the type's start at x 82 (touching it joined into one run, qa fail on
  'screen readers.').
- Studio wall 0xb4623c with top 0xa4583c: the sweep's per vertex plum gradient kinked into horizontal edges under the
  stronger key. Seat fade 260.
- Headphones: band crosses the lid's top right corner on a diagonal (hp.rotation.y = -PI/2 - 0.72, pivot x 0.128), near
  cup over the screen, far cup past the lid's right edge, so they read as a pair.
- Jar moved back right (0.24, 0, -0.52), tea opaque amber, lemon left out (read as a glowing disc).
- Kitchen: teal shaker cabinet with wood top, brass pulls and a terracotta crock, right edge.
- Camera FOV 24.5, foot pinned [610, 1212].
- Leaf branch and its rig removed. Motion: reading bar fn, headphones swing, ice bob. Probe ok, changed_share 0.014.

### Renders: 7 (one failed on the dek check). Final gates: qa WARN 0 fails 22 warns (all "a drawn rule crosses ... COULD
NOT BE MEASURED" on hook/dek glyph rows plus ROOM IN FRAME verdict), value_register ok (vivid 0.73, grey 0.005).

### STILL WEAK
- The teal cabinet at the right edge reads as a crisp block, a toy. Next: make it a tall pantry edge running floor to above
  frame (no top, no crock), or cut it.
- The jar reads as a peach glass of juice; ice not visible. The screen is still close to a cream card.
- No depth of field: the background is as sharp as the brick.

## ROUND 3 rebuild (r3 artist), 2026-12-29
Findings: r2-slide-02.json (7.4): fix 1 pecan grain + rounded front edge + hard sun bar + wear; fix 2 lower eye/longer lens, cord clear of site line.
### What changed
- Camera set FIRST now (before the table): EYE 0.2, FOV 20, from [0.12, 0.2, 1.95], FOOT_PX [600, 1150]. `onPlane(sx, sy, h)` unprojects a frame pixel onto a level plane.
- Table front edge placed by pixel: ZF = onPlane(540, EDGE_Y 1302, 0).z; table 0.05 thick, radius 0.018, back edge still z -1.15.
- Pecan: own canvas map, grain painted along canvas y so it runs TOWARD THE LENS (converging). Grain along x streaked horizontally at the low eye and qa failed the site line on it. bumpMap off.
- Sun bar: hidden `pane-occluder` (colorWrite false) 0.1 m over the table, the band shape slid toward the real key light's direction (read from the scene's DirectionalLight; TXT.sunDir returns the DECK light -52/24, not this frame's -70/22). Band edges run along the sun's ground line so the brick stays in full sun. The bar (7 cm) and the band's near edge are placed by `yAt/dFor` so no edge lands in the footer row 1226 to 1274 (throws if one does). The near foreground is violet shade, one bright bar at about y 1190 to 1220, a sunlit strip at the front edge.
- Wear: transparent scuff decals (flank, front, pale-shell lip grime, palm rest at y 0.0518), fading to zero at edges (first try had blobs at the ends and read as a frosted pane). Polished keys (home row middle + front row, roughness 0.16, clearcoat 1, throws if under 4). Pale worn lid corners. Hinge nick (too small to see).
- Mullions slimmed 1.8 -> 1.1 cm: at FOV 20 the bar behind the dek grew past one em and qa read it as a strike through dek line 3.
- Cord: after the palm rest drop it follows pixel targets (790,1196) (690,1224) (600,1262) (540,EDGE_Y-6), then over the edge and down. Clear of both footer texts.
### Renders: 6 (1 qa fail: dek strike + site line streak; 1 render fail on my own footer check). Final qa WARN 0 fails 5 warns, value_register ok (vivid 0.756, grey 0.006). Motion probe ok, changed_share 0.0149.
### STILL WEAK
- Wear reads only at full size; at 432 px the brick is still fairly clean (palm rest is at grazing angle, invisible).
- The teal cabinet at right still a crisp block. The near coil reads as a smooth red hose.
- Front edge lip faint under the footWash.
