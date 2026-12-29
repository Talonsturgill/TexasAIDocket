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
