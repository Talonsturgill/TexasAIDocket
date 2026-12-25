# Notes, slide 02, THE ROLE MODELS (2026-12-22)

Concept 1, THE EYE LINE (see runs/carousel/2026-12-22/briefs/slide-02.concepts.md): four men of one height in echelon on the
people sweep, three quarters AWAY from the camera (panel charge 2: no kit face at face scale), camera at their eye height
(1.72 m) so all four crowns sit on the horizon. Two far walkers (1.88 m man, 1.62 m woman, warm shirts) break the line at left.

- Camera: fov 30, from [0, 1.72, 5.5], CH.aim puts the patient's crown at (492, 512). Key az 38 el 33 (right, behind camera),
  violet hemisphere fill 0.85. Studio w 22 d 18 h 8 radius 1.8.
- Cast: CH.PATIENT + CH.roleModel(0..2), pose hands_on_hips, yaw pi + 0.52, step [0.45, -0.6] (0.75 m). TXT.contact opacity 0.3.
- Type: top band, hook 2 lines at left 80 top 136, dek 3 lines under it. Pills at 24 px: plain for the patient by his feet,
  bluebonnet for the role models under their feet.
- Checks that throw: FIG empty, step 0.75 m, heights within 25 mm, crowns within 14 px, walkers off the line, men >= 0.5 of frame.
- Acting: patient turns (yaw) to look down the line; each role model shifts weight (yaw, lean); walkers walk off.

Renders
1. First build. qa pass with warns (pills 22 px, type at 72 px margin). Contact shadows merged into a dark strip, casts read coral.
2. Pills to 24 px, margins to 80, contact opacity 0.3, stronger violet fill, role model pill moved off the feet.
3. Hook width 930 to 920 so the type clears the 80 px safe margin. qa pass (fails 0, warns 1: the "ROOM IN FRAME" verdict line,
   not a defect), value_register pass (grey mid 0.006, vivid 0.722, near black 0.001). Stopped here.

Motion plate (strict): ok, 285 frames, acting_share 0.809, acting_shot_share 1.0. The first plate run stalled when the kernel
killed its browser for memory (nine artists rendering at once); I stopped that one job of mine and ran it again.

Self score 7.8. Still weak, for a rework artist:
- The sweep floor is plain apricot; the coral casts carry it but there is no surface detail where the feet land.
- The role models' kit shirts are short sleeved and the patient's long sleeved (chassis cast), and the hair differs by seed,
  so the likeness rests on height, build, stance and the level line of heads.
- Neighbouring hips and elbows overlap closely (RM1's hand against RM2's back); read as overlap, could read as touching.
- The far man's brown boots are a kit seed detail. Casts lean coral pink rather than violet.
- Type owns the top third (top band as pitched).

## Round 1 rework (fresh artist, 2026-12-25)

Findings met in one pass, same concept (THE EYE LINE), same type place, copy untouched.

- Four copied backs, collar tags (slide critic): the cast now faces the camera three quarters (YAW 0.52, was pi + 0.52), into
  the key, so fronts, bellies and jaw lines carry the likeness and the collar tag on the back of the neck is out of view.
  The camera stays at eye height 1.72 m, not the pitched 0.95 m: with the line stepping back in depth, only a camera at head
  height puts four crowns on one level line, and the slide's own check throws at 14 px. Nearest figure is about 0.51 of the
  frame height (acceptance wants the men to own at least half, the critic wanted each near half), heads about 95 px at 1080.
  Role models already differ by seed in hair, skin tone and shoe (loafers, white trainers), patient long sleeved, they short.
- Shirt hue (flow critic, spine break): holdShirt() finds each man's shirt cloth by its chassis colour and sets a held albedo
  (HOLD.rust 0x6c4638, HOLD.blue 0x2e4b7a). Measured on the render: role model shirts lit (79, 92, 170) against the pill
  #4E5FA8 (78, 95, 168); patient lit (208, 86, 64), rust. The violet hemisphere fill (0x7a6cf5 at 0.85) that pushed them
  lavender is now a plum fill 0xa884d6 at 0.38. The grade is untouched.
- Blue band behind the type: the studio's upper wall is now warm (wall 0xc0687a rising to top 0x4f2a72, h 5.2 so the plum
  arrives inside the frame). No blue anywhere but the three shirts and the role model pill.
- Smudged seats: one wide seat over kicker, counter, hook and dek (a 0.34, fade 300) plus a soft dek seat (a 0.34, fade 180).
  Footer: no per element blobs, a full width footWash (a 0.74, height 300) and one very wide seat (a 0.22, fade 260).
- Elbows: from the front the forearms read clear of the torso. The pose itself is the kit's, not changed.
- Walkers' yaw mirrored so they still walk off left and away. Patient's turn in the acting reversed to turn down the line.

Renders this round (attempts 4 to 7 in the render dir)
4. Front three quarter, apricot wall h 8: qa REFUSED on contrast (hook 3.3, dek 3.1, kicker 2.7, site 3.0); shirts still
   lavender and salmon, lighter pocket and hem patches because only one shirt material was held.
5. Explicit held albedos on every shirt coloured material, deeper wall, stronger footWash. qa pass. Blue too cobalt (40, 96, 168).
6. Blue albedo 0x2e4b7a, wall warmer. Blue matches the pill. qa warn: dek worst point 4.4.
7. Dek seat 0.24 to 0.34. qa pass, fails 0, warns 1 (ROOM IN FRAME verdict line only). value_register pass
   (grey mid 0.002, vivid 0.813, near black 0.002).

