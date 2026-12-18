# Notes, slide 08 (WHAT THE LIST LEAVES OUT), first artist

## Concept (concepts file: out/2026-12-17/briefs/slide-08.concepts.md, concept 1)
A tall stack of blank plates lying face down on the wonder studio sweep. One plate is drawn two thirds out from low in the stack (index 50, 5 cm up), and its back is bare brushed aluminium: the embossed rim channel and four mounting slots, no mark. Picked because the missing thing (what is on the back of the record) is the object, and the 60 cm macro studio differs from frames 7 and 9, which are both outdoor lot scenes.

## Build
- Chassis `CH.boot`, `CH.stage` (fov 40, near 0.01, fog 0, exposure 0.86), `TXT.studio(R, CH.studioOpts())`, no sky.
- Stack: about 55 `K.make('plate_stack')` lifts of 6 to 35 plates each, nudged 1 to 2 mm and a few milliradians so it reads as a loose stack. Each lift's side material is overridden in the slide (metal 0.92, cool tints, `stack-alu-edge`, txSurface brushed). The chassis was not edited. TOTAL 1150 plates so the top always runs out of frame. The code throws if the stack top projects inside the frame, because FIG is empty and no count may be read off it.
- Pulled plate built in the slide, because the chassis fan plate has its white face material on both caps. It uses an ExtrudeGeometry rounded rect with four slot holes, a bevel, 1 mm of droop at the tip, and MeshPhysical aluminium (0xa4a9b4, rough 0.4, anisotropy 0.4, envMapIntensity 0.22). The rim channel is a normal map computed from a height field on a canvas.
- Stack and plate share a group rotated 90 degrees about y, so the plate comes out of the short end toward the lens.
- Camera: a shift lens. It looks level from az 72, el 30, 0.5 m, fov 40, and `setViewOffset` racks the frame down onto the plate centre at (420, 575). The fit was solved offline in `out/2026-12-17/tmp/s08/fit.mjs`. The code throws if the shift misses, if the plate spans less than a third of the frame height, or if it runs into the dek.
- Key: `TXT.deckRig` with light az 28, el 30 (front right). Honey point light at intensity 1.4, placed at the camera's mirror direction about the plate's inner third.
- Acting (`TXT.act`, fn): `plate-draw` slides the plate 14 mm further out and back over 9.5 s. `honey-sweep` moves the honey light across and pulses its intensity, so the streak travels along the bare back. `develop(cx, t)` does CH.develop, the hook and dek seats, footWash and TXDECK.finish. Then `TXT.film(R, { develop, seconds: 9.5 })`.

## Type
- Headline top left, 4 lines, left 80, top 150, width 560, fit 58 to 78, on the quiet sweep wall left of the stack column.
- Dek full width at the bottom (top 1046, 29 px) over the lit floor, under the plate's cast shadow. No data-follow.
- Seats: hook a 0.52, dek a 0.52.

## Renders (6)
1. The camera was too close, and the stack read as cardboard boxes. The headline was struck by the stack edges.
2. Camera pulled back. The stack still filled the frame, and the plate was blown white.
3. Lifts made smaller, so the stack reads as plates. The plate was still blown white (the honey light at 40 washed it), and the headline was still struck.
4. Plate drawn from the short end. The droop made a blue fold, and the stack still crossed the headline.
5. Shift lens camera and PULL 50: the composition works. The dek was struck by the plate's near corner.
6. Racked up 45 px and the dek moved to 1046. qa WARN (0 fails, 2 warns), value_register ok.

## Still weak
- The plate's back reads pale lilac and white, not clearly brushed aluminium with a long honey streak. The streak is a broad warm gradient.
- The stack edges read copper or wood more than rolled aluminium, because they pick up the warm environment.
- The dek seat is heavy (a 0.52), and the dek worst point contrast is 4.3.

## Gates (render 6)
- qa WARN, fails 0, warns 2.
  - `console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect`
  - `worst-point contrast 4.3 on 'TxDMV answered that the Transportation C' (box mean 6.4)`
- value_register pass: grey mid 0.204, vivid 0.284, near black 0.002.

## Motion plate
- Plate 1 (strict) FAILED: "the plate is rigged but reads as a slideshow (15% of its frames act, 50% needed)". The draw (14 mm over 9.5 s) and the slow honey sweep were too slow.
- Fix, with the t = 0 still unchanged: the plate now hangs on a `plate-hinge` group at the stack's end face, rigged `swing` axis z, amp 0.03, period 1.6 (the drawn sheet flexes). The honey sweep is faster (period 2.375 s, wider travel, intensity pulse ±45% at 1.9 s). The draw is kept. A plate render takes about 35 minutes while the other artists render.
- Plate 2 (strict) PASSED: acting_share 0.734, acting_shot_share 1.0, 285 frames. Actors are plate-draw, plate-hinge swing (plate-flex) and honey-sweep.
- The hinge change was made after render 6. The t = 0 pose is identical, but the still was not re-rendered (the six-render cap was spent), so out/2026-12-17/render should re-render this frame before the critic reads it.
- Self score 7.5. Weakest: the plate's back reads pale lilac and white rather than unmistakably brushed aluminium with a defined honey streak, and the stack's warm copper edges could read as wood.

## Round 2 rework (fresh artist, 2026-12-18)
Findings: r1 critique 6.6 (plate read as a white embossed front; stack read as copper wood blocks in three slabs; navy headline wash cut the stack's lit edge). flow.json and gates-r1 name nothing else for 08. Type place kept top left.

Changes, one pass plus tuning:
- Stack rebuilt in the slide (chassis untouched): plates within 260 of the pull sit in lifts of 1 to 4, jiggled up to 3.2 mm and 12 mrad so each plate edge shows; bigger lifts above, out of frame. Every lift side gets a new edge texture, 8 texels a plate (white enamel line, bright aluminium, navy hairline gap), metalness 0.35, cool tints 0x9eaad4 family so the stack sits behind the plate; caps are a shared brushed aluminium (`stack-alu-back`).
- PULL raised 50 to 72 so the plate comes out of the stack's middle with plates above and below gripping it.
- Pulled plate: brushed grain canvas (4096 rows, per row random, along the length) as colour map and roughness map (0.22 to 0.34), anisotropy 0.85 rotated 90 degrees, base 0xc0c4cf, env 0.42, rim normal at 0.6. Honey point light 0xffa850 at 2.6 (pulse scaled to match) now draws one honey streak across the bare back.
- Lens shifted so P0 lands at x 470 (was 420): the stack column starts about x 700, clear of the headline. Hook seat a 0.54 fade 80 (was 0.52 / 150), so the wash no longer crosses the stack.
- Key el 30 to 46 (az 28 kept): the plate's cast shadow stops above the dek (at el 37 qa failed with a strike through the dek's first line from the shadow's corner).

Renders this round: 4 (r1 cobalt plate, qa fail dek strike; r2 shadow still struck dek; r3 qa WARN but grain banded like corrugation; r4 fine grain, qa WARN 0 fails, value_register pass grey mid 0.21 vivid 0.31).
Still weak: the plate's metal takes a strong blue violet cast from the studio environment, so a stranger might read it as tinted metal rather than plain aluminium; the stack edges lean lilac.
Motion plate (strict, after render 4): PASSED, acting_share 0.904, acting_shot_share 1.0, 285 frames, 9.5 s (no fleet_lot on this frame). Self score 8.0.
