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
