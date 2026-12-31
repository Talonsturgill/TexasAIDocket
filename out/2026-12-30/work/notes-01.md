# notes-01, frame 1 (cover), Dec 30 deck

Concept (concepts file #1): chrome stovetop kettle on a blue gas ring, close and low (eye 0.25 m over a turquoise
enamel range), butter tile backsplash with a coral foot course and coral bullnose, teal sill and window rail,
cobalt morning sky through a picture window. The whistle cap is shut; one signal pink curl (the accent, only here)
leaves the cap. Type in the window sky above the kettle, hook 2 lines left at top 142, dek follows.

Build: everything in the slide (no chassis models fit). Kettle lathed (bell body with heat tint vertex colours at the
base, rolled lid, phenolic knob), tapered gooseneck spout, whistle cap with slot, hinge and phenolic lever, chrome
posts and a swelling phenolic grip. Chrome uses a CubeCamera render of the kitchen (plus three off-lens reflector
panels: butter softbox front left, teal strip right, coral card behind camera) as envMap. Grate: cast iron frame,
four extruded fingers, feet, burner head and cap; a second grate left. Flames: 30 additive shader tubes.
Steam: three nested tapered shader tubes (fresnel soft), pink.
World: TXT.sky with a W2 copy of v2win (deeper zenith/horizon so cream type holds); R.room = kitchen group.
Light: deckRig light az -38 el 34, teal directional rim from back right.
Motion: flames fn flicker, flame point light, curl fn rise/unfurl + uT, cap lever swing (tremble).
Seats: hook+dek a 0.3, kick/count 0.3, footWash 0.42.

## Renders
1. First look: sill and window rail band (teal + coral) ran through the dek; chrome reflected mostly sky (read as blue glass); site line contrast 3.6.
2. Tiles 0.07 m / 0.28 m, slimmer sill; added a reflected-kitchen shell for the cube camera only (coral cabinets, violet walls, cream ceiling). Kettle went cream white (cone shoulders reflect the ceiling).
3. (an edit failed, the render repeated the old file)
4. Backsplash 4 x 62.5 mm tiles = 0.25 m, rail removed, hook top 132; sill band now under the dek. Clouds 0.5. Seat hook+dek 0.38, tx-site/src seat 0.45.
5-7. Fought the qa "text struck by a drawn rule" under texasaidocket.com: the source was the kettle heel reflecting horizontal edges of the shell (cabinet rows, a butter band) and a profile crease. Fixes: smoothed the heel profile (no seam crease), softer heat tint, aim y 958 so the base sits lower.
8. Grate rebuilt as cast rods (capsule frame, tapered finger rods with nubs, bump noise, lighter navy iron) after the extruded fingers read as slabs; c2 c36 was struck by a diagonal finger, so the fingers now run from mid sides.
9. The shell replaced by one smooth half dome behind the lens (turquoise low, violet, lavender high) plus two ceiling light strips and a narrow butter softbox; no hard seams in the chrome. qa WARN only (sky verdict, informational), value_register ok (vivid 0.79, near black 0.002, grey mid 0.008).
Probe: ok, changed_share 0.0216, nothing weak or unrigged.

Still weak (for a rework): the pink curl reads as a thick brush stroke more than vapour (could use finer sprites, a lighter halo, a thinner start); the flames show only as faint blue tongues at the bottom edge; the chrome is a soft lavender satin, short of mirror contrast; the sky field holding the type is plain (gradient and faint clouds). Over the six render budget (9 renders, one a repeat).

