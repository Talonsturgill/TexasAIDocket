# notes, slide 09 (PAST THE CITY LIMIT)

Concept 1 of `out/2026-12-16/briefs/slide-09.concepts.md`: from the left shoulder at 1.2 m, a two lane road leaves town
at late dusk; a blank-faced green city limit sign (legend 'none', no legible text) and the dark near Falcon (state off) sit
at the limit; the road bends on to one far Falcon whose lens is the accent (CH.accentMat on its one lens mesh, plus two
CH.lampGlow sprites in CH.ACCENT). Type low left over the verge and gravel shoulder, bottom anchored at y 1172.

Camera: fov 44, from [-4.35, 1.2, 0], aimed with CH.aim so the straight run's vanishing point lands on VP.
Light: deck key unchanged (az -70 el 14, sun to the left and a little behind the camera), deck sky v2watch.
Built: own road ribbons (asphalt-road, asphalt-shoulder, gravel-caliche, road-paint, lemon centre skip) along a
centreline that bends right past BEND0; K.make city_limit_sign, plate_reader x2 (CH.POLE), streetlight, cedar_elm;
TXT.ground grass, TXT.scatter grass, TXT.weather. FIG is {} and checked empty. Check throws if the far lens lands outside
the frame or under the type, and if the far head has other than one lens mesh.

## render 1
qa pass (0 fail, 2 warn: my console log, sky in frame), value_register ok (grey mid 0.027, vivid 0.83, near black 0.12).
Weak: far lens invisible (a smudge on the pink haze at 285 m); streetlight pole stands in the sign; grass reads as sparse
spiky reeds; top 45 percent is empty gradient sky.

## render 2
VP up to y 545, streetlight moved out of frame left (only its LED pool on the sign and verge), far lens to s 175, denser
finer grass, a cedar motte behind the far lens, fog x0.55. Lens still a faint dot; scrub scatter drew brown blobs; a tree
hid the near pole's panels; sign mint and flat.

## render 3
Far lens at s 150, glow sprites additive and untoned (sizes 16, 6.5, 2.6 m) so the gold point burns on the dark brush;
scrub removed for low cedar elms behind the lens; sign darker green 0x17573d glow 0.22; LED spot 620; asphalt gets its
own canvas map (plum aggregate speckle, polished wheel paths, crack seal). Lens now reads at 432 px. Weak: top third is
empty gradient sky; near pole small.

## render 4 (change)
Near Falcon moved to s 14.5 on the gravel just behind the sign so it rises into the sky; lens glow a step bigger.
Render 4 result: the pole now rises into the sky behind the sign, reads at 432 px; score about 8. Weak: spiky reed tufts.

## render 5
Near Falcon yaw 0.3 (dark glass toward the town). Verge grass swapped to three kit `pasture` blocks (season fall, h 0.55)
from x -6.5 outward; finer and denser. The near verge under the sign is now bare lit ground (the LED pool), and the
ground behind the type is quiet. A hard shadow of the near pole's panels from the LED spot lies on the shoulder.

## render 6 (change)
Short sparse scatter tufts (scale 0.22 to 0.42) in the pool under the sign, above the type.
Render 6 result: qa pass (0 fail, 2 warn: the FRAME09 console log and "SKY IN FRAME" verdict), value_register ok
(median L* 32.9, grey mid 0.014, vivid 0.836, near black 0.172). Self score 8.0. Stopped at the six render cap.

## still weak (for a rework)
- The upper right quarter of the sky is an empty violet gradient; the subjects all sit in a band y 180 to 700.
- The sign face is blank on purpose (legend 'none': the kit can only letter "CITY LIMIT" and the brief bans legible text);
  it reads as a green road sign but a little flat and CG.
- The LED spot casts a hard rectangular shadow of the near pole's solar panels on the left shoulder (about x 470-560, y 640).
- Verge tufts near the sign are still a little spiky; the pasture blocks further out read well.
- The far lens is about 25 px of gold at 1080; it reads at 432 px, but a critic may want it a step larger.
No chassis change needed.

