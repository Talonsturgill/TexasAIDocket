# notes-03, "Then an update changed the answers" (artist round 1)

Concept: concept 1 of runs/carousel/2026-12-27/briefs/slide-03.concepts.md. A Dallas street at blue dusk, long lens
(FOV 15 vertical), camera 5 m up in the left lane 97 m before the nearest pole, looking down the street (-x). Seven kit
`streetlight`s (N_LAMPS 7, never 19) 50 m apart on the right parkway (z -4.9), arms over the street. Lamp index 1 (GREEN_AT)
burns CH.accentMat(), its glow sprite, spot pool and ground pool decal in CH.ACCENT; count checked against FIG.altered_tools.
Kit: road (760 m), ranch_house / two_story_house both sides, live_oak (foliage atlas recoloured to dusk violet by luminance,
instance colours to violet, since green is reserved), sedan parked + sedan rolling away. Ground TXT.ground lawn, wear:false
(no pebbles), colour 0x6c5fb0. Sky: copy of v2watch pushed bluer (zenith 0x141a62, horizon 0x4636a0, haze 0xa864ac, span .2,
horizonGlow .32). Key: deckRig light az -62 el 8, KEY_SCALE .32 so the lamps carry the street.
Type: top left in the dusk sky, hook 600 wide 3 lines, dek 560 wide, seated with CH.seat a .4. Furniture seated.
Rig: changed lamp glow pulse, its spot intensity fn and its pool decal opacity fn (period 2.4), sedan drive + tail lamp blink.
Checks (throw): FIG keys, accent lamp count == FIG.altered_tools, lamps < 10, nearest pole >= 1/3 frame, pole base above footer,
no head inside the type box.

Renders:
- 1-2 failed on my own type-box check (heads under the dek); narrowed type, moved VP.
- 3: camera at 9 m, beam cones read as flat white triangles, oaks brown, sky too bright pink; qa refused site line strike and dek contrast.
- 4: cones replaced by additive ground pool decals, darker sky, furniture seats; oaks still brown (leaf material has no name), near black .265.
- 5: oaks violet (matched by alphaTest instanced mesh); heads tiny against bright horizon, green unreadable.
- 6: camera lowered to 5 m so the heads climb into the sky against the oaks; good composition, but additive glows blew white and the green lamp read white.
- 7: green still pale mint and warm cores white over the pink horizon (additive saturates).
- 8: all glows normal blending, toneMapped false, saturated amber and accent; green glow 5.4 m; haze pushed violet (0x8650a8) so lights pop.
- 8 result (6th counted still, stop rule reached): the beat reads at 432, six amber lamps and one accent green lamp with a green pool on the asphalt. qa WARN (0 fails, 1 warn: SKY IN FRAME verdict), value_register ok (near black .149, vivid .894, grey mid .006).
Motion probe: ok, changed_share 0.0062, no unrigged, no weak.

Self score 7.3. Still weak, for the next artist:
- the cobra heads are small at true scale (about 45 px); the lamps read by their glow sprites, not their modelled heads. A tighter crop on the nearest two lamps (pole cropped at the top is not allowed by the 1/3 + contact rule, so maybe a closer camera with a lower lens shift) would show galvanized arm and lens detail.
- the oaks are one saturated violet mass (recoloured leaf atlas); could use more value variation and a darker underside.
- the type seat reads as a soft darker cloud over the sky; a darker zenith would let the seat drop to a .3.
- glow sprites are flat discs with a soft falloff, no star or bloom on the lens.

