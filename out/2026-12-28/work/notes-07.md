# Notes, slide 07 (round 1 artist)

## Concept
Concept 1 of `runs/carousel/2026-12-28/briefs/slide-07.concepts.md`: over the camera's shoulder. High on the detector pole,
the close-up white camera head owns the lower right; the same sweeper as frame 1 rolls up the navy ramp toward it with
no lime ring. No accent anywhere (the absence is the beat).

## Build
- World: TXT.sky with a copy of the deck world (clouds 0.2), `exit_ramp` {flow:-1, length:110, arrows:false} (arrows off: the
  near arrow struck the dek), a far mown field plane at y -1.7, five live oaks far off.
- Key: deckRig az -62, el 24 (lower than the spine's 34 for long shadows), plus a weak CH.flood (i 4) on the key bearing at the head.
- `ramp_detector` {height 4.6, tilt 0.30} on the right shoulder at x 3.45, rotated PI so it looks down the ramp (-z). Its shared
  camera head and the flat radar puck are hidden (the puck read as a white card at this range). A close-up head is built
  in the slide at the radar's crossarm spot (local x +0.3): rounded housing, 5 mm arc sunshield on two rails with screws,
  navy bezel + glass window, alloy seam band, rear cap with four fins, cable gland, cool white status lamp (never lime),
  ball-joint knuckle mount, rubber drip-loop cable. Yaw 0.6 toward the lane, so the frame sees its flank.
- Camera: solved, not searched. CH.aim keeps the sweeper at (560, 500); the eye stands HEAD_D 1.5 m from the head along
  the ray through HEAD_PX (885, 1045); 4 passes; throws if the head lands more than 25 px off plan.
- Type: bottom left over the near asphalt, hook fitted 74 to 92 px in 2 lines, dek 29 px at 540 wide, block bottom pinned at
  y 1212. CH.seat on hook+dek (0.58) and dek (0.4), stronger seats on .tx-site (it sits over the ball mount) and .src.
- FIG is {} and the code throws if it is not.
- Act: two gutter brooms spin (4.5 rad/s), sweeper drives +z 0.7 m/s along the grade, beacons pulse, camera head swings
  0.035 rad on y (period 9.5), status lamp blinks. Probe: ok, changed_share 0.098.

## Renders
1. Radar puck and a grackle filled the foreground, sweeper too near. 2. Radar hidden, grackle dropped, sweeper back to z -19;
pole cap appeared under the dek and the head was off frame right. 3. Head moved to the road side of the arm; head cut at the
right edge. 4. Head huge, seen from the rear (fins read as bars). 5. Camera solved from HEAD_PX; still rear view. 6. Yaw 0.78
gave a flank but the nose sat under the hook. 7. Yaw 0.6, D 1.5: good; site line struck by the head underside.
8. Head raised 40 px; still struck (ball mount). 9. Stronger site seat: qa WARN 0 fails 3 warns, value_register ok.
Render 7 onward went over the six-render rule only to clear a qa refusal.

## Still weak
- The head's lens is hidden (we see its flank and rear cap), so it reads as "a camera housing" mostly by the sunshield;
  its white top runs hot under the key. A critic may call it a toaster or mailbox. A next pass could yaw it about 0.8 and narrow the dek,
  or put a little front bezel in view.
- Live oaks still dark; the far ramp is empty.
- qa warns: kicker over busy tree (edge density 0.08), counter worst-point contrast 3.4.