## Rework round 1 (fresh artist, findings r1-slide-01.json: composed 6, crafted 5)
Fixed in one pass:
- Steam: the three shader tubes were replaced by 96 soft sprites (a canvas puff texture, SpriteMaterial, toneMapped false) along a rising CatmullRom curl from the shut cap's slot. Pure #FF2E88 to u 0.30, fading to near white by u 0.52, size 7.5 mm growing to about 37 mm, with jitter. Rigged as one 'steam-rise' fn: each puff runs along the curve (u0 + t/3.4) mod 1, so t 0 is the still.
- Chrome: the lavender half dome was replaced by a 3 m box kitchen seen only by the cube camera (now 512): a bright window with navy mullions behind the lens, coral upper cabinets, cobalt tile, a butter band, turquoise counter, navy lower cabinets for the dark band, a cream ceiling with a light panel, a checker floor. The flames stay visible to the cube camera. envMapIntensity 1.15. It now reads as polished steel.
- Top 40 percent: the window and sky were replaced by an upper wall of cobalt stacked glazed tile (texture pre-blurred so it reads slightly soft, about 1.4 m from the lens), plus a coral upper cabinet with a warm strip light and spot (the cabinet sits just above the frame). Type sits on that wall, seat 0.38.
- Camera: FROM [0.09,0.37,1.0] (was [0.07,0.25,0.80]), aim point [0,0.15,0] at px 820,905. The grate, the blue flame ring and the kettle base in contact are all in frame now. Grates rotated 0.32 rad.
- qa strike under texasaidocket.com: the pale cast-aluminium burner head's edge under the kettle. Fixed by making the burner head dark navy cast metal (0x2f3766). Foot wash a 0.52 h 170, site/src seat 0.58: the contrast warns are gone.
Renders: 4 (1: strike + contrast warns, 2: strike remains, 3: pass, 4: light patch moved, no visible change). qa WARN 0 fail 1 warn (SKY IN FRAME verdict, informational), value_register ok (vivid 0.77, grey mid 0.008, near black 0.002). Probe ok, changed_share 0.017.
Still weak: the window light patch painted on the upper wall doesn't show (its u range falls off frame or behind the seat wash), so the upper wall is an even soft cobalt tile field. The chrome's centre clips to a large white window reflection. The soffit is out of frame.

## Repair round (fresh artist, art_review.r1 + r2 critique: grate, flame ring, upper wall). Kettle, camera FROM/aim, type, copy, colours and curl untouched.
- Grates: rebuilt as sand-cast iron. Frame is one ExtrudeGeometry ring of bar (rounded outer corners, 1.4 mm chamfer bevel), fingers are extruded side profiles (8 mm bar, chamfered) arching to a flat crest at 33.5 mm so the kettle base (y 35 mm) sits on them. Material MeshStandard 0x363a56, metalness 0.3, roughness 0.86 + blotchy roughnessMap, pitted bump (repeat 40 on extrude metre UVs), no clearcoat. Burn wear as vertex colours (bronze / ash, noise-hashed) rising toward the crest (burn()). Feet in plain iron (no vertex colours, separate material so missing colour attribute cannot go black).
- Burner: lathed cast head with a ring of 24 dark port slots (InstancedMesh), lathed domed enamel cap with chamfered rim (matte 0x2a3158). The left burner shows ports clearly.
- Flames: the 30 overlapping additive tubes (op 2.0) replaced by 24 discrete tongues from the ports (outer blue tube op 1.7, r 4.6 to 1.1 mm, licking out under the base and up the wall to r 0.137 y 0.058) plus a short pale core per tongue. Same 'flame-i' fn rig.
- Upper wall: a coral upper cabinet (depth 0.22, six doors with inset panels and brass knobs, cream strip light at the front underside) seated by a binary search after the camera so its front edge projects at css y 22 (check throws outside 4..60). Tile blur 1.9 with a glaze highlight per tile. The painted window patch and the strip spotlight removed: the spot made a soft white blob behind the hook's right end (contrast fail 3.0 on dek).
Renders: 1 failed (cabinet check threw at -35, cabinet too deep), 2 (qa FAIL contrast 3.0 dek + rule warn: blob and crisp grout), 3 (warn 3.8 dek, blob fainter), 4 (qa pass, 1 informational warn SKY IN FRAME; value_register ok vivid 0.741, grey mid 0.013, near black 0.004). Probe ok, changed_share 0.0127.
Still weak: the flame tongues are soft ribbons rather than sharp cones at native size; the cabinet is a thin coral band at the top margin (reads as cabinet only at full size); the main burner's ports are hidden under the kettle; burn wear is subtle.
