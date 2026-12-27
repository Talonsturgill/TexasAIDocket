# Notes, slide 06 (2026-12-26, showstopper)

Concept (concepts file, pick 1): 26 square precast pilings (chassis `precast_pile`, w 0.8 m, yellow caps) walk from the sand out through three breaker lines and bend right along the Gulf. Each top is K_M = 0.2 m per $1M above the still water datum y = 0, read from FIG. The code checks the count and sum against FIG, and checks every top against its payment with Box3 (tolerance 4 mm; the cap bevel offset 0.04*w is subtracted from h).

Camera: fitted offline (work/s06/hill.py, hill2.py) so all 26 stand apart on screen and the near ones are big. STEP 6.956 m, heading 0.235 rad turning by 0.878*min(1, 0.842 t). Camera at [2.155, 8.824, 23.29] (the dune crossover, about 8 m above the sand), looking at [14.97, 0, -40.28], fov 55.98. Horizon near y 502. In-page checks: every piling inside the safe frame and above y 1200, and no two visible rects (sand or water up to the cap, half-width 0.6*w) closer than 4 px where their rows overlap.

Light: the deck key az -50 el 20 through CH.rig (shadow size 95, map 4096). World: W plus clouds 0.46, sunDisc 0, horizonGlow 1.15. CH.sea calm 0.3, breakers -6/-17/-31, width 420. CH.beach wet 14.
Extras: foam collar planes with a canvas lace texture on every piling in water, sized by the local foam. Wet sand mirrors for piles 0 and 1 (a clone with y flipped, depthTest off, a shader fade over 1.1 m, discarded above the base). A sargassum wrack line (instanced displaced icosahedra) in the near sand. Three gulls with jointed wings.
Type: top right, right aligned, in the sky over the far end of the line. Hook 2 lines (fit 70 to 94), dek 3 lines. CH.seat a 0.58 on hook and dek, plus the furniture seats.
Motion: gull wing flap plus glide (fn), foam collars breathing (fn, scale and opacity). All are at rest at t = 0. Probe: ok, changed_share 0.0035, not flagged weak.

Renders: 1 and 2 failed my own checks (rectOf counted the buried part, and the overlap box was too wide). 3: first picture. Qa warned on the hook and dek contrast and the 80 px margin, a gull crossed the hook, and the full-length mirrors read as glass tubes. 4: type moved in, the seat raised, the collars bigger, the mirrors faded, a wrack line added. It was too big and read as faceted red rocks. 5: wrack made fine and dark, seat 0.58, qa passed clean. 6 (attempt 6, 4th good render): mirrors fixed (depthTest off, DoubleSide). Qa passes (0 fails, 1 warn, the SKY IN FRAME verdict). value_register ok (vivid 0.50, grey 0.02).

Still weak: perspective cancels the climb, so the far half of the line reads as about equal heights. The second piling's spike reads, but the slow rise to 2051 is subtle without the dek. The near sand is a plain pink field. The mirror on pile 0 draws over the wrack. The sea shows faint moire lines near the horizon.

## Round 1 rework (2026-12-26, second artist)

Findings fixed: r1 critique (perspective cancelled the climb; plain boxy pilings with blotchy noise; dek at contrast 3.7 on the horizon glow), gates.md (longer lens or 60 to 70 degrees off the axis so the caps rise first to last and all 26 count; brighter sea; the text wash must not swallow the last ten pilings), and the seat for 06 stays top right.

Rebuilt the framing, not nudged it. Camera from projection arithmetic (work/s06/cam3.py): the row is straight, 26 stations STEP 1.25 m, heading 40 degrees seaward of the shore and centred at (0, -48). The camera looks 65 degrees off the row's axis from 140 m back, CAM [36.235, 15.2, 87.23], LOOK [-1.052, 10.33, -47.601], vfov 17.8 (a long lens). The horizon sits at y 525, pile 0 at x 120, pile 25 at x 990, bases at y 950 to 1015, tops at y 569 (last) to 790. Scale K_M 0.44 m per $1M, PW 0.5 m, so the piles stand 6.6 to 13.0 m.
In-page checks (throw): FIG keys, count and sum; Box3 top of every piling against its payment (4 mm); every piling inside the safe frame and its top 60 px or more below the dek; centre spacing of 26 px or more; perspective bends no piling's px per metre by more than 12 percent against another's (measured near 1.09); drawn order last > second > third.
The piling is built in the slide, not the kit: a chamfered shaft with its own concrete map (faint 1 m form lines, bug holes, rain streaks, bump), per-casting tint, a slight off-plumb lean, vertex colours for a dark tide band from the datum to about 0.65 m, a salt line, a damp splash zone, a 110-barnacle crust, two lifting inserts, and a bevelled CH.capPaint cap. Foam: a lathe skirt of bubbly lace at every waterline, plane collars, spray sprites where the surf is above 0.75. Water reflections for every piling (fade 1.4 m, rippled alpha).
Light: TXT.deckRig turned to az -78 el 17 (low left, a touch behind), shadow size 110. Each piling turned to bisect lens and sun, so one face is honey and one violet. Sky: W plus span 0.15, zenith 0x2340b4, horizon 0x6e8cff, haze 0x86a2f6, horizonGlow 0.55 (a cobalt sky behind the type, a pale bright sea at the horizon). Sea: width 180, nx 720, calm 0.42, breakers -12/-27/-49. Hook fit max 88; dek widened to 824 px, so 2 lines. Seat a 0.42 fade 120. Gulls moved clear of the type.
Motion: gull wings and glide (fn), foam collars and foam skirts breathing (fn), spray pulse. Probe ok, changed_share 0.0055.

