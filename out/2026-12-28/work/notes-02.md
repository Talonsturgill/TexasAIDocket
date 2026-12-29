# notes-02, frame 2 "227 exit ramps, guarded two ways" (round 1 artist)

## Concept (concepts file: runs/carousel/2026-12-28/briefs/slide-02.concepts.md, pick 1)
Sign shop stacks. Two stacks of brushed aluminium 42 x 30 in blanks on pine block pallets in a teal painted block shop
with a butter band, navy kick, butter epoxy floor and an open roll up door of daylight at the right. The near stack holds
FIG.sign_ramps blanks and carries the deck's WRONG WAY face (wrong_way_sign with posts stripped, LEDs lit) propped on a
pine block; the far stack holds FIG.detector_ramps blanks, with a peeled blue PVC film on the top blank and the deck's
ramp_detector (height 0.4, cabinet off, footing removed) on a stub mount. One pitch (blank 5.6 mm + kraft slip 1.2 mm + 0.8 mm air).

## Camera and light
Perspective fov 27 from [1.25,1.55,5.5] to [0.2,1.02,-0.3]. Stack A yaw -0.45, B yaw -0.35. Key deckRig az 55 el 38
(lights the right faces, shades left). Spot from the door. TXT.interior (w 9.5, d 7.6) with floor recoloured, wall map/bump.

## Checks in code
FIG keys exact; sign+detector == ramps; instanced counts == FIG; stack height ratio == 110/117 within 1%;
detector bbox must clear the hook text range and the dek box (throws).

## Motion
fn 'led-border-flash' (LED colour + halo opacity, 1 s period) and swing 'detector-pan' (camera head, y, 0.28 rad, 4.6 s).
Probe: ok, changed_share 0.0049 (small; not flagged weak).

## Renders (6 of 6 used; failed renders for the detector clearance check did not count)
1 far too close, butter band through headline. 2 backed off: stacks grey violet, faces in shade, src struck.
3 key moved to az 32, kraft slips oversize: read as cream paper/cardboard, A and B merged. 4 three quarter yaw,
key az 55, floor painted: still paper. 5 kraft inset, alu brighter: reads as metal sheets; detector side on.
6 a few blanks set less square, detector turned to show the camera head.

