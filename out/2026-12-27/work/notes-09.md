# notes-09, frame 9 of 9, 2026-12-27 (Who pays, c6 c23)

## Concept chosen
Concept 1 of runs/carousel/2026-12-27/briefs/slide-09.concepts.md: a thick glass donation jar on a red laminate diner window counter at dusk. It is part full of folded butter, peach, cream and coral bills over a bed of brass, nickel and copper coins, with one bill half in the open mouth and a red pea whistle on a cobalt cord looped round the neck. A violet main street goes soft behind the glass. Why this one: a jar with a bill going in reads as "people chipped in" in one glance, and the whistle ties it to the guard. Frame 8 is a boardroom table with type on the upper wall; this frame is a counter-height medium with the type in a sky column on the right.

## Camera, light, world
- txthree. FOV 30, camera [0.15, 0.105, 0.92]. CH.aim puts the jar centre [0, 0.15, 0] at screen (330, 760). The jar spans about y 300 to 1190 (two thirds of the frame height). The horizon sits near y 930, under the dek.
- World: a copy of W (v2watch) with span 0.32, horizonGlow 1.25 and the key warmed to 0xffcf9e i 4.6. Fog 0.009.
- Key: TXT.deckRig with light az -118, el 17 (low from the left and a little behind, through the window), plus a weak front point fill. Shadow size 1.4 m.
- No TXT.ground and no TXT.contact (both leave pebbles). The contact shade under the base is my own radial decal, and the caustic is an additive coral and gold decal laid along the cast direction.
- Depth of field is done in 2D in develop(): a blur(8px) copy of the GL frame is clipped to everything above the sill's projected top edge, minus the jar's projected silhouette (rings, widest x per height), the bill's rect and the whistle's rect. Each is clipped with its own evenodd path.

## Kit calls and helpers
K.make('crossover') (the parked car, which drives in the film), K.finish.chrome, TXT.lathe (the jar), TXT.tube (the cord), TXT.roundedBox, CH.boot/stage/aim/project/rectOf/rng/canvasTex/lampGlow/rigSpec/rigOpts/unacne/seat. The storefronts are roundedBoxes with emissive window maps. A building is skipped unless it projects left of x 590 or with its top below y 800, so nothing in the street enters the type column above the dek.

## Type
The hook sits at left 628, top 186, width 372, and fits to 4 lines (min 62, max 86). The dek follows 26 px below at 29 px in a 368 px column. Both are seated with CH.seat a 0.56 fade 140. The furniture is seated per element, with a footWash a 0.45.

## Figures
FIG is {}, and the code throws if it is not empty. Nothing drawn is a count.

## Film (TXT.act)
whistle-hang swing (z, amp 0.14, period 2.8), coin-drop fn (a brass coin hidden at t 0 drops spinning into the mouth every 3.1 s), car drive (-x, 1.6 m/s, span 15) and the neon sign tubes blink. Probe: ok, changed_share 0.0305, no weak or unrigged parts.

## Renders
1. First build: the bill going in was huge, the whistle was oversized, the street was a big pink slab behind the dek and a lamp post struck the type. qa refused a drawn rule through the dek.
2. Camera lowered so the horizon falls under the dek, the type pulled inside the 80 px margin, the key warmed, the bills set in creams. qa passed, but the street vanished (the buildings were filtered out) and the band read as sea.
3. Lower, farther storefronts allowed under the dek, the car added. The street reads, but it is crisp and toy-like, and the bills reshuffled.
4. Separate seed for the jar contents, and the 2D depth blur added. The mask was wrong: evenodd blurred the jar and left the street sharp.
5. Fixed the mask with successive clips, so the street is soft and the jar sharp. Bills raised above the coin bed.
6. Bill colours moved toward butter and peach, cord thinner.

## Gates (render 6)
qa: pass, verdict WARN (fails 0, warns 1: "console error: TXT: SKY IN FRAME [r1]. A verdict, not a defect"). value_register: pass (vivid 0.955, grey mid 0.000, near black 0.023).

## Still weak
- The whole frame is strongly pink and violet. The bills read as pink cards more than as money of their own colour, because the coral key and sky tint everything.
- The upper half of the jar is empty glass. The cord is a strong saturated blue.
- Nothing reads clearly as a window frame. The mullion sits off frame, so the diner cue rests on the counter and the street.
Next fix: more paper texture and crumple on the bills, a less saturated cord, and maybe a visible window mullion edge at the far left.
