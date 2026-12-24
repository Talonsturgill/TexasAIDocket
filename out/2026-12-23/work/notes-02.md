# notes, slide 02 (THE SAMPLE), artist round 1

Concept (concepts file #2): the smear being drawn. A base glass slide (chassis glass_slide, smear off, frost on) raked
across a cerulean quilted lab underpad; a second glass slide (spreader, frost off) on its short edge at a 34 deg wedge,
leaning back over the smear and leaving the top of the frame (hand implied, charge 2 avoided). The smear is the slide's own
2048 px canvas (ridge where the drop sat, dense body, tongue feathering under the spreader), alphaHash so it draws in the
opaque pass and shows through the spreader glass. A bead of aspirate along the spreader edge. A 3 mL syringe with blue hub
and needle lies foreground bottom right, needle tip with a rose drop pointing at the slide. Two finished smears behind, blurred.
Why: "each smear came from" is literally the push that turns an aspirate into a smear; differs from frame 1 (studio
microscope) and frame 3 (plan relief).

Camera: perspective fov 26 from [0.012, 0.118, 0.11] (about 16 cm, el about 47 deg, nearly front), slide centre aimed at
screen (540, 440) by CH.aim. Work group turned ROT 0.27 rad so the slide rakes up to the right. Key az -40 el 42 (deckRig
light override), CH.KEY_SCALE 2.1. Studio sweep (CH.studioOpts, y -0.002) for env only; its meshes never cast.
Lens: develop blurs the whole GL frame 9 px (2x canvas) and redraws a sharp band along the slide's projected axis (+-300 px).
Type: bottom left, hook 3 lines width 640 at top 770, dek data-follow 26 width 600. Seats: furniture 0.5 (kicker 0.62),
hook+dek 0.5 fade 160, dek 0.3.

Film: spreader drive +x at 0.9 mm/s, bead fn follows and thins, smear fn grows to meet the spreader, needle drop pulse.

Checks in code: FIG must be empty (no figure on this frame); the slide must span >= 0.70 of frame width (throws).

Renders:
1. scene at wrong scale feel, spreader a huge blue card, pad navy; qa FAIL top-loaded.
2. higher camera; still card; qa warn.
3. front camera, work group rotated, syringe moved foreground right, type to 3 lines; pad still navy; smear hidden under glass.
4. alphaHash smear (shows through glass), cyan glass edges, pad surface pass off; pad still navy (not shadow: a debug
   render with key shadows off gave identical pixels, out/2026-12-23/tmp/dbg02). Cause: key too weak at this setup.
5. KEY_SCALE 2.1, pad lighter: still grey-navy. Debug renders in out/2026-12-23/tmp/dbg02 (render_one, not artist_look)
   found the cause: TXT.contact. Its mark is sized for metre objects and laid a dark plane over the whole 6 cm bench, so
   no light change reached the pad. ENGINE NOTE for the machine queue: TXT.contact is unusable at macro scale.
6. TXT.contact removed everywhere; own soft contact shadows (feathered navy violet canvas patches at true size under the
   base slide, the two finished slides and the syringe); KEY_SCALE back to 1.05; pad #3a8fe4.
   Result: bright cerulean pad, frosted end left, magenta-violet smear tongue feathering under the spreader glass, cyan
   glass edges, syringe blue hub bottom right with the rose drop at the needle tip on the slide edge.
   qa WARN (0 fails, 2 warns: ROOM IN FRAME verdict; worst-point contrast 4.4 on '02 / 09', box mean 4.7).
   value_register ok (median L* 72.7, grey mid 0.000, vivid 0.833, near black 0.000).
   Self score 7.0. Six renders spent, stopped.

Still weak (what a rework should fix first):
- The spreader reads mostly as glowing cyan outlines (edgeMat emissiveIntensity 0.55 is too strong; drop to about 0.2 and
  give the spreader face a faint specular sheen) so it may read as a wireframe or UI outline rather than glass.
- The navy type seats show as soft dark patches on the bright pad (hook+dek a 0.5, furniture 0.5); a lower a with a wider
  fade, or a darker pad toward the bottom edge (light falloff) would seat the type with less visible patching.
- The smear reads pink-magenta more than violet to rose: deepen the head toward CH.NUCLEUS (#5b2a8c) and keep rose in the body.
- Counter contrast 4.4 at worst point: raise the '.count' seat a to 0.6 (kicker already 0.62).
- The syringe barrel bottom right is soft and pale; the blur is right for depth but its plunger and flange read little.

Motion plate: run once with --strict (rigged: spreader-push drive, bead-follow fn, smear-grows fn, needle-bead pulse).
The plate mp4 was being written when the coordinator stopped plate runs (shared GPU); no verdict read here. Phase 19b re-runs it.
If it reports the slide does not act, raise PUSH (0.9 mm/s) or add a blink on the glass edge light (edgeMat emissive).
Debug renders (render_one, not counted) in out/2026-12-23/tmp/dbg02.
Plate job ended with exit 143 (terminated, killed by a signal), so there is no verdict. It still needs the Phase 19b run.

## Round 2 (rework, fresh artist)

Findings fixed (r1-slide-02.json, flow.json craft slide 2): wireframe glass, spreader slicing the smear, bare needle,
pink-ball drop, flat white frost card, flat noise smear with no relief, missing hand.

What changed, in one pass:
- Spreader slide REMOVED (and its bead). The smear now reads whole: violet head (#5b2a8c side) to rose body, rounded head
  instead of a ruler-straight edge, a denser violet rim inside the feathered outline and a pale lit line, plus a bump map
  (film a few microns proud, rim and head ridge higher, cell grain). bumpScale 3e-5.
- Glass edges: emissive cyan boxes gone. Now a soft green physical side (transmission, green attenuation, emissive 0.1)
  and a 45 deg polished chamfer strip on each long top edge; one additive specular streak (glint) on the clear glass.
- Frosted end: chassis frost mesh's material swapped (found by geometry width 0.02, throws if not exactly one) for a
  ground-glass grain colour + bump canvas, roughness 0.97. No marks, no text.
- Gloved index fingertip: own LatheGeometry (tip round, DIP and PIP knuckle swells) bent at both joints (0.36, 0.42 rad),
  nail plate flattened, pad squashed where it presses the frost; indigo nitrile physical material with sheen, mottle,
  stretch lines and knuckle creases (bump 7e-5). Comes in from behind the slide (yaw -1.2), hand out of frame top left,
  seated on the frost by measuring its lowest vertex. Soft contact patch under the tip. Not rigged (charge 2).
- Needle: ground to a bevel (vertex cut on the cylinder end), steel cannula visible through a translucent blue hub
  (transmission 0.72, blue attenuation) with luer lugs. Drop on the glass: lathe bead with a concave meniscus foot,
  clearcoat 1, rose attenuation, own contact patch, past the smear's tongue; a smaller bead at the needle bevel.
  Syringe laid (ry 1.8) so the tip is just above and short of the drop, barrel runs down to bottom right (fills the
  lower right, blurred).
- Camera pulled back to [0.0156, 0.152, 0.142] (about 21 cm), aim slide centre to (560, 400), so fingertip, whole smear,
  drop and hub are in frame. Slide still spans >= 0.70 (the check passes).
- Seats: counter a 0.62 (contrast warn cleared), hook+dek a 0.5 fade 220.
- Film rig now: glint-travels (fn: moves along the glass and flickers opacity), bead-trembles (fn: meniscus flex),
  needle-bead (pulse). spreader-push and smear-grows are gone with the spreader. Motion plate NOT run this round
  (showrunner runs it); if it says the slide does not act, add a blink on the glint or a pulse on the drop on glass.

No display string changed (kicker, counter, hook, dek, src all as before). FIG stays {}.

Renders this round: 5 (attempts 7 to 11 in this dir).
1. finger as two capsules read as blue pills; glint a cyan light sabre; syringe off frame.
2. bent lathe finger but only its tip in frame; syringe still off right.
3. finger from behind; needle visible, barrel off right.
4. camera pulled back: finger, smear, drop, needle, hub all in frame. qa WARN 0 fails 2 warns, contrast warn gone.
5. glove stretch lines and mottle, rounded smear head.
Gates at the last render: qa WARN, fails 0, warns 2 (top-loaded composition: bottom third 76% of mean craft density;
ROOM IN FRAME verdict). value_register ok (median L* 65.4, grey mid 0.000, vivid 0.860, near black 0.000).
Self score 7.9. Still weak: the fingertip is still smoother and more uniform than a real glove (no cuff, no seam);
the blurred white frost of the background slide at top is a bright patch near the kicker; the lower third is pad and
blurred barrel (qa top-loaded warn).

## Round 3 (rebuild, fresh artist)

Concept: concepts file #3, THE DROP, built new at the same path (round-2 file kept in out/2026-12-23/tmp/slide-02.r2.html
and runs/carousel/2026-12-23/round2/). Why #3, not #1: #1 (the pinch) puts two gloved fingers at the centre of the frame,
and the glove was the named defect in round 2 (the "violet sausage") and charge 2's open kit defect. #3 needs no person,
reads in one second (a needle has just set one drop from a node on bare glass), and its camera and scale (extreme macro at
needle height, about 5.6 cm from the bead) differ from frame 1 (studio microscope) and frame 3 (plan relief).
To keep the brief's acceptance ("the smear reads violet to rose"), finished smears lie behind it out of focus: what every
such drop becomes, so "each smear came from" is drop in front and smears behind.

Camera: perspective fov 26 from bead + [0.012, 0.023, 0.05] (about 24 deg above the glass), bead aimed at screen (500, 900)
by CH.aim. No horizon in frame (it struck the headline at render 13). Key az -150 el 34 (behind left), so the bead takes a
rim and throws its shade and caustic toward the lens. KEY_SCALE 1.1. Studio sweep (CH.studioOpts, y -0.002) for env only.
Slide: chassis glass_slide (smear off, frost on, frost re-skinned as ground glass), rotation.y 0.42; bead on bare glass at
local (-0.0085, 0.0062), 9 mm past the frost, 6 mm in from the near long edge so the green glass edge crosses the lower third.
Bead: lathe (3.4 mm across, 1.35 mm tall, meniscus foot), physical fluid rose #f0809e, transmission 0.42, attenuation
#e0466e, clearcoat 1, a soft map of suspended violet/rose cells (blurred, under the skin). Own shade (violet, offset away
from the key by the key's own angle) and an additive rose caustic inside it. Needle: 22 G, 25 mm, bevel cut at the tip,
bevel cap shows the dark lumen, cool brushed steel, translucent blue hub (mostly off frame top right), a small bevel bead.
Background: three chassis slides (frost off) carrying the round-2 macro smear texture (violet head, rose body, feathered).
Lens: develop draws the GL frame blurred 12 px (2x), a 6 px layer in a band around the bead (extended 260 px upward so the
smears behind read), and a sharp band of +-70 px with 120 px feather.
Type: TOP left, hook left 72 top 178 width 900, 2 lines (fit min 70 max 100 maxLines 2); dek data-follow 24 width 720,
3 lines. Seats: furniture a 0.6/0.5, hook+dek a 0.52 fade 200, dek a 0.3. Type sits over the far, soft pad and smears.
Film rig: bead-trembles (fn, meniscus flex), caustic-shimmers (fn, opacity and size with the bead), bevel-bead (pulse),
glint-travels (fn). Motion plate NOT run (showrunner runs it).
Checks: FIG must be {} (throws); slide spans >= 0.70 of frame width (throws). No copy string changed. FIG stays {}.

Renders this round: 6 counted (attempts 13 to 16, 18, 19; 17 was a JS redeclare error, not counted).
13. 9 cm camera: bead small and opaque violet, horizon line struck the headline (qa FAIL strikethrough, contrast 3.0).
14. 5.6 cm camera, 24 deg: horizon gone, bead a hero, but the glass invisible and bg frost a white card. qa warn contrast.
15. bead moved toward the near edge (green glass edge now crosses lower third), bg frost off, seats raised. qa clean.
16. bead rose not violet, caustic softened (was a pink LED ring), smears behind brought into the mid-blur band.
18. needle bevel was at the hub end (rotation sign): fixed, lumen cap, cells in the bead (read as sprinkles).
19. cells blurred under the skin, plain fluid for the bevel bead.
Gates at the last render: qa WARN, fails 0, warns 1 (ROOM IN FRAME verdict). value_register ok (median L* 64.4, grey mid
0.005, vivid 0.730, near black 0.000).
Self score 7.6. Still weak: the glass reads mostly by its near green edge, the top surface carries no reflection, so the
bead can look as if it sits on the pad; the bead is close to a gel dome (no refracted grid seen through it); the bottom
fifth is quiet pad under the footer; the needle's blurred upper half shows banded streaks.

## Round 4 hard-fail (fresh artist)

Why: panel_ready check_ground refused the frame (quietest band y 46 to 56 percent measured 1.59 residual std, floor 4.0).
Kept the deck's selected round-2 file (concept, composition, copy, FIG {}, claim ids all unchanged; backup in
runs/carousel/2026-12-23/round4pre/slide-02.html). Cause: the pad's grain was sub-pixel (512 px tile over 12 mm) and the
develop pass blurred everything off the slide's band by 9 px, so the near pad was a smooth gradient.

What changed, one pass plus two tuning renders:
- THE PAD CREPE: the underpad's colour and bump canvases now carry wrapped radial pebbles (5200 per 12 mm tile, radius 5 to
  13 tex px, so about 2 to 4 px at 1080), drawn in both the colour map (alpha 0.11/0.10) and the bump map (bumpScale 5e-5),
  so the tooth is lit by the key (az -40 el 42), not laid on the frame. Wrapped across tile edges so no seam.
