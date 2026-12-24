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
