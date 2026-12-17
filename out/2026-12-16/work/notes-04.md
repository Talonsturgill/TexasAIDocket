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

# FLOW REPAIR (flow.json craft.weakest_frames slide 4), one change, render dir out/2026-12-16/work/flow-04
Backup: out/2026-12-16/tmp/keep/slide-04.pre-flow.html. Geometry scripts: out/2026-12-16/tmp/s04flow/{geo,cand,search,search2}.py.
- Camera raised 0.8 -> 2.2 m and moved back: CAM [-2.05, 2.2, 0.2], LOOK [7.71, 0.29, 1.23], fov 60 (was 62). Up the ladder
  11 deg down, 6 deg toward the car; horizon at about y 460 of 1350, the type still in the sky.
- Measured limit: with 7 fresh bars nearest and the ladder receding, the removed bars can't reach a third of the screen depth
  at any sane camera (offline search over height 1.2 to 4.5 m, fov 34 to 62: best about 0.20 to 0.25 and only from 4.5 m with
  a long lens). Shipped about 0.12 of the crosswalk's screen depth (baseline 0.06), compensated by tone: the scars are now
  dark matte plum (ghost-paint 0x5a3e70 over a darker GHOST map with bead-white flecks at the edges, grind-scar 0x3a2452,
  both sunk 6 mm), and the lit raised lips are removed (critic: "no raised outline"). EXTRA 5 -> 6 (illustrative, unlabelled
  count of removed bars; dek unchanged).
- Falcon (CH.POLE, state off, lens dark, no accent) moved forward onto a new concrete median nose at u = U0+(DAYS-0.5)*PITCH,
  i.e. between the last fresh bar and the first scar (checked in code, throws otherwise), v = -BAR_L/2-1.1, yaw -1.2 so the
  camera head faces the viewer. It stands at the left edge, panels top left, beside the scars.
- strip_mall dropped. Two far live oaks added right (ROAD_U+70 v48, ROAD_U+95 v70); one shows right of the dek.
- Pill moved up onto the horizon haze (q - 232) so it no longer covers the scars; leader to the end of fresh bar 7.
- Added CH.seat .tx-site a 0.7: the nearest bar's end ran through the site line (qa FAIL strikethrough).
Renders: 1 base check, 2 scars dark and Falcon forward (pill over scars), 3 pill moved, trees too near, 4 trees back,
  qa FAIL strike on site line and source line, 5 camera back 0.25 m (source clear, site still struck), 6 site seat: qa WARN 0
  fails (SKY IN FRAME verdict only), value_register ok (L* 39.7, mid 0.702, near black 0.025, grey 0.001, vivid 0.863),
  layout_check exit 0 with slide 4 detail 0.39.
Still weak: scars are about 12 percent of crosswalk depth, not a third; the Falcon's lens is a small dark box at feed size;
  the mid band between horizon and far curb is plain asphalt.

# ART DIRECTOR ROUND 2 REPAIR (art_review.r2 frame 4, critique r4 7.4), render dir out/2026-12-16/work/ad2-04
Backup: out/2026-12-16/tmp/keep/slide-04.pre-ad2.html. Edit fragments: out/2026-12-16/tmp/ad2/{scar,scarmesh,far,falcon,tyre}.js, edit1.py.
- SCARS: the kit's flat ghost (4b4a47) and scar (161617) meshes are hidden. Each BARE index gets its own alpha-tested plane
  0.68 x 3.16 m (full bar size plus grinder overrun) in the crosswalk group, painted by scarTex(seed): ragged outline
  (jittered sides, torn ends), base #a0939f (lighter and duller than the plum asphalt), mottle, transverse drum cuts,
  swirl arcs, shreds of leftover thermoplastic and ~900 bead flecks biased to the edges, a faint dark cut lip. roughness 1,
  txSurface concrete. Throws unless scars.length == BARE.length. Read at 432 as a fainter ladder continuing past the week.
- FAR THIRD: curb, gutter pan, olive parkway (turf canvas), limestone walk with saw-cut joints every 1.5 m, all broken by a
  cross street (v -2.6 to -15.4) with a dashed lane line to the horizon; low limestone planter wall + cap + boxwood hedge
  (K shrub hedge) along the back of the walk; live oak (height 5.6, spread 8) on the parkway at v 12.4, right edge;
  strip_mall rows: one far down its lot (u 102, y scale 0.55) so its roofline stays BELOW the dek (at u 36 to 50 its
  parapet struck the dek: qa FAIL "text struck by a drawn rule" 594x1.5 px), one fronting the cross street at left.
  RULE: anything taller than eye height (2.2 m) between x 300 and 900 lands behind the dek; keep it far or below eye.
- FALCON: forward to u = U0 + 4.25*PITCH (beside fresh bar 5), v = -BAR_L/2 - 0.62, on a 4 m refuge island with round
  nose and tail; yaw -0.72 so the head turns three quarters toward the bars and the car; state off, lens set to
  CH.DARK_LENS; check now throws unless it stands within the fresh week. Pole now about base y 750 to panel top y 130.
- Car: two violet radial contact decals under the front tyres at the stop bar. Pool light 0xffd0a6 -> 0xffc9c4 (no gold).
Renders: 1 base, 2 scars + far third (tower behind hook, oak too big), 3 row lower/back, 4 qa FAIL strike (parapet behind
  dek), 5 row to u 102 + planter/hedge: qa WARN 0 fails (SKY IN FRAME only), value_register ok (L* 38.5, mid 0.671,
  near black 0.045, grey 0.001, vivid 0.893). layout_check --require exit 0, slide 4 detail 0.45, accent 0.0000.
Still weak: the sedan's front plate recess is still a plain dark rectangle; the cross street at left is plain asphalt with
  faint dashes; the distant row is small (by necessity, see RULE); strip_mall blank signs keep their kit colours (red,
  green, violet; none gold).

## AD round 3 repair (2026-12-17): fresh bar retexture only
- Backup: out/2026-12-16/tmp/keep/slide-04.pre-ad3.html. Camera, layout, scars, cross street, Falcon, car, type untouched.
- Cause: kit paintMat roughness map had 2,600 single-texel low-roughness specks that mirrored the violet dome (the static); shoulderGeo's vertical foot band and the 24 deg shoulder facing away from the 6 deg key took only violet sky (the edge line).
- Fix: kit paint bars hidden; the seven fresh bars rebuilt in the slide as height-field planes (48 x 160 segs), cosine shoulder over 3.5 cm to a 1 cm crown, normals blended 70% toward up so the shoulder shades near the crown and the edge reads from its cast shadow. Material 'thermo-bead-fresh' (txSurface false): 512 px tile over 0.5 m, blurred bead height (2 to 4 mm) to normal map at normalScale 0.2, low contrast mottle albedo, sparse soft warm glints (roughness dips + warm emissive 0.6), envMapIntensity 0.35. Soft plum contact halo 5 cm wide at 0.22 alpha under each bar. Check throws unless bead bars == FIG.retention_days.
- 4 renders. 100% crop of the near bars: no single pixel static, no violet edge line.
- Gates (scratch run dir out/2026-12-16/tmp/ad3run): layout_check --require exit 0, slide 4 detail 0.46 accent 0.0000; print_ban clean, console verdict SKY IN FRAME; qa WARN fails 0 warns 1 (the SKY IN FRAME verdict line).
- Still weak: the bead bump reads slightly stucco-like on the nearest bar; glints are subtle.