- THE LENS, depth graded: full 9 px blur, then a 2.5 px soft layer over a +-560 px zone around the slide axis
  (LENS_SOFT), then the sharp +-300 px band as before. The near pad reads as paper in soft focus; the far pad and barrel keep
  the full blur.
- r2 fixes: OPPOSING THUMB added (same lathe finger function, wider and shorter, one joint, rolled 1.15 rad so its pad
  faces the glass, yaw 0.5, lying on the pad against the frosted end's near edge, hand out of frame left; seated by its
  lowest vertex; own contact patch); the index and thumb now pinch the frosted end. Glove saturation down a step
  (#4048c6 to #5257b4) so the smear stays the strongest violet. Nail free edge, side walls and cuticle fold in the bump
  (blurred), and a pad crease at the last joint. Camera lowered from [0.0156, 0.152, 0.142] to [0.0156, 0.128, 0.165]
  (same distance, about 38 deg elevation instead of 47).
- Not rigged: the thumb (charge 2). Film rig unchanged. Motion plate not run (per prompt).

Renders this round: 3 (attempts 21 to 23; attempt 20 was the baseline re-render of the unchanged file).
21. crepe too strong (band 2 13.3, read as static), thumb a second sausage over the frost.
22. crepe halved (7.2), thumb moved left and rolled, it reads as a thumb pad against the near edge.
23. crepe trimmed (band 2 5.99 native), nail lines softened.

Ground measure (exact panel_ready formula, native 2160x2700 as the gate reads it): bands 18.29 / 5.99 / 31.83.
At 1080x1350: 15.19 / 6.99 / 43.06. Both clear 4.0.
Gates at the last render: qa WARN, fails 0, warns 2 (top-loaded composition, bottom third 71% of mean craft density;
ROOM IN FRAME verdict). value_register ok (median L* 62.8, grey mid 0.000, vivid 0.857, near black 0.000).
Accent: this frame never used #E0956A (no lymphocyte drawn), still none.
Self score 7.6. Still weak: the thumb and index are smooth nitrile tubes at the left edge (big, near the lens), the thumb's
shade on the frost reads as a round grey disc; the lower third is pad under the navy type seat (qa top-loaded warn).
