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
