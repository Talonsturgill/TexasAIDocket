# Technique library — the variety engine's palette

Named techniques the deck engine can actually execute, each with what it is for, what it costs,
and how it fails. **A technique is named in the dossier before any code is written**, and
`ledger/carousel/artwork.json` records what shipped so tomorrow cannot reach for the same one.

Two things this file is not.

It is not a menu to pick from at random. A technique is chosen because **this claim wants it**.
The dossier field is `why_this_technique`, and "it looked good" is not an answer to it. A
cartographic claim wants cartography. A claim about a quantity over time does not become one by
being drawn on a map.

It is not a promise that the engine will make it beautiful. Every entry below has a failure mode
recorded because somebody will hit it, and knowing the failure in advance is most of the craft.

**Everything here is deterministic per seed.** `TX.reseed(seed)` and `TX.rng(seed)`, seed derived
from the run date. `render.py` scans inline scripts and `qa.py` FAILS on `Math.random()`, because
a slide that draws differently on a re-render cannot be reviewed. A critic who asks for one fix
and gets a different drawing back has no way to tell whether the fix worked.

---

## ATMOSPHERES — fields, washes, weather

The ground a slide sits on. An atmosphere is never the subject. When it becomes the subject, the
slide has nothing to say and is dressing that fact.

**Big Bend dusk field** — `TX.fbm2` domain-warped over the dark base, warm at the horizon line,
cold above. The house atmosphere and therefore the one to be most careful with, because it will
read as the default. *Fails when:* the warm band reaches the frame edge, which turns a horizon
into a stripe. Peaks go above the fade, geometry goes through it.

**Caliche haze** — a low-contrast pale wash over the lower third, `TX.fbm2` at large scale with a
tight value range. Good under a figure that needs to sit on something without competing.
*Fails when:* the value range creeps and dry haze starts to read as humidity. Caliche haze is dust
hanging in hot air, not water, and the difference is the whole register.

**Heat shimmer** — horizontal domain warp increasing with height above the horizon, amplitude
under 6px. Reads instantly as Texas summer. *Fails when:* it touches type. Warp the field, never
the glyphs.

**Dust column** — vertical `TX.warp2` with a hard falloff, one column, off-center. For stories
about something arriving. *Fails when:* there are two. One is weather, two is a pattern.

**Norther front** — a hard horizontal value break with a soft gradient beneath, the cold side
above. The one atmosphere with a real edge in it, so it does structural work. *Fails when:* the
break lands on the vertical center and cuts the slide in half.

**Grain** — `TX.grainTile` at low opacity over everything. Not optional on a flat field: an
untextured gradient reads as an unfinished render on a phone screen. *Fails when:* the tile
repeats visibly, which happens above about 4 percent opacity at 2x.

---

## STRUCTURES — generative systems

Systems that organise a frame. Reach for these when the claim is about **many of something**, or
about a pattern rather than a quantity.

**Flow field** — particle paths advected through `TX.simplex2`. For movement, drift, transmission.
*Fails when:* the paths are uniform in length, which reads as hair.

**Contour set** — nested isolines from an fBm field, thinning outward. Excellent under a figure
because it carries texture without value. *Fails when:* line spacing goes below 3px at 2x and
moirés on the thumbnail. Always check the 432px thumb.

**Hachure field** — `TX.hachureField` slope and aspect strokes, or `TX.hachureFromGrid` when the source is already a grid. Reads as terrain without a single
colour, and it is the honest way to draw relief in one hue. *Fails when:* the slope source is
flat, which produces uniform strokes and looks like a texture swatch.

**Voronoi districts** — d3 Delaunay over seeded points. The natural shape for service territories
and anything partitioned. *Fails when:* it is used for counties. Counties have real boundaries in
`assets/geo/`, and inventing their shapes is a fabrication a Texan will spot instantly.

**Stipple field** — density-mapped dots, density carrying the quantity. Reads as engraving.
*Fails when:* the dot count is high enough to grey out, at which point it is a wash pretending to
be data.