Self score 8.0. Still weak
- Kit faces at about 95 px: block beards on the patient and the first role model, cartoon eyes. They are front lit and small,
  but a critic can still say mannequin. Cure would be the kit, not this slide.
- The upper wall reads hot magenta to plum more than apricot; a calmer rose would need a stronger seat to hold the dek at 4.5.
- Casts are coral on the apricot floor, not plum. The patient's shoes sit in the top of the foot wash.

Motion plate (strict), rework round: NOT MEASURED. The one allowed run was started after render 7 and was stopped at 10
minutes by the background time limit I set on the command (under the 12 minutes allowed), before it printed a verdict.
Several other artists' plates were rendering at the same time. It was not retried. `work/render-02/plate/slide-02-plate.mp4`
is the partial file that run left and `slide-02-plate.png` is from the first artist's run, so neither describes this slide.
The rig is the first artist's (patient turns, three role models shift weight, two walkers walk off; it measured acting_share
0.809 before), with the patient's turn reversed for the new facing, and t = 0 is the scored still.

## Rebuild round (fresh artist, 2026-12-25): concept 3, FOUR CASTS

The Pick (THE EYE LINE) scored under 8 twice, so this is a new slide at the same path. Built concept 3, not concept 2
(the coat rail reads as laundry and the kit has no shirt on a hanger). Copy, labels, claim ids untouched. FIG is empty.

The picture: a clinic corridor wall in low window light. Four men of one height, build and stance stand in a line with
their backs to the camera, the patient in rust nearest (bottom left, cropped at the hips) and three role models in
bluebonnet beyond him, and the low key throws the same shadow on the plaster four times. An unseen window head shades
the upper wall, and the type sits in that shade, so the seat is light (a 0.3, fade 320) and has no findable edge.

- Camera: parallel (CH.ortho, SPAN 3.75 m), az -45 el 32, D 30, settled so the far man's feet land at (836, 1196).
- Key: TXT.deckRig light az -34 el 9 (low sun from behind the camera's left, on the backs the camera sees). Shadow box 22 m,
  map 4096. Fill: HemisphereLight 0x5040ff / 0x8a5ad8 at 0.68, studio env 0.3 hemi 0.14, so casts and shade are plum crimson.
- World: TXT.studio (large, hidden, for the environment) plus the slide's own corridor: plaster wall 0xe58a5c (z = 0),
  terrazzo floor (CH.canvasTex chips), cherry baseboard, cherry handrail on brass brackets at 0.92 m.
- Window head: a 80 x 14 m box at z 4.5 with colorWrite false, casting only. Y_EDGE 1.74 m is where its shade starts on the wall.
- Cast: CH.PATIENT + CH.roleModel(0..2), pose stand (hands_on_hips gave lumped sleeves and casts that merged), 0.85 m apart,
  1.6 m off the wall, yaw pi + key az so each faces along the light. holdShirt albedos rust 0x9a5538, blue 0x2e4b7a.
  TXT.contact opacity 0.16.
- Type: top left in the shade, hook 2 lines at left 80 top 136 width 920, dek width 700 (4 lines). Pills two lines each:
  plain over the patient's cast at left, bluebonnet at right 80 over the last role model's cast.
- Checks that throw: FIG empty, cast count against CH.ROLE_SEEDS, heights within 25 mm, the four cast crowns one height on
  the wall and one step apart, casts under the shade line and inside the frame, men and casts own at least half the frame
  height, every corner ray lands on wall or floor, hook and dek stay above the shade line.
- Acting (rigged, plate NOT run, as instructed): patient turns, three role models shift weight (their casts move with them),
  the key dims and returns as a cloud passes. t = 0 is the still.

Renders this round (attempts 8 to 11 in the render dir)
8. Failed in the slide's own check (dek below the shade line). Lowered Y_EDGE, moved the anchor.
9. First picture. qa REFUSED on contrast (hook 3.1, dek 2.8): fill too strong, casts pale coral, akimbo casts merged into a
   chain, three line pills, a white baseboard stripe.
10. Pose stand, STEP 0.85, SPAN 3.75, fill cut, window head nearer (crisper edge), two line pills. qa REFUSED (site 4.0,
    dek 4.4, src 3.5, pill at 64 px margin). Casts and shade red, not violet.
11. Violet fill, terrazzo chips, cherry baseboard, footWash 0.74, pills at the 80 px margin. qa pass.
12. Rust albedo up so the patient reads rust orange, fill a step bluer. qa pass, fails 0, warns 3 (ROOM IN FRAME verdict
    line, and two "drawn rule crosses the glyph band of 'The example patient', could not be measured": the cast's edge
    under the pill, judged by eye as clear). value_register pass (grey mid 0.002, vivid 0.929, near black 0.002).

Self score 8.3. Still weak
- The kit men from behind stand stiff, arms held a little off the body, and the far man's forearms go saturated orange in
  the key. A small dark slot under each collar (the kit's back neck seam) shows at full size.
- The patient is the most cropped figure (hips up, bottom left) and the claim ids run across his lower back in the foot wash.
- Shade and casts are plum crimson rather than violet, because the wall is apricot. The upper 40 percent is type on shade.
- The patient pill labels his cast, not his body. Lower halves of the casts are hidden behind the men.
