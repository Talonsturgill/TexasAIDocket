# Notes, slide 01 (cover, THE DARK LENS)

Concept (concepts file no. 1): a low gutter level view at a four lane Round Rock arterial at dusk; the one Falcon
(kit plate_reader via CH.POLE) stands whole in the parkway, lens and IR ring set to CH.accentMat() and turned toward the
reader, a CH.lampGlow in the accent on the lens. Silver blue sedan (CH.CAR, metallic) oncoming in the far lanes with
cool LED headlamp glows. Limestone ranch houses, live oaks, a cedar elm, one cool LED streetlight far down the parkway.
Why: puts the reader where the Monday drive past happened, looked at by the lens the chief switched off; frame 2 is a
raked plan from 7 m up, this is ground level and close.

Type: hook top left (left 72, top 168, width 500, fit 52 to 70, 5 lines), dek follows at 25 px, in the violet sky left of
the panels. Seats: CH.seat on hook+dek (a 0.5, fade 170), extra CH.seat on .src (a 0.75) because the lane edge line ran
through the claim ids (qa refusal on render 3, fixed).

Camera and light: local street frame (u along road, v across), turned so the camera looks CH.bearing(TXT, 122): the
chassis key (az -70 el 14, coral) sits behind the reader's left shoulder, so panels, pole face and house fronts take it.
Camera at u -5.4, y 1.3, v RW/2+0.35 (the gutter pan). SHIFT LENS: camera level (pole plumb), PerspectiveCamera
setViewOffset into a taller frame; focal solved so the footing lands at row 1212 and the panel top at 160.
TXT.sky 'v2watch', deckRig via CH.rigSpec/rigOpts, TXT.ground lawn, road kit recoloured (parkdirt to turf by colour,
the kit merges materials with empty names), TXT.weather grime.

FIG is {} and the code throws if not; nothing counted is drawn.

Renders:
1. failed: pole check (foot below frame). fov 50 -> 53.
2. ok: sedan off frame, streetlight under the dek, pole leaned (camera pitched up).
3. sedan moved to u 44 (visible), streetlight to u 72, lens moved to x 790. qa FAIL: lane line struck the src line.
4. shift lens (plumb pole), src seat. qa pass, value_register ok (grey mid 0.002, vivid 0.73, near black 0.12).
5. bigger lens glow, far side house moved deeper (was clipped at left edge), greener lawn.