**Grid decay** — a regular grid whose cells degrade across the frame. For "this used to be
orderly". *Fails when:* the decay is linear and reads as a gradient over a grid.

**Wire relief** — `TX.reliefShade` 2.5D relit heightfield, with `TX.reliefRect` and `TX.reliefDome` for the bounded cases. The workhorse for terrain that has to carry
a label. *Fails when:* the light direction disagrees with the slide's value structure, which the
dossier declares.

---

## CARTOGRAPHY AND DATA

**Every place on a map comes from the gazetteer.** Load `txgazetteer.js` before `txgeo.js` and
label places only with `TXGeo.mark`, `place`, `lake`, `river`, `riverPoint` and `route`. A typed
coordinate, a raw `d3.geo*` projection or an image-model map is refused by `map_check.py`, and a
label more than a few pixels from its real spot fails the render.

**Use `TXGeo` and never hand-place a Texas shape.** It is the same Albers equal-area conic the
website's map builder uses, so a slide and the site agree about where a place is. `tests/txgeo.mjs`
asserts the map is neither upside down nor mirrored, because Albers y grows northward and screen y
grows downward and neither library objects.

**County choropleth** — the 254-county mesh, one value per county. The most legible Texas frame
there is. *Fails when:* the scale has more than about five steps. A reader is matching swatches to
a legend, not reading a gradient.

**Single-county spotlight** — the state in silhouette, one county lifted in value. For a story
about one place. *Fails when:* the county is small and east, where 254 counties are dense. Add a
leader line to a label outside the mesh.

**Zone overlay** — ERCOT load zones over counties. **The mapping from county to zone must come
from a citable source**, and where it does not exist the slide says so rather than guessing, per
the law about publishing the size of what is not public.

**Line and node** — transmission as a path, substations as nodes. *Fails when:* the line reads as
a crack in the terrain. Give it a contact shadow with `TXCARVE`, or lift it in value.

**Dot density** — one dot per unit, placed inside the real county polygon. Honest and hard to
misread. *Fails when:* the unit is large enough that placement implies a location it does not have.

**Slope chart** — two points and a line, for one quantity at two times. Almost always better than
a bar pair, because the eye reads the angle. *Fails when:* the axis is truncated, which is a lie
told with a true number.

**The residual bar** — measured against modeled, with the gap drawn. **A bar, never a dial**, and
one hue at one intensity at every value. This is the grid watch's rule and it holds on a slide
too: a dial implies a red zone, and a red zone is a verdict the data cannot carry.

---

## DEPTH — the dimension bench

**`TX3D` is a software renderer on Canvas 2D.** Plan the camera arithmetically before rendering.
Compute the horizon y from the camera pitch and check the subject lands where the dossier says.
Eyeballing camera placement is how a mountain ends up in the bottom fifteen percent of the frame,
twice, before anybody works out why.

**Heightfield terrain** — `TX3D.heightfield` over an fBm source with fog. *Fails when:* the fog
start is inside the subject, which flattens the thing the camera came for.

**Parallax planes** — three to five flat layers at different depths, each with its own value.
Cheap, reliable, and reads as depth immediately. **Reach for this before a full 3D scene.**
*Fails when:* the layers share a value, at which point it is a collage.

**Extruded county** — one county polygon given thickness. The single most Texas-specific depth
move available. *Fails when:* the extrusion is deep enough to hide the shape, which is the only
reason the slide chose the county.

**Zdog scene** — vector 3D with rounded strokes, for a diagrammatic object like a transformer or a
cooling tower. *Fails when:* used for terrain, which it is not built for.

**SDF raymarch** — `TXSDF`, CPU signed distance fields. Expensive and worth it for one hero frame
per deck at most. *Fails when:* the step count is tuned for the full-size render and the thumbnail
gets a different surface.

**Material relief bench** — `TXBENCH.relief` in `txbench.js`, a height field lit by a raking key
with real casts, one of the two physical routes since 2026-10-17 (`prompts/carousel_studio.md`).
This entry did not exist until the weekly pass of 2026-10-30 found six decks between October 21st
and 30th meeting the same five failures at render, each queued separately. Every one below was charged by
the panel or the art director in at least two readings, and every cure is the one that cleared it.