## Rework round 2 (fresh artist, 2026-12-28)
Findings: r1 critique (6.4: tiny heads, green 2% of frame, empty road, violet tree mass, flat road, boxy cars), flow craft (green lamp small, bottom third eventless), coordinator layout_check item (accent within 12 Lab of #4FC79A on >= 0.2% of the PNG).
Changes, one pass:
- Camera: FOV 12 (about a 120 mm look), CAM [77, 4.5, 0] on the street centre line, VP CSS (560, 760). GREEN_AT = [0]: the changed lamp is now the NEAREST, whole pole in frame (head y ~385 CSS, base ~1130), warm lamps 1 to 6 stack down to the VP below and right of the type. Base and type-box checks still throw.
- Green pool: 34 x 11 m normal-blend decal, colour 0x5cf0ac, toneMapped false, opacity .8 (pulse fn uses .8 base) so it lands on the accent after the grade. Green point light under the lens tints the arm.
- Near heads (i < 3): pink sky-bounce point light in front so galvanized arm and housing read as spangled steel, not a silhouette.
- Road: 9 rounded patch decals ('asphalt-patch') and 14 tar-seal snakes ('asphalt-tar-seal') on the near street.
- Oaks: instance colour hue/sat/lightness varied per instance. Left oaks only beyond x -40 and 6 to 7.5 m tall so no canopy edge strikes the dek (qa fail in the first try of this round).
- Parked car swapped to kit crossover at x -38.
- Type: hook top 140, width 540; dek width 540. Hook 3 lines, dek 4 lines, top left in the sky.
Renders this round: 5 (1 failed on my own type-box check). Final: qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (near black .167, vivid .821, grey mid .011).
Accent measured on slide-03.png with PIL (out/2026-12-27/work/acc03.py, resized to 1080x1350, CIE Lab D65): 0.724% of pixels within 12 Lab of #4FC79A (10552 px), nearest 1.6 Lab at [79,195,150]. Under 8% of frame.
Motion probe: ok, changed_share 0.0232, no unrigged, no weak.
Still weak: cobra heads are true scale, so at 432 px the green head is about 27 px and reads through its glow more than its housing; the oak masses are still one violet family; road shadow bars from the low sun read as horizontal stripes.
Self score 7.8.

## rebuild
subject: six cobra head street lamps stacked by a long lens over a Dallas neighbourhood at dusk, all burning sodium warm except the nearest, which burns signal green.
shot: a 120 mm look (FOV 12 vertical) held at lamp height, heads stacked large and overlapping from 21 m to 115 m over violet oak crowns, type across the top of the sky.
noun: cobra head street lamp
depth: exterior, camera eye 7.2 m, horizon 0.85 from the top (hidden behind the crowns)

Rebuild round 3 (fresh artist, 2026-12-28), per out/2026-12-27/work/rebuild-r3.md frame 03. Old r2 slide kept at out/2026-12-27/work/slide-03.r2-backup.html.
- Lamps stated as screen positions + distances (LAMPS array); world head points come from unprojecting through the aimed camera (CH.aim puts the eye-level -x direction at (540, 1150)). Pole heights computed from that; throws outside 7.5 to 11.2 m.
- Kit `streetlight` for galvanized pole and davit; its small kit head (materials cobra, cobralens, photocell) hidden and a built cobra head clamped on: hooded die cast shell (taper + hood profile on a half sphere), cast spine ridge, door frame lip tube, six rim bolts, hinge, latch, slipfitter neck with clamp band and hex bolts, twist lock photocell, ribbed prismatic refractor (canvas rib texture on MeshBasic, toneMapped false). Green refractor colour CH.ACCENT, flagged userData.accent and counted against FIG.altered_tools (throws).
- Lights: per lamp spot down (warm 900, green 420), near point light that lights its own arm (green 26 within 3.2 m), rose bounce + blue rim points on the two nearest housings, deckRig az -62 el 9, KEY_SCALE .42. Sky: v2watch copy, zenith 0x161a66, horizon 0x7a3f9e, haze 0xc0679e, fog .0032.
- Crowns: kit live_oak at 52 to 270 m, foliage atlas remapped to violet, per tree tone, heights computed so no crown nearer than a lamp covers its head. Houses only kept when their ridge projects below y 1010 (an earlier render had a near house wall as a dark band across the frame), porch point lights at them.
- Type: hook top 138, width 900, 2 lines; dek width 820, 3 lines; CH.seat a .32; checks throw if any head climbs into the dek or the green head is under a fifth of the width.
- Film: green halo pulse, refractor colour fn, green spill fn (2.6 s), crown under it swings, the green lamp sways (amp .004). Probe ok, changed_share 0.1139, no unrigged, no weak.
Renders: 8 attempts, 2 failed on my own checks, 1 wasted (an edit that did not apply), 6 counted. r3 saucer-like heads and giant blue-white near leaves; r5 cobra hood profile, near crowns removed, but a near house wall made a black band; r6 houses filtered, lit crowns; r7 a near crown for green spill went blue-white and the green spot tinted lamp 1's arm, qa strike under the site line, reverted; r8 final.
Final: qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (near black .130, vivid .903, grey mid .012).
Still weak: the lower 40% is one violet leaf field with no rooftops visible between crowns; a blown warm white patch on the crowns under lamp 2 (x ~600, y ~1040, its spot at 900); the green light does not visibly fall on leaves (only its own arm and halo); the heads still read slightly saucer-like from below. Self score 7.6.

## panel repair (2026-12-28)
Charge: heads read as flying saucers; green arm and mast must be in frame from the bottom edge; green cone and wash on something real; foliage into a lower band over a readable street.
Backup of the round 3 slide: out/2026-12-27/work/slide-03.r3-final-backup.html.
Changes, one picture:
- Camera kept (FOV 12, eye 7.2 m) but horizon dropped to y 960 so the bottom third is a real place: kit `road` (820 m, 2 lanes, curbs, parkway, sidewalks) down the view axis, ranch and two storey roofs both sides at 105 to 400 m (only roofs below eye height are kept), far live oaks as a soft fogged band beside the street only (fog .0021).
- Lamps are now a street: 8 kit streetlights on the two parkways (zLeft is set by GREEN_POLE_SX 96 at d 21; right curb 9.8 m across), d 21 to 265. The nearest (green) mast rises from the bottom edge at x ~96 and its arm crosses to the head (check throws if the foot is not below the frame or off the sides). Far lamps light pools on the asphalt.
- New cobra head: a parametric superellipse die cast shell 0.95 m long, about 0.35 wide (ballast hump, long body, rounded nose), parting line tube round the shell, four hex bolts each side on it, hinge and latch, slipfitter collar with two clamp bands and bolts, flat twist lock photocell with a small lit window, shallow ribbed refractor under the front half only with a gasket ring. Matte grey 'cast-aluminum' material. The green head is rolled 0.4 rad toward the lens (warm 0.14) so the underside and lens show from below.
- Green spill: a soft accent cone plane from the refractor slanting to a street tree (live oak d 26, pale lilac leaves) whose crown fills the bottom right; the green spot washes its top. Site line seat a .62 (render 3 had a qa strike from the crown edge under it; moved the tree).
Renders: 5 looks (plus 2 failed on my own crown check). Final qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (near black .009, grey mid .040, vivid .775). Probe ok, changed_share .1421.
Still weak: the head's lower door picks up a mint cast and the shell still reads a little saucer-like at 432; the green wash on the crown reads icy mint more than green; the crown covers the right half of the street.
Self score 7.7.
