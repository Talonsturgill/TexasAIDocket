# notes-02, frame 2 of 9, 2026-12-27 (The scale, c5)

## Concept (from runs/carousel/2026-12-27/briefs/slide-02.concepts.md, pick 1)
A bright scrap quilt of exactly FIG.patches (349) puffed, hand-quilted cotton patches, 19 across, 18 full rows and an unfinished
last row of 7 (computed from FIG: FULL=floor(349/19), REM=349-19*FULL, throws if REM==0 or the cell count differs). In the
empty places of the last row: cream batting with the quilter's faint lavender chalk squares, a threaded needle in the last
patch's edge, a coral thread to a wooden spool, a red satin tomato pincushion (yellow felt star cap, glass-headed pins).
Below: the quilt's wide plum border, hand quilted on a diagonal diamond grid; the type sits there.

## Camera, light, world
- Parallel (CH.ortho) camera, 1.84 m across, raked 46 degrees above the bed, so every patch shows a lit puff, a shaded
  front and its seam (not plan view). Quilt bleeds off top, left, right; far row is cropped by about 2 cm at the frame top
  (all 349 exist in the model and are in frame or edge-cropped).
- TXT.studio(R, CH.studioOpts({w:6,d:6}) + y:-0.4) for the environment only (floor dropped under the cloth: at y 0 it poked
  through the folds as orange blotches, render 3). Env intensity 0.38, hemi/ambient x0.45.
- TXT.deckRig with light az -58 el 22, key colour 0xffe6cc at 1.35x; CH.pool warm on the unfinished row. Shadow bias tuned for
  cm scale (normalBias 0.0012).
- Cloth: one 385x612 segment plane displaced in JS (folds from TX.fbm2 plus three soft rolls, patch puffs pow(s,0.62),
  quilting dimples, batting, border diamonds) with one painted canvas map (15 colours, 9 prints: gingham, check, dots,
  stripe, calico, stars, bandana, bloom, solid; cream or berry hand stitches on an inset square). No green anywhere.
  Material named quilt-cotton-cloth, txSurface 'fabric', txRelief 0.5, low sheen (high sheen washed it pastel, render 4).

## Type
Bottom left on the plum border: hook left 72 top 846 width 936, fit 78 to 98, 2 lines; dek data-follow 18, width 880.
CH.seat a 0.42 fade 130 on hook+dek; furniture seats a 0.64 (fixed the 4.2/4.3 worst-point contrast warns).
Neighbours 1 and 3 both put type in the sky at the top, so this frame is the bottom.

## Act (TXT.act, TXT.film 9.5 s)
spool-rolls (fn: rolls to and fro 3.4 cm on the batting and turns on its axle), needle-works (fn: in and out along its
axis and rocks), thread-follows (fn: tube rebuilt between the moving eye and spool). Probe: changed_share 0.0046, ok.
First rig (spool spin in place + needle rock) measured 0.0003 and failed.

## Renders
1 failed (unary minus before ** syntax). 2: qa FAIL top-loaded (flat plum backing), dark streaks in backing.
3: border quilted diamonds, studio instead of sky; studio floor poked through. 4: floor lowered; washed pink. 5: lower env,
less sheen, bigger folds, key pool; richer. 6: softer puffs, larger needle, star cap, bigger kit, new rig. 7 (sixth good
render): chalk squares in empty places, lumpier batting. Gates: qa WARN 0 fail 1 warn (ROOM IN FRAME verdict, not a defect);
value_register ok (vivid 0.84, grey mid 0.003, near black 0.004).

## Still weak
- The sewing kit is small against the frame (pincushion about 60 px at 1080); the needle is a thin glint.
- The top half is dense and a little pink washed; at 432 px the patchwork can read as a busy grid rather than cloth,
  though the folds help. A closer camera with fewer rows in frame would cost the honest full count.
- The batting strip and the border's near edge are straight horizontal lines across the frame.

## Rework, round 2 (fresh artist, 2026-12-28)
Findings: r1 critique 6.6 (near square-on grid read as cushions/app icons, needle not findable at 432, no quiet top for the
kicker/counter, make it one answer being made), gates-r1 eye note (quilt under kicker and counter). Same concept, new camera.
- Camera: perspective fov 40, 25 then 23 degrees above the bed, azimuth -28 (three quarter along the unfinished row), DH 0.76 m
  from the last patch, CH.aim puts the last patch at x 380 y 790. Field recedes up the frame; quilt bleeds off left/right
  (honest edge crop), far edge visible at about y 210. Above it the backing is turned back in a roll and heaped (fold() terms
  at z -2.42 and -3.6) so the top 200 px is quiet soft plum for kicker and counter (it also hides the studio softbox).
- Lens: develop() draws two blurred copies of the GL frame masked by vertical gradients (focus band at FOCUS_PX), so the far
  field and the bank go soft and the near backing slightly soft. Not a grade, no darkening.