## Gates (render 6)
qa pass, fails 0 warns 2 (canvas text 'WRONG' via fillText, the sign's own legend; ROOM IN FRAME verdict).
value_register ok: mid 0.725, grey mid 0.191, vivid 0.459, near black 0.025.

## Still weak (for a rework)
- The upper half is a plain blue painted wall holding the type: a critic will call it a flat field. Ideas: daylight
  spill or soft shadow pattern on the wall, a gentle gradient from the door, keep any hard edge out of the type band.
- The radar puck on the detector is cut by the right frame edge; the detector bbox check pins it right of the dek.
  Narrower dek or the detector on the stack's back right corner would free it.
- Stack faces are one tone each; at 432 px the sheets read as fine stripes, not individual blanks.
- Near stack bleeds off the left edge; its shaded left face is not seen.

## Repair round (2026-12-29, fresh artist) - findings r1-slide-02.json + flow.json + owner ruling
Ruling: both stacks at one distance from the lens; teal and butter wall; a daylight door throwing sun; worker optional, cropped only; no lime.
What changed (slide rewritten in one pass, same concept):
- PLACEMENT: both stack centres on the line square to the lens through LOOK, one each side (HALF 0.8), each turned TURN 0.36 off its own sightline. Code throws if the two lens distances differ by more than 5 mm, and if the 117 stack is not taller. Pitch raised to 10.8 mm (illustrative, same in both) so the stacks stand tall.
- CAMERA: fov 30 from [1.55, 2.85, 8.3] to [0.05, 1.56, 0]. Stacks fill the lower 55 percent; type top left on the teal wall.
- SHOP: TXT.interior w 3.64 d 7.6 h 4.7, teal 0x22c2b8 painted block above a butter wainscot (1.45 m, block bump) with navy cap and kick, on the back wall and the door wall. The room's own left wall (casts nothing) is removed and replaced by a door wall at x -1.82 with a 3.6 m roll up opening from z 0.3 forward, header, jamb, coil hood outside, plus a shadow-only roof so no sun crosses the back wall behind the type. The back wall keeps a small open roll up door on a bright yard.
- LIGHT: deckRig az -58 el 37 warm 0xffdfae x1.35 through the side door (sun on stacks and floor, B's right face and the far floor in shade), hemisphere bounce 0xe2fff8/0xffc27a 1.5, a pendant point light washing the upper wall.
- Blanks now metal 0xd2d5da metalness 0.95 (no longer read as paper); sign laid back on three pine timbers on the 110 stack, wholly in frame; red roll removed; no worker (optional, skipped).
- Dek width 540 so the detector clears it (detector clearance check kept).
- Motion: LED border flash 1 s, detector head swing amp 0.5 period 4.4. Probe ok, changed_share 0.0025.
Renders this round: 6 counted (r1 struck headline by wall shadow, r4/r5 strike from the side door jamb behind the dek), 2 failed renders not counted.
Gates final: qa WARN fails 0 warns 2 (canvas 'WRONG' fillText, the sign's own legend; ROOM IN FRAME verdict). value_register ok: mid 0.658 grey mid 0.131 vivid 0.554 near black 0.047.
Still weak: the side door itself is off frame, so the sun reads as warm light with a shadow edge on the 117 stack, not as a crisp door shaped patch; the upper teal wall under the type is still a fairly plain field; the motion is small (LED flash + pan). Height difference (7 blanks) is real but subtle at 432 px.

## Round 3 rebuild (2026-12-29, final artist): room and metal rebuilt, stacks kept
Kept: both stacks (FIG.sign_ramps, FIG.detector_ramps, one PITCH, equal lens distance, every check), the WRONG WAY face on A, the detector on B, DOM words.
- CAMERA: fov 40 (50 mm equivalent on the tall frame), LEVEL (CAM y = LOOK y = 1.45), so stack sides stay vertical. CAM [-1.05,1.45,6.0] LOOK [0.5,1.45,-0.3], aimed into the back right corner. TURN 0.7.
- ROOM: TXT.interior kept for the floor (recoloured 0xf0cfa6) and room light, its walls cleared. New walls that CAST: back wall z -2.6, right wall x 1.95 with door opening z -1.25..3.5, header above 3.4, left wall, front wall behind lens, roof. Painted block faces (canvas map + bump anchored to world metres, 0.2 m courses, running bond, teal over butter wainscot at 1.25, scuffs), navy scuffed kick rail at 0.42 m and navy cove base. Cyan edge slab and navy box frame gone.
- ROLL UP DOOR: blue ribbed steel slat curtain (instanced slats + ribs), rolled two thirds up (bar at DH*2/3), galv bottom bar, rubber astragal, pull rope, galv guides, a hood with stiffener ribs, end plates and axle bosses. Yard beyond: sunlit concrete apron with joints, turf, live oak band, sky gradient backdrop.
- Rack of coloured blank sheets (no lettering) against the back wall between the stacks.
- LIGHT: deckRig key set by hand to az ~38 (toward light (0.62,0.78)), el 14, warm 0xffc57c x1.9, rim/fill x0.35, ambient x0.3, env 0.4, hemisphere 0xa9c6ff/0x2c2f96 0.5, warm floor bounce, wall pendant. Sun enters only by the door: stacks lit, long shadows on floor and butter wall, a shadow edge across the near floor.
- METAL: MeshPhysical brushed alu 0xe6ebf4 metalness 0.4 roughness 0.32 aniso 0.9, warm specularColor; 16 percent of blanks tinted blue (film), offsets larger. Kraft slips removed (pitch unchanged).
- MOTION: roll up door curtain travels down 0.55 m and back over 4.4 s (sun slab moves with it), detector head swing amp 0.85, LED border flash. Probe ok, changed_share 0.1028.
- Hook fit max 92 (2 lines, clear of the door guide), dek width 505 (detector clearance check).
Renders: 7 counted (render 6 struck the hook with a mortar line under a moved pendant: reverted in render 7), 4 failed/diagnostic not counted.
Gates final: qa WARN fails 0 warns 2 ('WRONG' fillText, ROOM IN FRAME). value_register ok: mid 0.543 grey mid 0.090 vivid 0.549 near black 0.047.
Still weak: the stacks' shaded left faces are only slightly bluer than the lit fronts, so the sheets still read pale, close to paper, at 432 px; the floor sun slab is soft rather than a crisp door shaped rectangle; the hood at top right is heavy.