# REWORK round (r1 critique, score 5.8: far lens read as a sodium lamp in trees; blank sign read as any road sign; sky too rose)

## rework render 1 (attempt 8 overall: baseline look, unchanged slide)
## rework render 2
- World WN: v2watch copied and lowered toward blue violet night (zenith 0x1d1a70, horizon 0x5a50b4, haze 0xc47cae, glow 0.75,
  stars 0.4, key x0.62, ambient 0x6a5ad0 0.5). Sign: kit city_limit_sign w 2.0 h 0.86 bottom 2.0, legend 'none', plus my own
  unreadable legend: rounded white letter blocks (5+4) on the main panel and a lower white-bordered green panel with 4+5 smaller
  blocks (CITY LIMIT suggestion), material 'sign-legend-sheeting' emissive. Near Falcon head scaled 1.7. Far Falcon moved
  to s 92, the cedar motte behind it removed, far trees culled within 110 px of it on screen (clearOf). Glow cut to a short
  bloom. Car CH.CAR added outbound (rotation PI), a warm white headlamp SpotLight up the road, red tail glow sprites (never gold).
  Check throws if the car covers the far lens on screen.
- Result: value_register REFUSED near black 0.285; main legend blocks hidden behind the sheeting's polygon offset; car at s 33 big.
## rework render 3
Key x0.8, ambient 0.62, exposure 1.1; main legend z 0.022; far pole s 80; car s 24. value_register ok (near black 0.204).
Car too big and cropped at the right edge, competing.
## rework render 4
Car to s 50 u 1.05: it now sits on the road just left of and below the far Falcon, leading the eye to it. Legend emissive 0.36,
narrower blocks. Far lens bloom washed pale pink (additive on rose).
## rework render 5
Lens: one additive bloom (2.2 m, 0.34) and two normal-blend gold cores (0.9 m 0.75, 0.5 m 1.0) so #E0956A holds its hue.
qa pass (0 fail, 2 warn: the FRAME09 console log, SKY IN FRAME verdict); value_register ok (median L* 25.4, grey mid 0.010,
vivid 0.852, near black 0.204). Self score 7.6.

## still weak
- The far lens is a small gold point (about 8 px at 1080, 3 px at 432); unmistakable at full size, faint at feed size.
- The far Falcon panels read as a small dark T against the rose seam, not yet a crisp Falcon silhouette at 432.
- Lower right road is a big quiet violet field; the legend blocks are a little chunky.

# REBUILD round (final pass, r2 critique 7.7: far lens too faint at 432; floating dark slab under the near pole)

## rebuild render 1 (baseline, unchanged slide): matched r2's description.
## rebuild render 2
- FAR_S 80 -> 60 (straight run, before the bend): far Falcon nearer and larger, lens at (919,496) at 1080, car check still passes.
- LED SpotLight castShadow false: the dark slab on the shoulder was the LED's shadow of the near pole's solar panels. Gone.
- Near pole stood at y 0.026 on the gravel ribbon face (it was sunk under the ribbon). Own contact shadow decal (canvas
  texture, violet 18,10,46, MeshBasic, polygon offset) falling east and a little away, cast by the coral key from the west.
- Lens glow: additive accent blooms washed pale pink on the rose seam.
## rebuild render 3
- Lens glow all normal blending in CH.ACCENT (holds the hue) plus a small additive white hot centre (0xfff6ea, 0.42 m).
- Contact shadow: round dark core at the foot plus a wide soft tongue east (L 4.5, W 1.6).
## rebuild render 4
- Outer accent bloom 10 m 0.3, 5 m 0.5, 3 m 0.75; contact core 0.92, W 2.0.
- qa pass (0 fail, 2 warn: FRAME09 console log, SKY IN FRAME verdict); value_register ok (median L* 25.8, grey mid 0.010,
  vivid 0.857, near black 0.202). Self score 8.2. Stopped at the four render cap for this round.