Renders this round: 6. 1: new camera, the climb reads, but a flat chart and lavender sea. 2: blue sky, row at 40 degrees across the breakers, key turned. 3: horizon lowered, dek contrast fixed toward 4.0, splash zone, lean, tint. 4: pilings turned toward the sun (lit and shaded faces). 5: foam skirts, spray, gulls moved, qa clean on contrast. 6: warmer concrete albedo.
Gates at 6: qa pass, 0 fails, 1 warn (SKY IN FRAME verdict). value_register ok (vivid 0.87, grey 0.002, near black 0).

Still weak: side on through a long lens on one baseline, the row still reads like a bar chart standing in the sea. The cap tops are not seen (the camera is only 2 degrees above them), the cast shadows on the water are lost at that grazing angle, and the seat shows as a soft darker box behind the type. A next pass could raise the camera (horizon near the top, type on deep water) so the water plane, the caps and the long shadows show, and add one human scale cue.

## Rebuild round (2026-12-26, third artist)

Findings: rebuild.md line 06 (seat top right, box centre x over 720, about 540 px, three lines; row 60 to 70 degrees off but
not square on, raised eye, 85 mm, near piling large in the swash, last against the horizon, fat chamfered precast piles with
tide stain, barnacles and foam collars, wet sand mirror, all 26 countable, cap tops visible, no bar chart) and r2-slide-06.json.
Round 2 slide kept at out/2026-12-26/slides_r2/slide-06.html (also work/s06/slide-06.r2.html).

Reading of "60 to 70 degrees off axis": with an 85 mm lens a row 65 degrees off the VIEW axis is square on (that was round 2,
depth ratio 1.1). Read it as 66 degrees off square on, i.e. the view 24 degrees off the row axis: depth ratio near to far 1.7.

Camera by arithmetic (work/s06/cam5.py plans it; the slide recomputes the same numbers, no search): vfov 22.5 (85 mm eq on
4:5), view yawed PSI -3 from straight out to sea, row heading 21 degrees (BETA 24 off the view), pile 0 at D0 65 m along the
view at x 175 px, horizon at y 585, eye EOVER 1.06 x tallest cap (11.3 m). K_M 0.36 m per $1M (5.4 to 10.7 m), PW 0.8 m,
STEP 2.0 m, pile 0 at z = edgeZ(0) - 0.9 (the swash). Planned: feet y 1172 to 931, caps y 892 (first), 702 (second), 605
(last); min distance among the 52 foot and cap points 19 px.
In-page throws: FIG keys/count/sum; Box3 top of each piling vs payment (4 mm); 52 points pairwise >= 14 px; every point in the
safe frame and outside the type box (+16 px); drawn horizon within 3 px of plan; each piling's drawn share of foot-to-horizon
within 3 percent of HT/EYE (the horizon is the datum line across all 26); second > first and third, last the highest share;
pile 0 foot below y 1100. The old 12 percent "no perspective" check is gone on purpose.
Light: deck key az -55 el 18 (from the left behind the lens): the back face of each pile honey, the side face violet. Piles
squared to the line. Cap paint own material 0xffc000 emissive 0xffb000 0.28 so it renders near #FFCC00.
Sea breakers -8/-20/-36, calm 0.4; beach wet 12, duneZ 75. Type left 460 width 540, fit 80 to 86, 3 lines.
Motion unchanged: gulls (fn), foam collars and skirts (fn), spray (pulse).

Render 1 (attempt 13): reads as a pile line receding to the horizon, cap tops visible. Hook broke "in / all"; reflections made a
lilac hatch in the water; type right edge in the 80 px margin. Render 2 (attempt 14): hook fit 80 to 86 (breaks after
"$556,397,054"), box left 460, reflections 0.30 fade 1.8 m.
Render 2 result: type reads 3 lines, dek worst-point contrast 4.4 (seat raised to 0.5 next). Crop showed toy piles: clean
plastic caps, saucer foam discs, no weathering. Render 3 (attempt 15): tide band 0.95 to 1.15 m dark green brown with 300
bigger barnacles, form lines stronger, bump 2.4, cap made flush with the shaft (bevel inside the width), cap paint matte
(roughness 0.52, clearcoat 0.25), foam collar discs smaller at opacity 0.75, seat 0.5. qa clean on contrast. Streaks read as
wood grain. Render 4 (attempt 16): rain streaks cut to 14 broad faint ones; foam discs smaller again. qa pass 0 fails 1 warn
(SKY IN FRAME verdict); value_register ok (vivid 0.85, grey 0.003, near black 0). Probe ok, changed_share 0.0097.

Self score 8.0. Still weak: the strip of wet sand under the near piling is a flat lavender band under the foot wash, so the
"wet sand mirror" barely reads; the far half of the row climbs as an even staircase and can still remind a stranger of a
chart; cast shadows on the water are hidden (the key is behind left, shadows fall behind the piles). Next pass: a key from
the right front to throw shadows across the water toward the lens, and a broken swash sheet with foam lace over the near sand.