- *Fails when a field of round objects is seen in plan.* No. 63 frame 3, 39 slotted weights in a
  case from straight above, read as clock or dial faces to the art director twice, through two
  repairs, and frame 5's discs in grooves read as a UI slider to the round 3 craft judge. A disc seen
  face on has no thickness to show and no cast to throw. Give round objects an oblique camera
  (no. 63 rebuilt frame 3 as a `txthree` oblique on a desk and it held), a visible edge, and a key
  low enough that each casts across its neighbour. (queue relief-of-round-objects-reads-as-dials)
- *Fails when the relief is a plate on a ground.* No. 59 frame 6 read as a dashboard card in all
  three rounds at a cast fraction of 0.038 to 0.041 against 0.257 on the frame beside it, and
  no. 60 frame 2's top chamfer read as a tray edge. The plate is the ground: full bleed, no border,
  the measured pieces standing proud enough to cast, a groove cut with one lit and one shadowed
  wall. `print_ban` fails a relief whose casts fall under its measured floor, and its message says
  the same. (queue relief-plate-reads-as-a-tray)
- *Fails when a count of identical units is seen in plan, and the cast is not the cure.* No. 73's
  two count reliefs, 64 steel and 8 black tray fronts on frame 3 and 860 cells with eight raised on
  frame 7, read as a keyboard, a chart or a waffle to all three judges in all three rounds at cast
  fractions well above `print_ban`'s floor, and tripling the raised cells' height did not move it.
  The planner chose the plan because the doctrine said "parallel projection for any quantity". The
  census in `knowledge/carousel/audits/2026-11-10-plan-relief-census.json` (a word match, so a lower
  bound) counts plan reliefs since October 17th charged as a chart-like object at 22 of 53, against
  21 of 136 spatial frames. The judges' cure, on both frames: "a raking three quarter camera with one
  flood pooling on the eight", the way the same deck's frame 9 counted its towers and was praised.
  Keep the projection parallel and turn the camera: an axonometric `txthree` frame with an
  `OrthographicCamera` (`N.ortho` in `assets/js/deck/2026-09-23-gensetyard.js`), or units in one row
  at one depth facing a perspective camera. Keep the plan relief for things flat in life. (queue
  relief-plate-reads-as-a-tray, repeat 3)
- *Fails when a county is a card on a table.* No. 62 frame 2 was the top ranked defect in all four
  rounds. Height noise cast camouflage blotches under a 10 degree key, tiled albedo read as a
  mosaic, and a tight crop cut off the casts that fell east. Grain goes in the albedo only, the
  camera rakes or turns oblique, the neighbouring counties sit one value below, and the pool lands
  on the place. Leave casting room on the lee side of the crop. (queue county-relief-reads-as-a-card,
  the doctrine half; the bounds helper is a TXGeo change and stays open)
- *Fails when tooth is put in the height.* No. 56 frame 2 and no. 60 frame 7, fine height noise
  under a key below about 15 degrees broke into leopard print and worm-like speckle that critics
  read as leather, and cleared both times only when the height went flat and the marks moved to
  the albedo. (queue relief-height-noise-blotches-under-low-key, the doctrine half)
- *Fails when a ground mark meanders.* No. 61 frame 9, tar cracks drawn as random walks read to two
  pixel critics and the art director as cast shadows or roots. Straight saw cuts and stripes read
  correctly. A mark at feed scale is straight or angular and stays lighter than a cast. (queue
  random-walk-texture-reads-as-shadow-or-roots)

**Three.js bench** — `txthree.js`, GPU through SwiftShader, and since 2026-09-23 the surface of at
least six frames of nine (ILLUSTRATION_SYSTEM.md, THE RENDER). *Fails when:* it is used because it is
impressive rather than because the claim needs it, which the `why_this_technique` field exists to
catch. (This entry said "budget one slide" until 2026-10-03, which THE RENDER replaced.)

