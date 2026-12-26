# Slide 08 notes (artist, first build)

## Concept
Concept 1 of `runs/carousel/2026-12-25/briefs/slide-08.concepts.md`: a rural hospital ambulance bay at mid afternoon. A Type I
ambulance is backed in with both rear doors open. A paramedic (cap, hi-vis vest) and a clinic nurse (CH.CLINICIAN, hat none)
stand at the tailgate with their backs three quarters to the camera, and she shows him a phone whose screen is the accent.
The hospital is the kit's `hospital` at scale 0.8, clipped at its podium top (localClippingEnabled, plane at 10.15 x scale),
turned 1.05 rad off the camera so its side wall recedes from the left edge. Its porte cochere stands behind the cab at the
right edge. Picked because only this beat puts all three named providers at one curb, doing what the dek asks (sharing).

## Camera and light
- Local frame: the ambulance rear at x 0, box along +x, camera side +z. The whole set is yawed (YAW) so the chassis key
  (az -50 el 36) falls from behind the camera's left shoulder onto the box side.
- Camera local [-9.8, 1.5, 6.4], fov 30, aim [0.6, 1.1, 0.2] put on screen (430, 950) with CH.aim. Horizon near y 864.
- Sky: v2win deepened for this frame (zenith 0x0a52b4, horizon 0x5cc0ee, haze 0x8cd4f2), fog 0.0011.
- Ground: TXT.ground dirt in red clay 0xb35e3c, grass scatter, a 17 x 7.4 m concrete apron (conc-pad, warm 0xe2cfb2) with
  joints and bay lines.

## Built in the slide
The ambulance is built in the slide (no kit ambulance): rounded panels, aluminium corner posts and roof rails (K.bar),
reflective red band and amber pinstripe proud of the skin, compartment seams and chrome handles, side windows, scene light,
warning heads (warnA / warnB), header backup flood, crown light bar, an interior (cot with mattress and sheet, squad bench,
cabinets, ceiling LED panels, warm point light), a diamond tread rear step on a rubber bumper (canvas bump map), sill plate,
chassis rails, tank, exhaust, mud flaps, lathed dual rear tyres with tread bump, dished rims, hubs and lugs, rear doors on
external hinges (near 1.78 rad, far -1.7 rad). The cab is K.make('pickup') clipped at the box's front wall.

## Figures and checks
FIG {"stakeholders": 3}. Throws if the three pills differ from FIG.stakeholders or their text from the copy, if the ambulance
box spans under half the frame width, or if either person is under a quarter of the frame height.
Pills are `.lab.plain` (inline navy background 0.8, 28 px), never the accent: Rural hospital on the hospital wall, Rural health
clinic over the nurse, EMS provider on the box.

## Motion (TXT.act)
warn-a / warn-b alternate flashes (0.45 s), near door swing amp 0.06 period 3.4, far door swing amp 0.035, phone glow and
screen breathe (2.2 s). develop() holds drawImage, furniture seats, hook+dek seat (0.42, fade 220), dek seat 0.3, footWash.

## Renders
1. Hospital off frame, nurse in hard hat, grey 0.335 / vivid 0.043 refused, dek struck by ambulance roof.
2. Deeper sky, clay ground, smaller apron, people backs to camera, hospital faced to camera: vivid 0.124 refused, hook contrast.
3. Hospital to 118 m, near door to 100 deg, cap on paramedic: value_register pass, labels out of safe zone.
4. Hospital placed through the camera at scale 0.62 (clip forgot scale, tower stub showed), people swapped so the phone faces in.
5. Hospital 88 m, clip scaled, solid navy pills: qa WARN, value_register pass, but hospital hidden behind the ambulance.
6. (failed render, label offscreen) then hospital turned to recede from the left, pill moved to its wall. qa WARN 0 fails
   3 warns, value_register pass. Final.

## Still weak
- The near rear door reads as a flat white panel beside the opening; its window and band are small at 432 px.
- The phone's accent hardly reads: the screen faces the paramedic and the glow is lost against her sleeve.
- The hospital's lobby glass box shows as a dark block behind the ambulance roof under the dek.
- Kit people are small and turned away (charge 2 met) but still a little stiff.
Next fix: open the near door to about 120 deg so its outer skin and window face the camera, raise the phone to her shoulder,
and hide or lighten the lobby block.

## Repair round r1 (critique out/2026-12-25/critiques/r1-slide-08.json, 6.0)
Renders 8 to 10 in work/render-08. One pass on the critic's two fixes plus the contrast warns:
- Ambulance: rear crown light bar the camera sees (aluminium base on feet, red heads, white flood heads, white blinks in the film),
  chrome grab rails on both rear pillars, rear doors framed in extruded aluminium edges with three chrome hinge knuckles and
  strap leaves plus a check strap, near door at 1.62 rad, deeper diamond plate step, clay road dust (gradient plus soft rain
  streaks, seeded CH.rng 81, no Math.random) along both sills and the rear sill.
- Hospital: kit podium clipped to one storey (5.66 x scale) so it stays low out of the type's sky; a built emergency entry canopy
  (precast fascia with aluminium coping, soffit, downlights, round columns) runs along the ambulance's far side
  (local x -7.0 to 3.4, z -6.4 to -1.5, underside 3.45 m). Canopy toward the camera side was tried (render 8) and filled the top left.
- Labels seated on subjects: Rural hospital on the canopy fascia, Rural health clinic over the nurse, EMS provider over the
  paramedic; pills 24 px, clamped inside 84 px.
- People turned a quarter toward each other and a quarter away from the lens (nurse ry 1.12, medic ry -2.95).
- Contrast: furniture seat a 0.58, hook+dek seat 0.48, dek seat 0.45. Render 10 qa WARN fails 0 warns 1 (SKY IN FRAME verdict
  only), both contrast warns cleared, value_register pass (grey 0.106, vivid 0.244, near black 0.034).
Still weak: kit people still read a little stiff; the near rear door still a large white panel; the clinic pill sits a step
above the nurse's head rather than on her.
- Motion plate re-run (strict) was killed twice at the background time limit while other frames' plates ran; not re-measured this round. The earlier plate.log stands; the rig only gained a rear light bar blink.