## still weak
- The far lens reads at 432 now as a gold point with a warm halo, but it is still a small target in the right third.
- The near pole's base flange is pale lilac (kit material); the contact shadow is soft and reads mainly at full size.
- The lower right road remains a large quiet violet field.

# FLOW REPAIR (flow critique: legend as white barcode bars at 432; flat pink and violet shoulder bands with hard seams)
Backup: out/2026-12-16/tmp/keep/slide-09.pre-flow.html. Render dir out/2026-12-16/work/flow-09.
- Legend: the letter blocks are gone. ROUND ROCK (main panel) and CITY LIMIT (sub panel) set as canvas textures in Archivo 600
  semi condensed, shrunk to fit 0.92 of the panel; colour a lamp side to cream gradient (236 to 190), emissive 0.12 via
  emissiveMap, alphaTest, polygon offset. Reads crisply at 432, not blown.
- Shoulder: 1.5 m chip seal canvas tile (plum speckle, oil patches) with bumpMap.
- Gravel: 2.4 m tiled canvas of shaded stones (lit face, violet shadow) on a fines bed, ribbon widened 0.3 m onto the shoulder
  and 0.8 m into the grass, ragged sine edges with loose spill, alphaTest 0.5; right side mirrored. Near pole raised to y 0.036.
- 1 failed render (legend overflow check threw), 1 good render.
- Gates: value_register ok (L* 27.1, grey mid 0.008, vivid 0.866, near black 0.173); layout_check --require exit 0 on a scratch
  run (out/2026-12-16/tmp/f09/run): slide 9 detail 0.40, accent 0.0030; print_ban clean; render prints SKY IN FRAME.
- Still weak: the nearest stones read a little like flat coins at full size; the far lens is still a small target.

# PANEL REWORK r1 (critique out/2026-12-16/tmp/panel/panel-r1-slide-09.json; render dir out/2026-12-16/work/panel2-09)
Fixes asked: far lens bloom read as a sodium streetlight (cut to a third, aim as a short forward cone, panels crisp); hard
vertical seam where the gravel meets the shoulder, cobbles larger than the dek letters; dark blur blobs behind kicker and counter.
## panel render 1: baseline, unchanged slide.
## panel render 2
- Lens blooms cut to a third (3.3, 1.7, 1.0, 0.55, 0.3 m in CH.ACCENT, 0.15 m white core). New forward cone: ConeGeometry
  (open, apex at the lens) aimed down the road at roadPt(FAR_S-10), additive. Result: pale pink wedge, aimed too level.
- Gravel tile 2048 px, stones at half scale (3 to 16 mm) x13 count, ragged edges with high frequency terms and row jitter,
  GV_IN 0.6. Result: a comb of horizontal streaks at the edge (alphaTest + mip at a grazing angle).
- Develop by hand (same as CH.develop) and seat only .tx-site and .src: the kicker and counter stand on the deep blue zenith
  without the chassis's dark blur seats. Chassis untouched.
## panel render 3
- Cone normal blending through an alphaMap ramp (holds the gold), shorter; edge low-frequency only. Lens too faint at 432.
## panel render 4
- Gravel tile: past the shoulder side edge it is opaque chip seal in the shoulder's own colour and speckle, fines bed grades
  from clay to that plum, stones bound to the band, so no alpha cut streaks; the edge is soft and ragged, no seam.
- Bloom opacities up (0.6, 0.9, 1, 1, 1, white 0.22 m), cone L 9 m r 1.5 m opacity 0.85 aimed at roadPt(FAR_S-9, 0.4, 0).
- qa pass (0 fail, 4 warn: canvas raster text ROUND ROCK and CITY LIMIT (the sign legend, a bitmap on purpose), the FRAME09
  console log, SKY IN FRAME verdict); value_register ok (median L* 28.0, grey mid 0.008, vivid 0.866, near black 0.157).
  Self score 8.3.
## still weak
- The far lens is a small gold point with a short beam; reads at 432 but stays a small target in the right third.
- The beam reads a little level (perspective) rather than plainly down onto the lane.