---

## THE GROUND AND THE SUN — what every rendered frame inherits (2026-10-03)

Three engine defaults a frame gets without asking. Each answers a defect the judges named across a
week of decks, each is measured in `examples/ground-proof/`, and each has an opt out for the frame
that has a reason.

**A worn ground** — every `TXT.ground` surface carries wear in its own shader, in WORLD space so the
6 m texture tile never repeats: value drifting at 11 and 41 m, each concrete slab a shade of its
own pour, grime along the saw cut joints, sparse clusters of oil stains on concrete and asphalt and
damp on caliche and dirt, straw against green and the odd dusty bare patch on grass. A stain has a
soaked, ragged edge and a darker core, and fades out far off where it would shimmer. Off with
`wear:false`, which takes the marks and grit off that ground too and draws it as it was before the
wear existed; `wear:'interior'` keeps a floor clean of oil (and is what `TXT.interior` passes);
an object of amounts tunes it (`{ macro, slab, joint, stain }`). A joint's grime is filtered to the
pixel it falls in, so far slabs keep their joints without breaking into dotted hairlines.
A deck's OWN pad wears where something stands on it: a plane that is flat, faces up, covers 30
square metres or more, is matte and opaque and receives shadows takes the marks and a slow drift of
value, and the full wear of a surface when the deck names it (`mesh.userData.txSurface = 'concrete'`).
`mesh.userData.txWear = false` keeps a plane exactly as the deck made it. The ground never wins a
depth tie: a pad, a plane or a kit road laid at its height draws over it, where the two used to
fight in stripes along the edge they share. *Fails when:* the pad is a box lower than 25 cm, where
the contact and the mark still go to the ground beneath it. Lay a pad as a plane, or as a
`TXT.ground` at its own height (`y`). A thing sunk only a few centimetres to hide it can show
through the ground far off, so sink it 10 cm or more.

**The receiving surface** — `TXT.contact` now marks the GROUND as well as darkening it: a dirt band
broken by noise around the thing's BASE (the bottom slice of the model, so a pole's foot and a
tree's trunk, never its crossarm or its crown), scaled to that footprint. A vehicle (the kit's, or a
chassis model named van, truck, trailer, bus, car) also drips oil under its body, between the wheels
and most of it at the engine end, and polishes two tyre tracks fore and aft. Grass thins where things stand. On a hard ground, a thing at least
35 cm across gets patchy grit at its base; a vehicle and a person never do. The 24 marks nearest
the lens are drawn, laid when the frame renders, so a ground built after the contact still takes
them. `TXT.contact(R, obj, { dirt:false })` opts one object out, `grit:false` keeps its grit off,
`vehicle:true|false` overrides the guess, a number for `dirt` scales it. The band scales with the
footprint all the way down, a van's a third of a metre and a vial's a couple of centimetres, and a
mark stays on the surface at its own height. A thing with no ground under it, standing on a sill, a
ledge or a dock OUTDOORS, takes its mark on that surface's top face, and a sill `TXT.weather` has
grimed keeps its grime under the mark. *Fails when:* the thing stands
indoors on a desk or a bench, which is deliberate, since a ring at a monitor's foot reads as a
stain and not as weather.

