# Notes, slide 07 (FEWER MATCHES), run 2026-12-22

Concept 1 of `runs/carousel/2026-12-22/briefs/slide-07.concepts.md`: the lineup that stops after one. A slim patient in
apricot (seed 73, 1.60 m, build female) and one bluebonnet role model (seed 88, 1.61 m), both turned three quarters away
(yaw -2.2) at the right of a cooled studio sweep; two long plum shadows run left over a bare floor.

- Camera: fov 36, from [0.1, 1.9, 4.0], aimed with CH.aim so her waist lands right of centre. Figures stand at z -1.5,
  the cove starts 3 m behind.
- Light: TXT.deckRig with light { az 75, el 20 }, low from the right on the camera side, so backs and near sides are lit
  (standing charge 2) and the casts run into the empty left. A violet HemisphereLight leans the casts plum.
- Studio: TXT.studio(CH.studioOpts() + w 22, d 9, h 8, radius 1.7, accentStrip 0, rose floor, periwinkle wall).
- Type: left column in the middle row (hook top 352, width 480), dek under it. Labels are pills over each head, the role
  model's in bluebonnet, hers plain.
- Checks in code: FIG must be empty, two figures only, heights within 0.05 m, each at least 0.4 of the frame tall, none
  left of x 560.
- Rig: key-drift (fn on the key light, shadows sweep), patient-turns and role-model-turns (swing about y).

## Renders
1. (two failed attempts on my own empty-side check, figures were wider than planned.) First picture: sweep read as a flat
   pink gradient, the wall never turned periwinkle, the two shadows merged, the type seat was heavy and the headline sat
   in the top row like frame 6. Score 6.5.
2. Figures lowered and moved right, key to az 75 so the two shadows separate, wall cooler. qa refused (the two pills
   overlapped) and the headline ran into the role model's pill. Still an even pink gradient with no falloff. Score 6.5.
3. Added THE POOL (a SpotLight 34 m out on the key's own bearing, CH.KEY_SCALE down) and put the patient's pill under her
   feet. qa pass, but the pool did not show (studio env and hemi swamp it) and the dek hung 90 px under the hook. Score 7.
4. Studio env 0.5 and hemi 0.34, KEY_SCALE 0.22, pool 5.2: the wall now falls from magenta to violet and the floor holds
   two clean plum casts. Headline in the left middle cell. Dek still hung low (the h1 box is taller than its glyphs), both
   women in the same stiff stand. Score 7.5.
5. Role model to hands_on_hips (frame 2's lineup pose), seat lighter. Dek still low: CH.follow reads the h1 box, which
   is one line taller than its three lines of glyphs.
6. FINAL. Dek pinned at top 596 with no data-follow (the only way it sat under the hook). qa WARN, 0 fails, 2 warns:
   "console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect" and "worst-point contrast 4.4 on 'Keyvanshokooh says
   patients less well re' (box mean 6.3)". value_register pass (median L* 49.6, near black 0.011, grey mid 0.000,
   vivid 0.939). Self score 7.8.

## Still weak (for a rework artist)
- The sweep reads as a lit colour gradient more than a long room: the cove is only a soft turn near y 880. A shadow that
  climbs the cove at the far left, or a wider camera, would show the length.
- The role model's hands_on_hips arm from behind is lumpy with a dark blue patch at the elbow; both figures are kit
  people at 0.42 of the frame, turned three quarters away with the key on the camera's side.
- The wall came out magenta to violet, not periwinkle: the warm pool turns a periwinkle albedo pink. It does keep the
  bluebonnet shirt separate from the wall.
- The patient's pill sits close above the site line.
- The dek has no data-follow, so a copy change that alters the headline's line count needs its top (596) moved by hand.
- The headline's centre is near y 476, just inside the middle row of distinct_check's 3 x 3 grid (frame 6 is top left).

## Motion plate
`motion_plates.py --strict` on the final slide: ok, 285 frames over 9.5 s, acting_share 0.66, acting_shot_share 1.0
(out/2026-12-22/work/render-07/plate/slide-07-plate.mp4, log in render-07/plate.log). It took 39 minutes: two 4096
shadow maps redraw every frame. The first run was stopped by the 30 minute background limit and was run again whole.
Actors: key-drift and pool-drift (fn on the two lights, the shadows sweep the bare floor), patient-turns and
role-model-turns (swing about y, whole figures, no face or hand rigged).

## Rework, round 1 findings (second artist)

Same concept (the lineup that stops after one), recomposed in the same file. Renders 10 to 15 of this frame are mine
(attempt 9 failed on my own check: the kit merges a person by material, so there is no head pivot to turn).

What changed, against each finding:
- Type off the empty floor: headline (2 lines, 58 px) and dek (24 px, 3 lines) now run the full width high on the wall,
  top 128 to about 350. The dek top is set in code from the headline's glyph bottom (a Range), not data-follow.
  Both pills sit over the two heads at 24 px, pushed apart in code. The whole floor left of the pair is bare.
- Frame 2's line, mirrored: patient nearest at [0.1, -2.6], the one role model a step of [-0.55, -0.6] on (frame 2 steps
  [0.45, -0.6]). Camera [0, 1.85, 2.45], fov 32, aimed so her waist is at 838, 815. Figures stand about 0.56 and 0.5
  of the frame (was 0.42).