- The 349th patch is now its own mesh (last-patch): coral bloom print, pinned along far and left seams, stitched half way along
  the near seam, its near right corner lifted 3 cm off the batting (DoubleSide), raw fringe on loose edges. Code asserts
  sewn cells + 1 == FIG.patches, and the 19 x 18 + 7 layout from FIG as before. Needle (7.4 cm, steel) lies across the sewn half,
  point in the seam; cream thread taut from the eye up and out of the right edge (the sewer's hand implied, no person).
- Backing quilting changed from diamonds (read as a square mesh at this azimuth) to wavy channels, relief + stitches.
- Cloth mesh is a custom grid, dense (175/m) over the painted region, coarse beyond; a raycast check throws if the bottom frame
  corners see cloth outside the painted region.
- Key az 68 el 19 (raking from the right across the camera's view), env 0.42, pool on the last patch.
- Type: bottom left on the backing, hook top 952, fit 68 to 84, 2 lines, dek follows; clear of the quilt's near corner.
- Act: needle-draws (slides 1.4 cm out along its axis and lifts, 2.6 s), thread-taut (rebuilt from the eye), corner-lifts (the
  loose corner rises 1.6 cm more with each pull), spool-rolls. Probe changed_share 0.0447, ok.
Renders (this round): 6. 1 camera too far, diamonds read as grid, navy softbox blob top right, needle hidden under the flap;
2 closer, channels, needle turned over the patch; 3 three quarter -28, heap taller (blob gone), type clear; 4 closer (DH 0.76);
5 needle thicker, bottom blur lighter; 6 pincushion back inside the right edge.
Gates: qa WARN 0 fail 2 warn (top-loaded composition: bottom third 77% of average craft density; ROOM IN FRAME verdict);
value_register ok (vivid 0.852, grey mid 0.001, near black 0.001).
Still weak: at 432 px the needle is a hairline and the half sewn coral patch is smaller than the spool and pincushion, which
pull the eye to the right; the bottom third is quiet plum (qa top-loaded warn).

## rebuild (round 3, fresh artist, 2026-12-28)
subject: a bright scrap quilt of exactly 349 puffed cotton patches hangs pegged on a backyard clothesline in low evening sun, its last patch half sewn on at the step of the unfinished column, a needle hanging from it on a short slack thread.
shot: eye height, three quarter from the right (24 degrees off the quilt's face, 4.55 m back, fov 36), the quilt filling the upper two thirds, the yard behind in soft focus, type over the soft lawn below.
noun: quilt on a clothesline
depth: exterior, camera eye height 1.2 m, horizon about 0.45 from the top (hidden behind the fence and the quilt)

The old r2 slide is kept at out/2026-12-27/work/slide-02.r2-backup.html (ships instead if this scores lower).

- Layout from FIG: ROWS 18 fixed; FULLC = floor(349/18) = 19 full columns, REM = 7 patches down a 20th column on the FAR (left)
  edge; the 7th is the last patch (c 0, r 6), half sewn (top seam full, right seam to half way), its bottom-left corner curling
  toward the lens. Throws if REM is 0, if the cell count differs from FIG, if sewn + 1 differs, and a raycast check against a
  coarse proxy of the cloth throws unless 80 percent or more of the 349 patch centres are in frame and unhidden (TX_QUILT_SEEN).
  The partial column was first a bottom row on the right (renders 1 to 5) but the hook crowded it; the left column puts the
  event at eye height against the soft fence, far from the type.
- Cloth: one custom grid mesh (18 steps per patch), rest() = pegged top edge on the sagging line, 4f(1-f) scallop between six
  pegs, peg folds, two deep irregular folds, fbm; puff() per patch with seam grooves and quilting dimples; painted canvas map
  (15 colours, 9 prints, no green; magenta pair swapped for butter #ffd23f and blue-teal #2bb3c0). Light through the cloth:
  own onBeforeCompile adds diffuse * warm * aGlow, aGlow = faces turned from the sun (per vertex, recomputed each film frame).
- Line: two galvanized T posts (K.cyl, K.bar, K.finish.galvanized, concrete collar), cotton rope TXT.tube with sag, second bare
  line behind with three spare pegs. Pegs: two rounded maple prongs + steel spring helix.
- Yard: TXT.sky(v2watch copy, pinker haze), TXT.ground lawn tinted straw, TXT.scatter grass, kit privacy_fence (60 m),
  ranch_house (coral brick), crape_myrtle (lavender), live_oak.
- Light: deckRig light az -80 el 13 (raking from the left nearly along the cloth), key 0xffd6a4 x1.45, env 0.6.
- Lens (develop): blur 6 everywhere, 10 on the upper half, 18 under the type, then the quilt outline (stroked 10 px), the last
  patch, peg boxes, a strip on the line over the quilt and strokes along the thread and needle are cut out so they stay sharp.
  The 18 px layer under the type cured a qa FAIL (the gate read the lawn's brightness step behind the dek as a rule at y 1134).
- Type: bottom left, hook top 930 width 660 (2 lines, fit 64 to 80), dek follows, CH.seat a 0.58.
- Act: quilt-breathes (the lower cloth bellies 7.5 cm toward the lens with a ripple, 4.75 s), corner-lifts (the loose corner
  lifts), needle-swings (pendulum on the thread, follows the cloth), six pegs rock. Probe changed_share 0.2645, ok.
Renders: 6 counted (one syntax failure not counted). 1 neon, type on src; 2 oblique, curtain; 3 az 24 big, qa strike FAIL;
4 smaller, needle bigger; 5 partial column moved to the left edge, strike FAIL again; 6 smooth lawn under type, needle strokes kept sharp.
Gates: qa WARN 0 fail 2 warn (top-loaded: bottom third 79% of average craft density; SKY IN FRAME verdict); value_register ok
(vivid 0.528, grey mid 0.034, near black 0.052).
Still weak: the needle is a hairline at 432 px and the half sewn patch is a small yellow flag on the far edge; the quilt is
saturated toward magenta; the lower third is soft blurred lawn (qa top-loaded warn); sharp-mask edges show a thin dark rim on
the quilt's left edge.