**A sun's shadow** — PCSS replaced VSM as the default. The shadow is sharp where a thing touches the
ground and widens with the distance from what casts it, as a real sun's does, and it can't bleed
light the way a variance map did (no. 41's fibrous carton column). A rig's `radius` is now its
SOFTNESS: 6 is the nominal low sun, 3 a high noon, 22 an overcast. Inside the shadow box a frame
sets, every shadow keeps its full strength, and a caster longer than the box has its shadow fade
out just past the box's edge rather than stop in a straight line (the engine widens the box by the
fade's margin). A lamp's shadow never fades. `TXT.setup(c,
{ shadows:'vsm' })` or `'pcfsoft'` restores the old modes. The filter never runs narrower than the
map can draw (1.5 texels, rising to 3 where a texel covers several pixels), and the widest
penumbra is 10 texels, which is what keeps a frame of a thousand pebbles inside the render budget.
A penumbra carries a fine grain at full size and never a hatch or a speck: the filter turns on
white noise, a penumbra wider than 3 texels takes 48 taps, and a pixel the first nine taps put at
an edge is always filtered (the first cut drew
speckled columns, hatched strap shadows and lit specks along thin casters, and a blind grader
named each one). The grain is still there to find: a blind grader marked no. 41 frame 1 down for
"grainy, dithered" halos where the van's roof and load bar shade the cartons.
*Fails when:* the shadow box is too small for the subject, which now shows as a fade rather than a
line, but still shows: size it to the subject with `shadowSize`. A low sun grazing along a low kerb
draws its sliver of shadow as a fine dark line. A soft band of shade VSM laid across a wall where
depths meet in the light's view was its blur and not a shadow, and it is gone (no. 38 frame 5's
classroom wall, which a blind grader preferred with it): a frame that wants a gradient on a wall
lights the wall for it. A thing a few centimetres off a surface now casts a crisp shadow on it, as
it would in sun, and a crisp shadow shows every step of what it crosses: no. 41 frame 6's wall
shadow takes a tooth at each carton top, which VSM's blur hid and a blind grader marked down. Small
shadows VSM bled away come back too, a hub's crescent in its own wheel, a door post down a bay, so
a part that will catch one wants enough model to carry it. **A sun's shadow starts at its caster's
foot:** the engine caps the sun's `bias` at 2 cm. three.js reads `bias` as a fraction of the shadow
camera's depth, so the rig's -0.0004 had grown to 6 cm at a `shadowFar` of 160 m and 32 cm at 800 m,
and PCSS's sharp foot showed it as a thin lit strip, under no. 41 frame 4's barrier and no. 37 frame
4's bar. A frame that sets its own `bias` is held to the same cap, and a small camera keeps the
rig's. *Fails when* a part juts a centimetre or two past what holds it: the cap gives that part its
shadow too. No. 37's louvre blades stand 2.3 cm proud of their frame, and under its dusk sky their
ends lay blue violet specks down the jambs. 5 mm put them on frames 1 and 6 and a blind grader
marked both down. 2 cm halves frame 6's, which a grader still marked down, and leaves most of
frame 1's. They shrink as the bias grows and grow on a finer map, as a shadow does and acne
doesn't. Model the part inside its frame. A larger cap lifts the feet again.
**A spot's bias is not a sun's.** three.js adds `shadow.bias` in the shadow camera's own depth,
which for a SpotLight is perspective and crowded toward the near plane: -0.0004 at `near` 0.1 is
about 4 cm at 3 m, and a thing smaller than that loses the start of its shadow. No. 40 frame 4's
vial under the window spot cast nothing at all through VSM and casts a shadow that starts a few
centimetres off its base through PCSS. Measured on that frame: `bias` -0.00002 with `normalBias`
0.003 seats the shadow at the base. Set a spot's bias near zero and take the acne out with
`normalBias`, which is in metres.

**The render clocks** — `render.py` waits 45 s for a slide's load event, which comes only after
the module's synchronous work (the scene built, the shaders compiled), and then races
`renderReady` against a 30 s timer inside the page. The report carries `load_ms` beside
`render_ms` (2026-10-03), because 09-29's frame 1 loaded at 43.8 s on main, 1.2 s inside the limit,
and nothing said so. Most of that was one kit painter: a canvas `filter` pays for the whole clip on
every draw, and the genset weathering drew a few hundred streaks under `blur(1px)`, 34 ms a stroke,
29 s of the frame. Draw the strokes on one layer and filter that once (it loads in 11 s now).

---

## SURFACE AND MARK

**Engraving** — `TXENGRAVE` white-line intaglio. Formal, archival, and the right register for a
statute or a filing. *Fails when:* the line density fights the type. Engrave the ground, not the
message.

**Wind-worked carve** — `TXCARVE` surfaces with two-part contact shadows. The contact shadow is
what makes a thing sit on a surface rather than float above it. *Fails when:* the shadow is one
part, which reads as a drop shadow and cheapens the whole frame.