- Profile (flow cross_frame 0): the head can't be turned on a merged kit person, so the patient's whole stance is turned
  0.62 rad further left than the role model's (FACE + 0.62 against FACE - 0.12). Her cheek and nose line show. That is also
  the difference of stance. Both now pose 'stand': hands_on_hips (the lumpy cobalt elbow) is gone.
- Sleeve: a soft warm DirectionalLight with no cast from the camera's left (0.62) gives the sides turned from the key form.
- The room: the sweep's vertex colours are rewritten in the slide (floor apricot 0xf4a67c to the foot of the cove, the
  cove turns it to periwinkle 0x6f78e6, the wall deepens to 0x3d43b0, the floor in front of her feet falls to plum).
  Sweep d 7.8, radius 1.15, h 3.8, so the cove starts 0.7 m behind the role model and the two casts climb it at the left
  edge. The sweep is surfaced as painted plaster ('mineral', txRelief 1.6) by running TXT.surface by hand with txGround
  lifted for that one call, because the pass skips grounds. Pool light is near white (0xfff0e0), radius 2.05 m, so the
  wall is no longer magenta. Key az 70, el 17.
- Smudged seats: no per element seats any more. One wide weak seat over the top block (a 0.3, fade 260) on a wall that is
  already deep, and a full width footWash (a 0.74, height 230) over a floor that already falls to plum.
- Shadow maps are 2048 (were 4096), for the plate's sake. No visible loss.

Final gates (render 15): qa pass, 0 fails, 1 warn ("console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect").
No contrast warn left on dek, site line or claim id. value_register pass (median L* 46.2, near black 0.005, grey mid
0.002, vivid 0.871).

STILL OPEN, layout_check detail share. Measured with layout_check.detail_fraction on my render and hand estimated text
boxes: 0.22 of the kept cells in the declared rect [0, 0, 1080, 1242] carry detail (was 0.15), still under 0.25. The
declared rect includes the whole type block and the bare floor, and the bare floor is the picture's point. The same
measure on a rect round the subject passes: [0, 360, 1080, 882] gives 0.26, [0, 420, 1080, 822] gives 0.27,
[300, 380, 780, 862] gives 0.33. The storyboard's rect is the showrunner's to redeclare; the gate's own message offers
that cure ("draw the rect around the subject rather than the plate it stands on"). Raising the plaster relief from 0.7
to 1.6 moved the share by only 0.005, so more floor tooth is not the way.

Still weak: the role model's hair falls in blocky strands over her collar; bluebonnet shirt on a periwinkle wall is
separated by value more than hue; the pills sit 12 px under the dek; the bottom 100 px is a deep plum wash.

## Motion plate, rework
One strict run of `motion_plates.py out/2026-12-22/slides/slide-07.html --out-dir out/2026-12-22/work/render-07/plate
--strict`, stopped by its 12 minute limit (timeout exit 124) before it printed a verdict. NOT MEASURED on the reworked
slide. `render-07/plate/slide-07-plate.mp4` is a partial file from the stopped run and `slide-07-plate.png` is the first
artist's, both stale. The rig is unchanged in kind from the plate that passed before (key-drift and pool-drift on the two
lights, patient-turns and role-model-turns as swings about y), the shadow maps are now 2048, and the plaster surface adds
shader cost per frame. Not retried, as instructed.

