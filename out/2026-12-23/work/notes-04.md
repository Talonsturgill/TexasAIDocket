# Slide 04 notes (BY HAND), artist round 1

Concept (concepts file #1): lit pathology lab, pathologist at the chassis microscope turned three quarters away, hands on the
focus knobs, a modelled chrome tally counter large in the foreground on the bench. Chosen because the counter + bowed head at
the eyepieces reads "counting cells by hand" in one look; differs from frame 3 (plan relief) and 5 (studio sweep, standing person).

Kit/chassis: CH.boot/CH.stage, TXT.interior (cerulean room, window left), CH.rigSpec + deckRig with own key, chassis
microscope (slide on stage, knobs found by geometry radius 0.022), glass_slide, slide_box, kit person CH.PERSON sit_read with
hands on the focus knobs (attach.eye solved onto the eyepieces, throws if > 1 cm off), custom lab stool to attach.seat,
custom tally counter (lathe chrome body, bezel, four blank drums, plunger, knurled reset, finger ring foot). FIG is {} and checked.
Acting: plunger stroke at 2.2 clicks/s, drums step per click (units, tens...), stage slide walked field to field, focus knobs swing.

## Render 1
Camera in front of the bench, far too close: she filled the frame, the bench top cut her at the waist, the counter fell out of
frame left, and everything read one deep blue (indigo cabinets + wall). qa: dek struck by the room's wall edge, contrast 4.4.
Fix: L-shaped bench, camera low over the return bench behind her left shoulder, counter placed by screen position on the
return, scope moved to the front edge, teal cabinets and lighter wall, type moved upper left.

## Render 2
L bench (A along back wall, B the return under the window toward the camera); camera low over B; counter solved onto B by
screen position (raycast, throws if off bench). Counter visible but chrome read black; she was seen almost straight from
behind and hid the microscope; bottles hit the dek.
## Render 3-4
Scope and person yawed 0.45 rad toward the window so the camera sits about 58 deg off her back: scope head, eyepieces and arm
read beside her. Camera to 1.13 m, wall lightened to 0xd3e5fb (renders a vivid periwinkle), bottles moved left, counter chrome
roughened with stronger env so it reads metal; drums lightly emissive white. qa WARN only (c5 contrast 3.7 furniture,
top-loaded density warn). Weak: the kit shirt collar/hair curtain tears at her nape; counter still modest in size.

## Render 5-6 (final, six renders spent)
headPitch 0.45 (collar tear persists), counter moved closer (screen 0.30, 0.89), counter chrome satin (roughness 0.42,
env 3.8) so it reads metal, room walls set txSurface 'paint' so the wall is a smooth periwinkle rather than plaster mottle.
qa WARN fails=0 warns=3: ROOM IN FRAME verdict; worst-point contrast 4.4 on 'texasaidocket.com'; 3.7 on 'c5' (furniture over
the blown white bench B top at bottom left). value_register ok (mid 0.471, grey 0.028, vivid 0.729, near black 0.059).
Self score 7.0.
Still weak, for a rework:
- the kit shirt collar and long hair curtain tear at her nape (jagged white collar + black strands): the place the eye lands.
  Options: a camera a little more side-on and lower so the shoulder hides the nape, or a lab coat collar built over it.
- the tally counter is true scale and still modest (about 13% of frame width); "large in the foreground" wants it closer
  (camera 0.23 m above bench B; push COUNTER_AT lower or lower the camera further).
- the microscope is half hidden by her (only the arm, head and eyepieces read); the slide box is a plain blue block at this size.
- bottom left furniture (c5) sits on the white bench top: contrast 3.7; seat it harder or darken that corner with the light.
- the frame is blue on blue; a warm accent object (not gold) or a warmer floor would separate planes.
Type: upper left, hook 3 lines at left 80/top 160/width 560, dek 26 px under it, seated with CH.seat.
Acting: counter-plunger (fn), counter-drum-0..3 (fn, step per click), stage-fields (fn), focus-knob-0/1 (swing).

## Motion plate
First strict run (06:12) was killed at the 30 min background limit with the GPU shared by nine artists (mp4 left at 48 bytes,
plate png written). A second run is still going into out/2026-12-23/work/render-04/plate.log. The coordinator stopped
re-runs: plates are re-run one at a time in Phase 19b. Strict verdict NOT measured yet. Rigged: counter-plunger,
counter-drum-0..3 (step per click), stage-fields, focus-knob-0/1 (swing), 7 actors.
Second strict plate run ended with exit 144 (stopped, likely signal) before a verdict; not re-run per coordinator.
