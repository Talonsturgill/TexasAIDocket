# Frame 4 notes (THE MEMORY), first artist

## Concept (concepts file: out/2026-12-16/briefs/slide-04.concepts.md, pick 1)
A continental crosswalk seen from about pole-top height (3.4 m), 7 m back from the first bar, looking up the ladder.
FIG.retention_days fresh thermoplastic bars (kit `crosswalk`, wear fresh), then EXTRA = 4 illustrative bars passed as `bare`
(removed: ghost in grinder scar), far curb, parkway, limestone walk, mown lawn, five live oaks, a streetlight, the silver
blue sedan (CH.CAR) waiting nose-on at the right edge in the far lane. Accent absent. Type bottom left on empty asphalt.

I moved off the brief's 0.4 m camera on purpose: at 40 cm the ladder compresses so hard that bars 4 to 7 are a few px tall
and the ghosts vanish into the horizon, so the count can't be read at 432 px. At 3.4 m, 44 deg fov, bar 0 near edge aimed
to screen (600, 850) with CH.aim, all seven fresh bars and four ghosts are countable.

## Camera and light
- local frame: u along the ladder, v across; F = sun bearing turned TURN = 38 deg; everything placed via `place()`.
- CAM [-7, 3.4, 0.6] (u,y,v), fov 44, CH.aim of [0.6, 0, 0.2] to (600, 850).
- key az -70 el 11 via TXT.deckRig(..., { light: KEY }), rigSpec(W, 22, 4096); CH.pool at the crossing (i 4.2, 0xffd0a6).
- TXT.sky(R, 'v2watch'); TXT.ground asphalt colour 0x76627f tile 2.4.

## Kit and helpers
K.make crosswalk / pavement_bar (double yellow) / pavement_marker (amber) / live_oak / streetlight / sedan; CH.boot, CH.stage,
CH.aim, CH.pool, CH.canvasTex (grinder scar, ghost paint, turf), CH.project, CH.develop, CH.seat, TXLOOK.footWash, TXDECK.finish.
Kit ghost and scar materials are recoloured by matching their hex (4b4a47, 161617), since the kit's materials carry no name.

## Honesty checks in code
- FIG must be exactly {retention_days: n}; BARE = indices n..n+EXTRA-1 computed from it.
- throws if cw.userData.bars.length != n + EXTRA or fresh (bars minus bare) != FIG.retention_days.
- pill text built from FIG: `DAYS + ' days kept'`, pinned at the left end of bar DAYS-1 by projection.

## Renders
1. 0.4 to 1.45 m crouch: ladder compressed, ghosts invisible, near black 0.434 (value_register refused), car off frame.
2. pole-height camera, EXTRA 4, pool light: count readable; ghosts did not recolour (kit materials unnamed); tree shade.
3. ghosts by hex with grinder textures: removal now reads; near black 0.265 (refused) from oak shadows across the road.
4. oaks set castShadow false (but before TXT.add, which re-enabled it): no change; hedge rendered black. Removed hedge.
5. castShadow off after add: road lit, value_register ok (near black 0.047). qa refused once: kicker struck by the canopy edge. (Render 5 was accidentally run twice.)
6. turf texture on the lawn, kicker seat a 0.62, count seat, softer type seat: qa WARN 0 fails, value_register ok.

## Gates (render 6)
qa WARN, fails 0, warns 3 (sky in frame verdict, my console log line, busy art under 'The memory' 0.08). value_register ok:
median L* 43.6, mid 0.585, near black 0.049, grey mid 0.008, vivid 0.673.

## Still weak (for a rework)
- The backdrop (flat lawn plane, live oaks, a thin sky strip) is generic and 3D-sim looking; the top third carries no story.
  A rework could crop tighter (fov ~36, aim bar 0 lower) so the ladder and the far curb fill more and the lawn shrinks, or
  put the far side in dusk with a cool LED streetlight lit.
- The four ghosts are small at 432 px and could read as drains; a lighter ghost albedo or one more metre of camera height helps.
- Bars are pinkish white with little visible shoulder or cast at this distance; no macro detail where the eye lands.
- Type seat shows faintly as a darker cloud under the dek.
- The car's front reads, but its body reflection has a strong blue stripe.

# Rework round (r1 critique 6.3, out/2026-12-16/critiques/r1-slide-04.json)

## What changed
- Camera dropped from 3.4 m to 2.0 m, pulled in to u -4.0 on the ladder axis (v 0), fov 46, bar 0 near edge aimed to (560, 1165).
  The critic asked for 0.4 m at 24 mm; measured offline (out/2026-12-16/tmp/geo04*.py): at 0.4 to 1.2 m bars 6 to 10 fall to
  3 to 8 px tall at 1080 and the count can't be read at 432. At 2.0 m bar 6 is about 13 px, ghosts 7 to 11 px. Trade-off recorded.
- Ladder now runs up the frame from just above the claim ids to the far curb; horizon about y 483.
- Key swung down to el 6 (az -70, TURN 38 kept); pool i 5.0 at u 4.5; asphalt 0x6c5878. Bars t 9 mm (kit default 7).
- Ghosts: raised broken asphalt lips (TXT.roundedBox, 'asphalt-lip' 0xb49cc0, txSurface concrete) round every bare scar.
- Streetlight and its headless pole removed. Falcon added: K.make('plate_reader', CH.POLE + state 'off', face -0.35 pi),
  far parkway at u ROAD_U+0.75, v 1.7, yaw 0 (camera faces the oncoming far lane), TXT.contact. Lens dark, accent absent.
