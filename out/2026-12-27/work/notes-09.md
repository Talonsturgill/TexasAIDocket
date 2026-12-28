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

## Round 2 rework (fresh artist, 2026-12-28), 6 renders
Findings worked: r1-slide-09 (bills weightless, whistle not reading, dek orphan "AI."), flow.json (8 and 9 two still lifes; give 9 a diner window and a lit street; craft: bills clip the glass, cord ring floats, hard navy band behind counter, whistle a flat toy), repair-r2 note (jar about 2/3 height, real diner window at dusk, slumped crumpled bills on coins, nothing crossing the glass).
What changed:
- Contents rebuilt. Bills are crumpled sheets (tent-crease displaced plane, faceted, slumped) plus one in four balled into wads (displaced icosahedron). They settle by a height field seeded from the coins: each note tries 14 drops and keeps the lowest resting place, so the pile slumps level on the coins at about half the jar. Every vertex is held inside the inner wall (r 0.0845) and the code throws if one cuts the glass. The note going in is crumpled lightly and stays sharp.
- Whistle rebuilt and moved OUTSIDE the jar, lying on the bright laminate right of the jar (screen ~720,1112, placed by a ray onto the counter): lathe-turned barrel with two turned ridges, rounded mouthpiece, dark slot, lug, chrome ring. Cream braided cord looped round the neck under the rolled lip (r 0.0878 at y 0.268), a knot at the front right, the tail runs down the glass and across the counter to the ring.
- Diner window: butter enamel sill and two mullions at the frame edges (placed by ray at screen x 10 and 1080), a letterless neon coffee cup sign hung inside the glass under the dek (steam blinks), out-of-focus shop light bokeh along the street, the chrome trim swapped for a warm brushed alu (it was reflecting a navy band). Street blur 8px to 4.5px; the window plane takes the blur too (a sharp rect round the sign left a seam).
- Dek width 370, 28 px, text-wrap balance: five lines, no orphan, inside the 80 px margin.
- Acts: bill-pushed-in fn (slides 3 cm into the mouth, 4.2 s), neon-steam blink, coin-drop fn, car drive +x from behind the jar (2.4 m/s, span 22), street sign blinks. The whistle swing is gone (it now lies on the counter). Probe: ok, changed_share 0.0156, no weak or unrigged.
Gates (render 6): qa pass, WARN fails 0 warns 1 (TXT: SKY IN FRAME verdict). value_register pass (vivid 0.947, grey mid 0.001, near black 0.021).
Still weak: the pile reads a little pale and lavender through the glass (transmission and sky tint wash the butter notes) and a refracted horizontal band of the sill crosses it; the wads can read as pink rock at 1080. The street is mostly bokeh and one blurred storefront, thin as a place. The car is hidden at t 0.

## rebuild (round 3, fresh artist, 2026-12-28), concept 2: THE ONE STAND WITH A GUARD
subject: a long lake beach at dusk where a row of white lifeguard stands runs away along the waterline, only the nearest staffed under a lit red and white umbrella, with a big glass jar of coins in the sand in front of it.
shot: eye height on the wet sand, a 52 degree lens looking up the beach, the staffed stand left of centre, the jar close to the lens at the bottom, the bare stands receding into the haze toward a vanishing point under the type.
noun: lifeguard stand and coin jar
depth: exterior, camera eye height 1.0 m, horizon at 0.60 from the top (y 806)

The round 2 slide is kept at out/2026-12-27/work/slide-09.r2-backup.html (ships instead if this scores lower).
- Camera: EYE [2.6, 1.0, 8.6], CH.aim puts the -z vanishing point at (640, 806). FOV 52. Stands at x 0, z 0, -10, -20 ... -136 (11), the kit `lifeguard_chair` rotated to face the lake (+x); only stand 0 has umbrella and tube.
- World: copy of W (v2watch), span 0.42, horizonGlow 1.3, clouds 0.3, key 0xffc89a i 4.4, fog 0.0062. Key TXT.deckRig light az -62 el 14 (same bearing as the sky glow, behind the lens on the left, so the guard and the stands' camera faces are lit, never silhouetted). Shadow size 26, map 4096.
- Sand: my own height field (no TXT.ground, no TXT.contact): flat dry sand, slope to a wavy shoreX(z), raked grooves (real geometry), footprints (dents with rims) from the ladder to the jar and from the jar into the wet sand, three swash lines. Vertex colour dry coral to wet violet, roughness map wet 0.11 so the wet band mirrors the sky.
- Lake: physical plane, violet, normal-map ripples, clearcoat; far shore a haze-violet ribbon (fog off); foam as two soft alpha ribbons on the shoreline.
- Guard: kit person sit_drive, hands rest on thighs, red shirt, white cap, yellow lanyard; under a fifth of the frame (checked). Lantern under the umbrella: brass cap, glass globe, PointLight 9.
- Jar: lathe of thick glass (old profile x1.75, 0.51 m tall), rolled lip torus, jute twine tie with knot, 2600 instanced coins (outer ones on edge against the glass, each checked inside the inner wall), brass core, contact shade, warm caustic and a violet cast decal. Placed through the camera at screen (392, 1218).
- Checks that throw: FIG empty; guard < H/5; jar >= 190 px; dek bottom above horizon - 40; no stand's rect inside the type column.
- Grass: TXT.scatter grass in dry ochre and coral (no green), lifted to the land height. Trees: kit live_oak, mesquite, cedar_elm far on the land side in haze.
- Acts: lantern-sway swing, lantern-flicker fn, lantern-glow pulse, coin-drop fn into the mouth, shore-wash fn, lake-ripple fn (normal map offset). Probe: ok, changed_share 0.0137, no weak or unrigged.
- Type: hook left 612 top 178 width 396, fit 62 to 84, 4 lines; dek follows 24 px at 28 px in 392 px; CH.seat a 0.5 fade 150; furniture seats and footWash 0.4.

Renders:
1. First build. Stand cropped at the left edge, the row hidden behind its ladder, foam drawn as thin wire lines, caustic a glowing pink streak.
2. Wavy shore, soft foam ribbons, closer stand spacing, deeper prints, stronger lantern. Row still hidden behind stand 0.
3. Camera moved 2.6 m off the row and the vanishing point to x 640, so the bare stands stand clear in a line; bigger coins. Row reads.
4. Footprints walked into the wet sand at lower right, swash lines, clouds up.
Gates (render 4): qa pass, WARN fails 0 warns 1 (TXT: SKY IN FRAME verdict). value_register pass (vivid 0.945, grey mid 0.001, near black 0.029).
Still weak: the upper sky is a plain violet gradient; the kit stand tubes are thin and the guard is a stiff kit figure (small, so it holds); the coin pile reads as a glittery mass rather than separate coins at 432 px; the far foam lines still read a little as lines.
