# Frame 05 notes (artist, 2026-12-25)

## Concept (from runs/carousel/2026-12-25/briefs/slide-05.concepts.md, pick 1)
The telehealth station set for the visit: inside the hub at desk height, nearly square on a saturated cerulean wall
(0x2a86b8) striped by window panes of sun, a kit 27 inch monitor whose screen is repainted as a wordless call layout:
a sidebar of exactly FIG.telehealth_services (4) accent rows, a cream call pane with a breathing green ring, a self view
tile and round control buttons. The four service names are DOM `.lab.svc` accent pills projected onto the four rows.
Desk: kit `desk` in mesquite veneer, cream keyboard (instanced keys), a rolled navy nylon BP cuff (spiral end texture,
flap, hook strip) with grey tubes to a black bulb with chrome valve and to an aneroid gauge with a blank ticked face, a
clip pulse oximeter (white jaw, blue shell open 0.14 rad, finger pad, dark display with warm glow bars, no digits,
lanyard loop), webcam on the monitor top with an accent tally LED, cream mug, succulent in a clay pot, cables to the back.
The resident was left out on purpose (charge 2: no kit person at face scale); the empty station reads as "set for the visit".

## Camera and light
fov 32, camera [0.3, 1.62, 0.72], CH.aim puts the screen centre at (730, 640). Monitor yaw 0.1.
TXT.interior(w 4, d 3.5, h 3, concrete, window null, light 0.85). Key = chassis az -50 el 36 via TXT.deckRig(CH.rigSpec(W, 4, 4096)).
An invisible window occluder (ShapeGeometry with four pane holes, colorWrite false, castShadow) hung 1.9 m along
TXT.sunDir() from the wall casts the window panes on the wall and desk.

## Type
Column left against the wall: hook left 72 top 168 width 360, fit 54 to 70, 4 lines; dek data-follow 28, width 340, 27 px.
Seated with CH.seat on hook+dek (a 0.55) and dek (0.3). Pills Manrope 24 px (qa mobile floor), code throws if a pill overruns its row.

## Checks in code
FIG.telehealth_services === 4; label count === FIG; screen share of frame width >= 0.34; each pill fits its row.

## Motion (TXT.act)
webcam swing (nod), tally blink, oximeter bar blink, gauge needle swing, screen emissive fn, glare drift fn.

## Renders
1. failed: pill 3 overran its row (widened sidebar).
2. chair in foreground read as a black slab, near black 0.281 (value_register refused), desk seen edge on, pills 22 px tiny-text.
3. camera raised to 1.62, chair removed, pills 24 px: qa pass, value_register pass (near black 0.142). Tubes missing (TXT.tube does not add to scene).
4. rebuilt cuff (spiral end, flap, hook), bulb, gauge, oximeter detail, tubes added, succulent added, monitor yaw 0.1.
5. succulent moved into frame, mouse removed, monitor cable rerouted, screen glare added.

## Still weak
The screen is a flat app layout under the pills; a critic may call it a UI card (it is a monitor, but the rows read as
cards). The cuff and oximeter are small at 432 px. Desk front edge leaves a dark band at the very bottom (under the footer).
Gates on render 5: qa WARN fails=0 warns=1 (ROOM IN FRAME console verdict), value_register ok.

# REWORK, round 2 (2026-12-26), fixing r1-slide-05.json (5.8) and flow.json craft.weakest_frames slide 5
Round 1 file backed up at out/2026-12-25/tmp-slide-05-r1.html.

## New composition (concept 1 kept, the visit put in it)
Over the resident's right shoulder: CH.PATIENT (sit_read, hands rest on the desk, headPitch 0.1, clay shirt 0xc0563a) sits
three quarters away, key on the camera side. Navy cuff on the right upper arm, its place MEASURED from the person's own
mesh (bands at eye-0.25 and eye-0.33 in the person frame, outermost 7.5 cm of the right side, centroid axis, 60th pct
radius, throws if radius is outside 0.025 to 0.1). Hose from the cuff port to a ribbed lathe bulb (grip ribs, chrome valve,
thumbscrew, tail) and to the gauge. Monitor screen = a WebGLRenderTarget (320x180, soft at video resolution) of a second
scene: CH.CLINICIAN (hat none, white top, turned 0.62, head down 0.3) before a clinic wall with shelf and window. Self view
tile removed (read as UI). Back wall rebuilt round a window opening (x 0.42 to 1.25, y 0.88 to 1.98), galv frame, mullion,
sill, faint glass; outside a caliche lot plane (seeded speckle), plains sky plane, kit pickup in CH.BLUE, mesquite, pole.
Window occluder now two tall slats only (vertical edges), because a horizontal pane edge struck the headline (qa FAIL).
Pills are DOM, solid #4FC79A, wrapped two per row under the dek on the wall; code throws if they reach the screen top.
Camera [0.25,1.62,1.2], fov 44, screen centre at css (575,885). Key chassis az -50 el 36.
Acts: tally blink, cuff inflate fn, gauge needle swing, bulb squeeze fn, oximeter bar blink, glare drift.

## Renders (round 2)
r2-1 qa refused (Math.random in lot texture; pane shadow edge struck the headline); resident out of frame (arm bands were
     at forearm height: eye is 1.23, shoulder cap about 1.08, elbow about 0.82, measured by a debug throw).
r2-2 window and pickup read; resident still cropped out; clinician wore the worker hard hat.
r2-3 resident in frame, clinician softened; cuff too big and on a straight arm.
r2-4 resident seated closer (hands 0.46 to 0.5 ahead), cuff snug on the upper arm. qa WARN fails 0 warns 1 (ROOM IN
     FRAME verdict), value_register ok (near black 0.109, vivid 0.243).

## Still weak
The resident's kit hair is stringy and the shirt shows dark seam slashes on the back; the clinician's face on the screen
is small but still a kit face. Motion plate: two attempts timed out at page load under load average 14 (default 45 s);
rerun with --timeout-ms 400000.
r2-5 plate measure FAILED at 0% acting: every rigged part was tiny or sat in sound_motion_check's MASKED_ROWS (0.58 to
     0.76 and 0.13 to 0.21 of height, the screen's whole band). A spinning invisible fan occluder cast nothing visible
     (the desk was already in the window occluder's shadow), removed.
r2-6 a modelled desk fan on the desk's front right (lathe cream base, chrome stem and guard rings with 16 spokes, three
     extruded pitched blue blades, spinner) turned toward the resident: blades spin 7 rad/s, head oscillates (swing 0.3,
     6 s), cuff inflate now 10 % at 1.6 s, needle amp 0.9. qa WARN fails 0 warns 1, value_register ok (near black 0.119,
     vivid 0.246). Self score 7.0. Weakest: the resident's stringy kit hair and seam slashes on the shirt back; the fan is
     large and hides the succulent and mug. Next: smaller fan (scale 0.8) further right, a cap or shorter hair style.
Motion plate for r2-6 NOT measured: stopped on the coordinator's finalize order. Needs --timeout-ms 600000 under load
(one plate took about 40 minutes at load 10 to 14). The fan sits below the masked band so it should now act.
