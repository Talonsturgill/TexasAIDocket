# notes-06, frame 6 "At least twice, operators acted on it" (c19)

## Concept (concepts file: runs/carousel/2026-12-30/briefs/slide-06.concepts.md, pick 1)
Big red cast handwheel on a steam gate valve in a sunlit pipe alley, eye level, three quarter from the right, rim bleeding
off the right and bottom. A stuffed tan leather work glove (cobalt canvas cuff leaving the frame left) grips the far left
rim from behind, its four fingers curled round the inner edge onto the front face so they face the lens. Exactly
FIG.alerts_acted blank signal pink tags hang on twisted wire from the top of the rim.

## Camera, light, world
- WC = [0, 1.25, 0.755] (wheel centre), RR 0.25, rr 0.023. Camera YAW 30 deg right, DIST 0.8, eye +0.12, FOV 40, CH.aim puts WC at (690, 1100).
- Key az -62 el 40 (TXT.deckRig on a bespoke deck), shadow box 3.2 m at 4096, normalBias 0.004.
- World: TXT.deckWorld() (v2win) with zenith 0x1a46b4 / horizon 0x86bdf0 so the type sky is cobalt; TXT.ground concrete.
- Background: sleeper pipes (coral, teal, yellow, jacketed) at z -2.4 to -4.3, oxide rack at z -24 with tiers 2.6/3.8, refinery_skyline at -320.

## Build
- Valve: K.make('gate_valve', {wheel:false}) rotated x +90 (stem to +z), CH.M.iron recoloured 0x3f5f95, CH.M.steel darker.
- Wheel rebuilt: torus rim with painted colour + roughness(G)/metalness(B) canvas maps (chips, rust halos, bright wear bands), five dished tapered lathe spokes (SPOKE0 54), hub lathe, hex nut, brass helix thread to the stem top.
- Glove: K.sdfMesh signed distance field in the rim frame at GRIP 164 (u out, v along rim, w toward lens): 4 tapered finger polylines wrapped round the rim with joint creases, metacarpal capsules, knuckle spheres, knuckle strap, thumb round the outer edge, rim subtracted from the field so it presses into the palm. Vertex colour: tan cowhide, grime at the rim contact, in the creases and at the fingertips. txSurface 'skin' (grain).
- Cuff: lathe 0.6 m with folds, canvas weave map, leather binding torus, seam tube.
- Tags: TXT.roundedBox 54x90x4.5 mm, accent physical material (emissive 0.32), brass grommets both faces, wire twist round the rim (TAGS_AT 77, 103).
- Checks that throw: FIG keys, tag count vs FIG, accent colour only on FIG.alerts_acted meshes, rim leaves frame right and bottom, wheel taller than a third of the frame, each tag centre in frame and below the type, cuff end outside the frame.
- Motion: TXT.act swing on both tags (periods 2.3, 2.9), five steam puffs (fn) rising off the far rack. Probe: ok, changed_share 0.0265.
- develop(): drawImage, furniture seats (.kick .count 0.45, .tx-site 0.62, .src 0.6), hook+dek seat a 0.42 fade 160; TXT.film then TXDECK.finish.

## Renders
1. Glove at near side 2 o'clock: blob, rack behind dek (qa strike). 2. Glove at 125 deg from front: dorsum only, thumb horn, contrast fails.
3. RR 0.25, bigger glove: still a mitten. (two failed renders: tag off right edge, cuff ending in frame)
4. Grip reversed (hand behind the rim, fingers curl onto the front face): reads as a hand gripping. qa fail on site line struck by edge.
5. Cobalt sky, stronger furniture seats, cobalt cuff, tighter fingers: qa WARN only.
6. Creases + grime on fingers, canvas weave cuff, key moved to az -62. qa WARN (dek worst point 4.2, c19 4.5), value_register ok.

## Still weak
- The glove still reads a little toy: sausage fingers of near equal size, no stitched seams, thumb shows as a small horn at the wrist.
- The hook/dek seat reads as a soft dark block in the sky.
- Big pale jacketed pipe end behind the glove is plain; spoke casts on the valve body are faint.

## Rework round (r1 findings: critique 6.4, gates-r1 contrast 4.2 dek / 4.5 c19)
Findings fixed in one pass: gripping hand and cobalt sleeve removed (no body at all now); brief's fallback built,
an empty stuffed pair of tan leather work gloves thrown over the rim's top; rim chips reworked; tags rebuilt as
manila shipping tags; wheel turned off square; fresh grease on the stem; seat alphas up.
- Gloves: one flat silhouette per glove (4 finger capsules, thumb, palm rbox, flaring canvas cuff) with a pillowed
  thickness, folded over the rim tube by a torus-frame map (front hang toward the hub, half turn round the tube, cuff
  down the back). Knuckle creases varied per finger, palm creases, welt groove with thread-coloured dashes, raised
  cuff seam, darker worn shine on palm and finger pads, blue canvas cuff with cream stripe. G_AT [95, 121], both m=1,
  glove 0's thumb lifted (lift 0.019) to lie over its neighbour. K.sdfMesh at 1.6 mm, added with TXT.add in a group at WC.
  Check throws if either glove centre is out of frame or above the type.
