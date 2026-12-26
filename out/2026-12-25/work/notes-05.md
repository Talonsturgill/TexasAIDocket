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