## REBUILD, concept 2 (third artist): THE ONE HOOK TAKEN

The Pick (concept 1, the two women on the sweep) scored under 8 twice, so this is concept 2 built whole: an oak Shaker
peg rail on a clinic wall. One apricot shirt on a hanger (another patient) and on the next peg one bluebonnet shirt of
the same cut and size (her role model). Every other peg is bare, each with its own long plum cast. No person is drawn,
which answers the deck's standing charge on kit people. Chosen over concept 3 (carpet relief) because bare pegs read
as absence in a second and an unmarked carpet is only a carpet, and 3 repeats frame 3's medium and camera.

- World: `TXT.interior` (w 18, d 6, h 3.2, apricot wall, no window, light 0.62), close on the back wall. Own wall
  parts in the slide: plaster slab ('mineral', txRelief 1.5), plum dado 14 mm proud with cap rail, bead, stiles and a
  low rail, oak board with lathe turned pegs every 0.36 m and a brass screw between.
- Camera: parallel (`CH.ortho`, span 1.45 m), az 46 el 8, raking from the right, so the rail falls to the right and
  the bare pegs run out of the left edge. The patient's peg is aimed at 842, 330.
- Light: `TXT.deckRig` with light az 60 el 31, rigSpec size 5 map 4096, plus a violet HemisphereLight 0.34.
- The shirts are built in the slide (`makeShirt(color, seed)`): a parametric cloth loop with folds, two short sleeves
  with rolled hems, a rolled body hem, a stand and fall collar, placket with six pearl buttons, a walnut hanger bow
  and a steel hook over the peg. One CUT object for both, so the role model's is her size by construction.
- Type: bottom left on the dado (hook top 944, width 700, two lines; dek 24 px, four lines, top set in code from the
  headline's glyph bottom). Pills at 24 px above the rail with a leader to each hook, the role model's in the accent.
- COPY: the dek's last sentence described the old picture ("The empty floor stands for...") and now reads "The bare
  pegs stand for matches the data doesn't hold." The two factual sentences are word for word. copy.json still holds
  the old sentence and is the showrunner's to reconcile.
- Checks in code: FIG empty, two shirts on neighbouring pegs, same cut (hw and len equal), accent only on the role
  model shirt, every other peg bare, both shirts right of x 330 and at least 0.3 of the frame tall, at least two bare
  pegs in frame.
- Rig: patient-shirt-sways and role-model-shirt-sways (swing about z at the hook), key-drift (fn on the key, every peg
  cast sweeps). Motion plate NOT run, as instructed. The shadow map is 4096.

Renders (attempts 16 to 19 in render-07; one more failed on my own box check):
16. First picture, read at once. Blue shirt came out pale violet (sheen), collar a cone, rail orange, kicker contrast 2.9.
17. Sheen down so the shirt matches its pill, collar lower with a wider fall, hanger bow hidden, oak browner, dado
    stiles. Headline touched the cap rail and only two bare pegs showed at the left.
18. az 46 and span 1.45 for three bare pegs at the left and one at the right, type lower and wider (dek four lines),
    own even top fall for kicker and counter. Pill 10 px outside the safe zone.
19. FINAL. Pill inside the margin, stiles thicker. qa WARN, 0 fails, 2 warns: "top-loaded composition: the bottom third
    carries 73% of this slide's own average craft density (top 77% / mid 86% / bottom 52%)" and "console error: TXT:
    ROOM IN FRAME [r1]. A verdict, not a defect". value_register pass (median L* 43.1, near black 0.019, grey mid
    0.001, vivid 0.819). Self score 8.2.

Still weak: the short sleeves are a little inflated and the cloth is smooth, so at full size the shirts lean toward a
modelled toy; the dado's lower right is a quiet plum field with only its stiles; the top fall for the kicker is a
visible violet haze on the wall; layout_check's detail share was not measured on this picture.
