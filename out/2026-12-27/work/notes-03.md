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