- Far lane stop bar added (pavement_bar w 0.45, lane long); sedan CH.CAR nose at v 2.0, front tyre on the stop bar, right edge, contact.
- Lawn: yard now a plain 'turf-lawn' (txSurface fabric) 60 x 120 m, no tiled map (the seam is gone); left oaks removed;
  a far tree line of 26 small live oaks 95 to 107 m off closes the horizon in haze.
- Type moved to the sky: hook top 136, left 72, width 700, fit 64 to 80, 2 lines; dek width 600 placed 2 px under the hook's
  last text-node line rect (data-follow removed: the hook's line box made the follow gap look 100 px). Seats: hook+dek a 0.5 fade 160,
  dek a 0.3 fade 70.
- Pill: left of the ladder, CH.leader from its right edge to the left end of bar DAYS-1 (the seventh fresh bar). Debug console line removed.

## Renders (rework)
1. off-axis camera v 1.4: ladder ran off the right edge, car and Falcon out of frame; qa refused (dek struck by curb lines).
2. on axis, horizon 483: composition works; dek drifted 100 px under hook; dek contrast warn.
3. dek still low, lawn seam, Falcon lost in tree: Falcon moved to v 1.7 against sky, near stop line dropped, plain lawn.
4. far tree line added; qa FAIL, tree line top struck the dek's last line.
5. debug of hook box (188 px tall for 2 lines: Fraunces line box); qa FAIL same strike.
6. hook top 136, dek 2 px under, tree line 3.0 to 3.8 m: qa WARN 0 fails 1 warn (sky in frame verdict); value_register ok
   (median L* 46.8, mid 0.716, near black 0.028, grey mid 0.002, vivid 0.679).

## Still weak
- The lawn band between the tree line and the far curb (about y 520 to 640) is a flat olive field; it carries no story.
- Bar thickness and shoulders show only as a thin violet shadow edge at this distance; no macro detail on bar 0.
- Falcon is true scale 18 m off, so it reads as a pole with panels rather than looming; the critic's 0.4 m camera was not taken.
- Car paint reads lavender under the coral key.

# REBUILD round (directors room plan: low rake along the bars), new artist

## What was built
- Concept 1 kept, camera rebuilt. Offline geometry (out/2026-12-16/tmp/s04rb/geo*.py, sheets 1 to 6) proved a 0.4 m / 24 mm
  camera looking UP the ladder puts bar 7 at about 2 px tall at 1350, uncountable. The answer that keeps the low rake: kneel
  on the near lip INSIDE the bars' length and look diagonally across the ladder and along the bars, so the near bars bleed
  left, bottom and right as huge thick slabs and the ladder recedes to the left horizon. bar heights at 1350 px:
  about 190, 66, 33, 20, 13, 9, 7.
- CAM (u,y,v) [-0.45, 0.8, -1.0], LOOK [6.0, -0.1, 1.7], vertical fov 62 (about 30 mm on this portrait frame), TXT.frame.
- Key az -70 el 6, TURN 52 (key from ahead left, so each bar's near shoulder sits in violet shade and casts toward camera).
  rigSpec(W, 15, 8192) aimed at P(4.2,0,1.6), normalBias 0.004. CH.pool i 3.2 at the near bars.
- crosswalk n = FIG.retention_days + EXTRA(5), t 10 mm, bare = indices DAYS..N-1; ghost/scar recoloured by kit hex
  (4b4a47, 161617) and sunk 4 mm; broken lit lips ('asphalt-lip' 0xeedcf2, 3 chips per long side + end lips) per scar.
- No lawn: TXT.ground asphalt to the horizon; far curb, limestone walk, second curb; strip_mall far left behind the Falcon;
  one live oak far left; one cool streetlight far right (hidden behind the car).
- Falcon (CH.POLE, state off, lens dark, accent absent) on the far walk at the end of the ghost row (u ROAD_U+0.9, v 0.6).
- One way four lanes toward -v (so the car is on the correct side): stop bar t 10 mm at v 3.32, white lane dashes and white
  markers beyond. Sedan CH.CAR at u 5.2, nose v 2.62, yaw PI (nose to the crossing), TXT.contact; front tyre on the stop bar.
- Type in the dusk sky right of the Falcon: hook left 300 top 168 width 696, fit 58 to 74, 2 lines; dek hung 14 px under
  the hook's last glyph line (text node rects), width 640. Pill '7 days kept' in the haze over the far curb, vertical
  leader down to the right end of bar DAYS-1.
- Honesty: throws unless FIG is exactly {retention_days:n}, bars.length == n + EXTRA, fresh == n, BARE starts at n.

## Renders (rebuild)
1. render error: a scar-count check assumed one mesh per scar (the kit merges them); check replaced.
2. first look: car drawn rear-first was not it (yaw PI is nose to crossing); streetlight pole through the hook; qa FAIL dek
   struck by the car roofline.
3. yaw 0 showed the rear: reverted. Horizon went up (look target lowered): wrong direction.
4. look target raised, yaw toward the ladder reduced, type moved to x 300 two lines, trees out from behind type. qa FAIL:
   a tree crown under the dek, pill struck by a bar edge.
5. tree removed, pill moved into the sky haze. qa FAIL: near bar edge through the claim ids.
6. camera 0.15 m forward: qa WARN 0 fails (sky in frame verdict, busy art under claim ids), value_register ok
   (median L* 41.1, mid 0.515, near black 0.026, grey mid 0.001, vivid 0.854).

## Still weak
- The five ghosts are slivers at 432 px (they read as dark scars with lit lips at 1080 and in a crop, not at feed size).
- Camera is 0.8 m, not the plan's 0.4 m; written above why.
- Bar crowns are an even pink tooth; no bead glint highlights. The Falcon is small (17 m off).