**Post-processing** — `TXPOST` film-grade grade and bloom over a finished canvas. Last step, never
a rescue. *Fails when:* it is used to fix a value structure the composition never had.

**OKLCH palette** — `TXC`. Derive every colour of a deck from the story's own region, and name the
source in the dossier. Perceptual lightness is why palettes here hold their value relationships
when hue changes, which hex arithmetic does not.

**The reserved red.** `--flag-red` is for genuine urgency only, meaning an open comment deadline a
reader can still act on. Nothing else in the system wears it. A reservation with a duplicate is not
a reservation.

---

## TYPE AND CAROUSEL MECHANICS

**`TX.fitText` for display type**, never a hand-guessed size. The slide is 1080x1350 and it will be
read at 432px wide in feed.

**Everything is checked at the thumb.** A slide that only works at full size does not work. The
pixel critic reads both, and the thumbnail is the one a reader actually sees.

**`TX.svgPlate` measures the laid-out text** and draws the plate behind it. Never hand-size a plate:
the measurement is the point, and a plate sized by eye is a plate that clips on the one deck where
the headline runs long.

**Knockout labels** — `TX.canvasLabel` for a label that must survive over busy terrain.
*Fails when:* the plate is opaque enough to become a box, which is furniture. Aim for the least
plate that keeps the type legible.

