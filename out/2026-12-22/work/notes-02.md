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