- Rim: chips 950, crowded at v near 0 (outer face) and inside the wear bands, bright bare iron (metal in B) with a thin
  rust halo (ring 1.18); cast parts only 26 small chips. Wear bands moved to visible arcs.
- Tags: ExtrudeGeometry shape with clipped top corners and a hole, 1.3 mm card + bevel, subdivided sides so the curl
  and twist bend it, a lighter pink reinforcing washer both faces (washer is 0xff76b0, so the exact-accent check
  still counts only the two cards), hanging in front of the rim on a wire loop. TAGS_AT [72, 151].
- SPOKE0 47 (turned off square). WC_PX y 1150 (wheel lower so the gloves clear the dek seat). Zenith 0x163da2.
- Seats: hook/dek a 0.5 fade 170, .src 0.74, .tx-site 0.78 (site line was struck by an edge at SPOKE0 47 until 0.78).
Renders this round: 5. R1 qa FAIL site line strike, gloves quilted-gold; R2 pass, material toned; R3 gloves spaced,
wheel lowered; R4 thumbs outward/lifted, tag moved; R5 finger creases varied. Final: qa WARN only (SKY IN FRAME
verdict, fails 0), value_register ok (vivid 0.509, grey mid 0.032, near black 0.008). Probe ok, changed_share 0.0299.
Still weak: the gloves' fingers are a little even and rubbery (stuffed toy feel); the left tag hangs over the red rim
so its lower half is pink on red; gloves read slightly ochre-gold under the key.

## Rebuild round 3 (r2 critique 6.9; showrunner: drop the gloves, wheel is the whole picture)
Concept: THE WORN WHEEL. No gloves, no person. Previous glove slide kept at out/2026-12-30/work/slide-06.r2-gloves.html.bak.
- Camera: YAW 24, DIST 0.72, EYE +0.16, FOV 40, WC_PX [560, 1225]. Rim bleeds left, right and bottom (check throws if
  fewer than two edges, if the rim top runs into the type, if the wheel is under 0.55 of frame height, if a grip band
  centre or a tag is off the visible arc).
- Light: deckRig key az -58 el 36 (raking the rim top).
- Enamel: new per texel wheelMaps() (periodic value noise, flipY false so canvas y = torus v): colour, ORM (R clearcoat,
  G roughness, B metal), bump height. GRIPS [[45,62],[80,102],[124,141]] polish the outer and front face to bright
  bare iron (metal, streaks along u, rust pits), rust halo ring where paint lifts, chips crowded on the outer edge, dirt
  inside and behind. txSurface false on enamel (own bump). Cast spokes get chips only.
- Stem: brass helix kept; dark glossy grease tube in the thread root on the outboard 70 percent, grease collar and beads
  where it ends, grease ring at the nut.
- Tags: 48x80 mm, TAGS_AT [70, 114], hanging inside the wheel over the blue valve body; emissive 0.14 so pink holds.
- Motion unchanged: two tag swings + steam puffs.
Renders: R1 (attempt 14) rim top into type; R2 (15) grip band off frame; both failed renders, not counted.
R3 (16) OK: qa WARN (dek worst 4.2), vr ok. Wear reads; grease hidden near nut; right tag washed pale; spokes plastic.
R4 (17): grease moved outboard, enamel darker and less clearcoat, tag emissive 0.14, seat a 0.56. qa WARN sky only, vr ok.
R5 (18): spoke roots buried in a rounder hub boss (spokes start at r 0.018), nut and stem moved out, finer thread
  (helix r 0.0185, tube 0.0024, core 0.0163). Grease in the root was hidden by the foreshortened crests.
R6 (19): lengthwise grease smear along the crests on the side the lens sees (PHI 52 deg) with beads, so the dark line reads.
R7 (20): grease browner and less mirror-like, smear thicker. Final: qa WARN (SKY IN FRAME verdict only, fails 0),
  value_register ok (vivid 0.549, grey mid 0.020, near black 0.010). Probe ok, changed_share 0.0354.
Successful renders this rebuild: 5 (attempts 16 to 20); two failed renders (14, 15) not counted.
Self score 7.8. Still weak: the cast spokes are smooth glossy red with little wear or casting texture; the far orange
rack and teal pipes cross behind the rim top and compete with it; the hex nut is a plain flat shaded hex; the stem tip
sits under the footer wash at bottom left. Next fix: rough cast skin and grime at spoke roots, push the far rack lower
or soften it, chamfer the nut.