Weak: the pole is true scale and slender, so the head and lens are small in the frame; lawns flat (no grass scatter,
the parkway strip is rotated against TXT.scatter's world axis rect).
6. parkway turf added: two InstancedMesh blade fields (cone blades, green St. Augustine and dry bermuda heads) in the
   parkway strip from u -6 to 28, kept 0.3 m off the footing. Sparse spikes at first.
7. turf densified (26000 short blades, 700 dry), extra CH.seat on .tx-site (turf runs under it). qa pass (0 fails,
   warns are the FRAME01 console logs and the sky-in-frame verdict), value_register ok: grey mid 0.007, vivid 0.79,
   near black 0.11. Stopped at six counted renders.

Self score 7.8. Weakest still: the pole is true scale and slender, so the head and the gold lens are a small target in
a frame that reads first as a street at dusk; the panels read as flat pink slabs. Next fix if reworked: a second, tighter
idea (let the panels bleed off the top and bring the camera to 3 m, if the brief's "whole pole" can give), or a
crisper panel cell field. No chassis change needed.

## Rework round (r2 artist), from critique r1-slide-01.json (6.9: head a thumbnail, sedan a speck, panels flat salmon slabs)

Geometry finding, for whoever comes next: a camera ~1 to 2.5 m off the head can NOT see the lens face AND a sedan 15 m down
the lens's own sightline in one frame. Seeing the glass needs the camera within ~90 deg of the lens axis; the sedan then sits
~90+ deg away from the head on screen. So the rework went OVER THE SHOULDER: camera at the lens's own height (2.94 m), 0.85 m
off the glass, 124 deg round from the lens axis toward the road; the lit glass is a dome proud of the rim so it reads from
beside/behind as a gold crescent plus a 0.32 m accent glow sprite (no accent point light). The lens is yawed and tilted onto the
sedan's front plate (code throws if the aim is off by more than 2 deg; measured 0.14). The pole moved to the LEFT curb
(POLE_V < 0) so right hand traffic in the curb lane comes toward the lens; the sedan (CH.CAR, metallic) nose 15 m down that lane,
headlamps lit (CH.LED glow + small light). Camera solved: look angle and focal (588 px, about 84 deg wide) so the lens lands at
x 350 and the sedan at x ~960; shift lens kept (horizon row 790, camera level, pole plumb). Code throws if either lands wrong.

Head rebuilt (kit head removed from the group): powder coat body, bevelled sun cowl with drip lip and short skirts, side seams,
satin bezel, anodised barrel, bright rim torus, accent dome glass, six IR emitter beads, two bezel bolts, a sagging cable into
the pole. Battery box: two stainless band straps round box and pole with bolt heads. Panels: a monocrystalline cell canvas
(6x10 cells, busbars, clear coat) on the face, a lilac backsheet with junction box and two rails behind; face turned to +u (PI/2)
so the pair stopped reaching under the headline. Pole recoloured 0x2a2638 (black leaning violet) to hold near black under 0.25.
Type moved to a right column in the sky: hook left 556 top 170 width 444 (6 lines), dek left 558 width 440 follows.

Renders this round (counted 6): r10 solver bug fixed / head seen from 132 deg, lens invisible, qa refused (oak under dek);
r11 dome proud + oak moved, value_register refused (near black 0.263); r12 118 deg, head cut at left edge, gates pass;
r14 0.72 m, pole off frame, qa refused (streetlight/canopy under dek); r15 pole in frame, qa refused (panel under headline),
near black 0.251; r16 panels turned, pole tone, seats lighter: qa pass (0 fails, 3 warns: FRAME01 logs and SKY IN FRAME),
value_register ok (near black 0.206, vivid 0.769, grey mid 0.003).

Still weak: the lit lens reads as a gold crescent and halo, not a full gold face (geometry above); the panel undersides are
big plain plum slabs across the top left; the wide 588 px focal stretches the left edge. Next idea if reworked again: lose
the sedan-in-sightline demand and shoot the head 3/4 front at 50 mm with the sedan's headlamp glare caught in the dome, or
crop the panels out by lowering the horizon to ~700 and moving the type low.

## Rebuild round (final pass), from critique r2-slide-01.json (7.1: lens a faint glow facing away, panels flat plum slabs)

Dropped the "lens aims at the sedan" demand (geometry above made it impossible with a big lit face). New staging: the lens aims
at the READ ZONE in the curb lane 6 m on (READ_U -6, plate height), just ahead of the oncoming sedan (CH.CAR, nose at u 14,
heading -u, headlamps CH.LED glow 1.05). Code throws if the aim is off >2 deg (measured 0.50).
Camera: 1.3 m from the lens, 27 deg off its axis (three quarter front), level, shift lens; solver puts the lens at (360,450)
and the sedan nose at x 690 (throws if lens off by >6/12 px or the sedan row leaves 760..1150). Focal 1334 px; cam uvh
-1.54, 2.52, -8.65. Panels are above the frame (fix 2 met by cropping them out). Pole turned a quarter (PR_TURN -PI/2; head
yaw and panel face given in the pole frame) so the battery box sits behind the shaft. Near live oak moved to u 92 (its crown
struck the dek line, qa refusal). Catchlight sprite on the glass (white, 0.026 m) so the #E0956A face reads as a dome.
Glow sprites 0.26 and 0.10 m. Type unchanged (right column in the sky). Backup of the r2 slide: out/2026-12-16/tmp/slide-01.r2.html.

Renders: b0 baseline r2 look; b1 new camera, qa FAIL (oak edge through dek at y 685); b2 oak moved, pole turned, qa pass;
b3 catchlight, qa pass 0 fails 3 warns (FRAME01 logs, SKY IN FRAME), value_register ok (near black 0.118, grey mid 0.003,
vivid 0.754). Self score 8.3.
Still weak: the battery box and straps above the head read as an ambiguous dark block at the top edge; sedan headlamps soft.
