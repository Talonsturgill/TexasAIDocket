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

## Round 2 (rework, fresh artist)
Findings addressed: r1-slide-04 (counting not in the picture, mannequin from behind, flat room, plain counter, bare bench),
flow.json must_fix accent (gold-ringed intermediate-to-large cell on a screen), craft (hair/collar clipping, featureless
foreground slab, counter at a fifth of frame width, flat mid-blue field, no light event).
Recomposed as the critic asked: over her LEFT shoulder at the bench (CAM [-0.7, 1.4, 0.35], FOV 42, CH.aim puts the counter
at 0.56W, 0.69H). Her left index (kit person, handShape ['press','grip'], handDetail 'near') presses the plunger of the
tally counter (scaled 1.3, about 64 mm, knurled rim of 90 ribs, dial window with four blank drums, finger ring foot) beside
the microscope stage; her right hand stays on the right focus knob. Her head is out of frame (no face, no hair/collar
tear); the scope's eyepieces sit at the right edge. Single bench along the back wall, violet epoxy top 0x7468ea, teal
cabinets, a low instrument shelf (epoxy board on teal posts) carrying an 11 in kit `monitor` whose screen material is
replaced with CH.cellField (n 18, large 5, boxes false) plus ONE dusk gold ring (CH.ACCENT) on the most central large
cell: the accent's one meaning. Slide box, loose slides, a pen, reagent bottles. Room walls 0x7c8ff0, castShadow off.
Key az -72 el 22, warm 0xffd2a0 x1.6 (a raking warm stripe across the bench is the light event).
Press check: the solver lands the tip ~3 cm under its point at this reach, so the code aims 28 mm above the cap and throws
if the measured fingertip is more than 12 mm from the plunger crown. FIG is {} and checked.
Type: middle left now (hook left 80 top 500 width 450, dek width 430), the monitor above it; was top left. No copy string
changed (kicker, headline, dek, counter, c5 all verbatim), so copy.json needs no sync.
Acting: counter-plunger, counter-drum-0..3, stage-fields, display-field-walk (screen texture steps field to field and dips
on each move), focus-knob-0/1. Motion plate NOT run (round rule).
Renders (6 counted): 1 camera inside her back, finger pointing up (press solver degenerate when forearm points down);
2 mirrored to left shoulder, head too big, monitor behind type; 3 closer, gold under headline, wall shadows black;
4 shelf monitor, type middle left, kicker over monitor; 5 smaller monitor, brighter bench, counter x1.3; 6 counter face
turned clear of the hand, view shifted to drop a hair sliver.
Gates final: qa WARN fails=0 warns=3 (ROOM IN FRAME verdict and two others not printed in the tail); value_register ok
(mid 0.413, grey 0.013, vivid 0.669, near black 0.142).
Still weak: the kit hand is a smooth mitten at this range (fingers merged); the white microscope is a large plastic block
on the right third; the lower bench under the dek is a dark band with soft shadow smears. Self score 7.3.

## Round 3 (rebuild, concept 2: the counter alone, at macro; fresh artist)
Findings answered: r2 (box-built microscope beside the hero, mitten hand, type over hardware, near-black navy pool on the near
bench), flow.json accent (frame 4 had no gold; layout_check wants dusk gold at 0.2% of the thumb with its one meaning).
Picture: low macro camera just above a deep violet epoxy bench (CAM [0.04, BENCH+0.095, 0.42], FOV 34, CH.aim puts the counter
at 0.72W, 0.60H). The round-2 lathe tally counter (knurled rim, dial window, four blank drums, mushroom plunger, reset knob,
finger ring, now two face screws), x1.15, leaning back 0.12 rad on its ring, set on the bench by Box3 (throws if it floats).
Behind it the kit `monitor` 11 in shows CH.cellField (n 13, large 5, boxes false) with a thick gold ring (lineWidth r*0.5,
radius r*1.55) on EVERY intermediate-to-large cell; code throws if rings != large cells. Screen is MeshBasicMaterial,
toneMapped false; ring hex is CH.ACCENT x0.9 per channel because the grade lifted the plain accent to #FAA377 (render 2).
Measured: accent_coverage 0.0070 (floor 0.002), nearest #EB9671 at Lab 9.05 (tolerance 12). Two chassis glass slides lie
right-front of the counter. No person, no microscope in frame (both were the standing-charge defects). Room: TXT.interior with
ceiling, walls receive no shadow (crude wall shadows gone). Key az -62 el 38 warm 0xffd6a8 x1.5.
DEFECT FOUND (machine queue candidate): at this grazing bench-top camera TXT.contact marks (holder and monitor) spread into a
full-width near-black band across the bench top and a qa "text struck by a drawn rule" on the hook. Four diagnostic renders in
out/2026-12-23/tmp/diag proved it was neither the shadows, the seat, nor reflection; it left only with the marks. Frame now
uses no TXT.contact and no TXT.weather; blob() draws soft radial contacts (counter, monitor, bottles).
Type: bottom left over the deep violet bench, hook left 80 top 740 width 520 (3 lines), dek width 520 under it, CH.seat a 0.32.
Copy unchanged: kicker, headline, dek, counter, c5 verbatim. copy.json needs no sync. FIG {} checked.
Acting (t = 0 rest): counter-plunger (fn, 2.2 clicks/s), counter-drum-0..3 (step per click), display-count (the first ringed
cell's ring dims on each click, the field walks), reset-knob (fn rock). Motion plate NOT run (round rule).
Renders 8 (over the six cap because three were spent finding the band): 1 too close, monitor cropped, dark pool;
2 lower camera, gold present; 3 deep bench, calibrated gold; 4 matte, ceiling, wall shadows off, band still; 5 custom blobs;
6 marks and weather off, band gone, dek contrast 2.6 on lit bench; 7 deeper bench, contrast ok; 8 slides moved in front, box off.
Gates final: qa WARN fails=0 warns=1 (ROOM IN FRAME verdict only); value_register ok (mid 0.779, grey 0.019, vivid 0.822,
near black 0.026).
Self score 7.2. Still weak: the screen field is a flat 2D painting with thick rings that a stranger may read as an icon/UI
graphic; there is no macro depth of field, so the monitor is as sharp as the counter; the glass slides at bottom right read as
white cards cut by the edge; the upper right wall is empty.