**The footer row wash** (2026-10-15), the default way to seat the footer row, the source line and
the site line, over a dark ground that has edges in it. A chassis's `post` step carries it in place
of the copied bottom veil that peaks in the margin under the type (`ILLUSTRATION_SYSTEM.md`, "What
still fails", has the computed figures):

```js
/* the footer row wash: full width, darken only, at full strength from the top of the footer row to
 * the foot, feathered above it over the same depth as the margin below it. Every length is read off
 * the laid-out furniture; the frame passes the alpha, and the chassis holds it under the 0.55 line
 * deck_chassis.py draws between a wash and a plate. */
var f = document.querySelector(".tx-site");
if (f && o.footWash) {
  var r = f.getBoundingClientRect(), feather = N.H - r.bottom, a = Math.min(o.footWash, 0.55 - 0.01);
  var w = cx.createLinearGradient(0, r.top - feather, 0, N.H);
  w.addColorStop(0, "rgba(5,6,9,0)");
  w.addColorStop(feather / (N.H - r.top + feather), "rgba(5,6,9," + a + ")");
  w.addColorStop(1, "rgba(5,6,9," + a + ")");
  cx.fillStyle = w; cx.fillRect(0, r.top - feather, N.W, N.H - r.top + feather);
}
```

It reads the footer's position off the DOM, so a chassis that moves the furniture moves the wash.
It holds its strength across the row the type sits in rather than spending it below the type. Use
the deck's own ground colour for `rgba(5,6,9,...)`, and the alpha the frame's contrast needs, which
`panel_ready` measures.
*Fails when:* it is answered with a patch behind one element (`N.knock`, a blurred rect at 0.82),
which the judges read as a plate on nos. 48, 50 and 51; or when the alpha it needs is at the cap,
because then the ground under the footer is too bright for any wash and the fix is the art under it.

**Safe margins.** Nothing important inside the outer band. LinkedIn crops, and the crop is not
announced.

**Slide 1 is the whole decision.** It is the only slide most people see. Give it the strongest
technique in the deck and the shortest line, four to seven words per the brevity principle.

**Nine different jobs.** If the nine dossiers could be produced by filling in one template nine
times, the deck is one drawing nine times, and `bespoke_check.py` will say so in a number after the
fact. `dossier_check.py` catches it before anything is drawn, which is where it is cheap.

---

## COHERENCE — the art varies, the frame does not

This section is in tension with everything above it, and holding both at once is the craft.
`bespoke_check.py` demands the nine DRAWINGS differ. This demands the FRAME around them does not.
A deck that breaks the first rule is a template. A deck that breaks the second is not a
publication, it is nine posters that happened to arrive on the same day.

**The measurement that produced this section.** The first two decks this product shipped:

| | slides | slide counter | furniture type sizes on every slide |
|---|---|---|---|
| 2026-08-16 | 8 | **none anywhere** | 24px, 25px |
| 2026-08-18 | 9 | `01 / 09` on all nine | 24px, 25px |

Both were green on every gate that existed. A reader following the account got a numbered nine
part deck one day and an unnumbered eight part deck the next. The type furniture held by accident
rather than by rule, and the numbering did not hold at all.

`scripts/carousel/coherence_check.py` now measures this. What it enforces:

- **The counter spine is all or nothing, then correct.** Number every slide or number none.
  Numbering some is a missing slide as far as a reader can tell, and a counter promising a total
  the deck does not deliver is an untruth printed on the page in the reader's own arithmetic.
- **Some type size appears on every slide.** The kicker, the counter and the source line are the
  deck's furniture and they do not get redesigned per slide.
- **No two slides lead with the same line.** Two slides saying one thing is one slide.

**What it deliberately does NOT gate, and why that matters as much.** Display type sizes vary
wildly across a good deck, 132 and 112 and 66 on one, 92 and 82 and 78 on another, because
`TX.fitText` fits each headline to its own box, which this file requires two sections up. A gate
on that would have failed both shipped decks for doing the right thing, and would have pushed the
next run toward hand-sized type. Colour count is left alone for the same reason. **A gate that
fires on correct behaviour gets switched off, and then it protects nothing.**

---

## READABILITY — the reader is giving this two seconds

A slide is read at 432px inside a scroll. It is SCANNED, not read, and the most common way a deck
fails is not ugliness. It is a slide that is a paragraph set in a large face.

- **Sixty five words is the ceiling and it is a backstop, not a target.** The shipped decks run a
  mean of 28.6 and 35.2 words a slide with a heaviest slide of 54, so the ceiling fails on
  regression rather than on good writing. If a slide is near it, the slide has two ideas in it.
- **One idea per slide.** The tell is the claim count. A slide citing five or more claims is
  usually an argument that wants two slides, and the gate warns on it rather than failing,
  because a summary slide legitimately gathers many.
- **The opening line is four to seven words.** Slide 1 is the only slide most people see. Every
  word past seven is a word spent before the reader has decided to stay.
- **Read every slide with the images off.** If the strings alone do not carry the decision, the
  art is doing work the copy should be doing, and the art disappears on a slow connection.

---

## ENGAGEMENT — the unit is the swipe, not the slide

A nine slide carousel is not nine slides. It is **eight decisions to swipe**, and each one is made
in about a second on the strength of what the slide just did. Pretty is what stops the scroll.
Owing the reader something is what moves them to slide 2.

**Every slide except the last must end owing the reader something.** Four ways to build that debt,
and they rotate like everything else here.

- **The open loop.** Name the thing and withhold the number. "The schedule gives each block a
  length. It never says which block follows the morning." The reader swipes to find out what does.
- **The withheld actor.** Name the decision and not who made it, then land the decider next.
- **The turn.** A slide that reverses what the previous three built. Best placed at 5 or 6, which
  is where attention sags, and it is the single most reliable way to rescue a middle.
- **The counter-image.** Every claim in this record has one, and it is usually the most
  interesting thing on the page. The award is not a running machine. The robot is built in Austin
  and starts its shift in Illinois. **Put the counter-image on its own slide.** A deck that only
  argues one way reads as promotion, and this record's whole standing is that it does not.

**The value arc.** Nine slides at one brightness is a deck nobody remembers, however good each
frame is. Plan the deck's value structure across the SEQUENCE before any slide is coded, and give
it one deliberate inversion, the way 2026-08-16 put a single paper slide at position 5 in an
otherwise dark deck. The inversion is what a reader remembers the deck by.

**Judge the strip, never the slide.** The contact sheet is the real design surface, because it is
how the flow critic sees the deck and how a reader's memory stores it. A deck can be nine strong
frames and a weak strip. Open the contact sheet before the pixel critics, not after.

---

## SUBJECTS — the illustration system (2026-09-11)

Everything above this line is a SURFACE: what a frame is made of. Nothing above it is what a
frame is a picture of, and after twenty one decks the judges' finding was that the frames were
surfaces with a headline on them. These entries are subjects. `knowledge/carousel/ILLUSTRATION_SYSTEM.md`
is the doctrine, `examples/figure-bearing/` is the demonstration, and every one of these is a
library under `assets/js/`. **Every frame names one of the ten layouts and one drawn subject
before it names a surface.**

**Scene bench** — `TXSCENE`. A camera at eye height over a ground plane with a horizon, one
declared light, objects placed at TRUE SCALE in metres with ground shadows cast from that
light. The structural cure for "an object in a void": a thing stands on something, at a size,
beside something whose size the reader knows. *Fails when:* the subject is placed at a
distance that leaves it 30 px tall on a phone. Bring it in until it owns its rect.

**Figures** — `TXFIG`. People as pictograms, eight head canon, eleven poses, hats and held
things, a front view for counts, seeded crowds. A figure gives every object beside it a size
and turns a statistic into a count of people. *Fails when:* figures and furniture share one
grey in the twin and merge into a mass, or a figure is placed where the claim has no person.

**The catalogue** — `TXOBJ`. Forty four Texas objects at true scale, buses to the Capitol,
pump jacks to a dais, with `wire` and `fence` helpers. `examples/objects/catalogue-*.jpg`
shows them all beside a person. *Fails when:* an object is used as a symbol rather than a
subject (a small pump jack in a corner is clip art; a pump jack at 7 m filling the frame is a
picture), or when a subject not in the catalogue is drawn as a slab instead of in parts.

**The render** — `txthree.js` on `three.module.min.js`. The deck's one HERO OBJECT modelled
once as geometry in the chassis, a real PBR material, one rig, a soft shadow onto a ground it
touches, finished with the `txpost.js` grade. The surface of every frame, and at least six of
nine go through it. (**The print, `TXINK.print`, is DELETED** on the owner's instruction of
2026-09-23: *"delete that fallback bullshit look, make it impossible for me to have to tell u
this again."* Its screens were the faded look. `print_ban.py` fails the build if it returns.)
*Fails when:* the object is a primitive where the story needs a made thing, the rig changes
between frames, a quantity is drawn in perspective, or the type sits on a busy part of the
render.

**The ten layouts** — `TXLAYOUT`. FULL_BLEED, SPLIT_HORIZON, TYPE_AS_OBJECT, OBJECT_AND_CAPTION,
DIAGRAM, GRID, DOCUMENT, MAP, CLOSE_CROP, FIGURE_SCALE, rotated under the rule `TXLAYOUT.check`
holds. This entry said "no two frames in a row share one and at least five appear" until
2026-09-18, which was the mandate the 2026-09-16 rebalance replaced with continuity, and a
technique library stating a superseded rule is worse than one saying nothing, because a session
reads it as the current one. *Fails when:* the sequence is not checked before the dossiers,
which is why `TXLAYOUT.check` runs in Node before a dossier exists, and when a layout is
declared and the rect it names turns out to hold a plate, which is what `layout_check.py`
measures.

---

## HOW TO CHOOSE

In order.

1. **What is the claim?** Cartographic, quantitative, sequential, or about a physical thing.
2. **What did the last decks use?** `ledger/carousel/artwork.json` holds the exclusions. No two
   decks alike is ledger-enforced, not a preference.
3. **What does this story's own region look like?** A Panhandle story and a Gulf story should not
   be able to swap palettes.
4. **What will it look like at 432px?** Decide this before writing the code, not after the critic
   says so.
5. **What is the failure mode above, and what is the plan for it?** That plan is an acceptance item
   in the dossier, which is what the pixel critic grades against.

**When two techniques both fit, take the one that is harder to do well.** The engine is a harness,
not a template, and the deck that stops a Texan scrolling is not the one that played it safe.
