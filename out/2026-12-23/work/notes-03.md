# notes-03, What the AI sees (first build)

## Concept (concepts file: runs/carousel/2026-12-23/briefs/slide-03.concepts.md, pick 1)
The phone photo's field rebuilt in three.js as terrain at cell scale, shot at a raking three quarter (not plan: standing
charge 1, and the Reel needs parts that move, which a txbench relief can't). Exactly FIG.cells_per_image lymphocytes
(violet nucleus dome, clumped chromatin map and bump, on a rose cytoplasm cushion), pale biconcave red cells (lathe,
DoubleSide) and lilac platelet flecks on lilac stained glass. Every lymphocyte stands in a bevelled extruded detection
rail that casts: gold #E0956A (metal, faint emissive) on the intermediate-to-large ones, quiet violet acrylic on small.
Large split = round(0.3 * FIG.cells_per_image), illustrative ("drawn to illustrate" is already in the brief's dek).

## Camera, light, type
- Perspective fov 30, from [0, 15.5, 15] to [0, 0, -2.2]; no horizon in frame. TXT.sky(R, W) for IBL, Fog 0x5a5fd6 18 to 36.
- Key: chassis az -55, el 30 (lowered from 38 for casts), CH.KEY_SCALE 1.35, environmentIntensity 0.62.
- Type bottom left: hook fitted 74 to 92 px over 2 lines, dek 28 px, block bottom anchored so the dek ends at y 1168.
  Lymphocytes are placed (rejection sampling with screen projection) only in the band y 150 to (hook top - 46), so
  the near field under the type holds red cells only.
- Shallow microscope focus in develop: a 10 px (2x) blur at the far top and near the type, a 34 px blur deeper under
  the type (this is what cleared qa's "text struck by a drawn rule" fails from red cell rims). An indigo far falloff
  gradient at the top seats the kicker and counter.
- Pills: gold pill on one large cell, .lab.plain (0.86 navy) on one small cell, chosen by least overlap, clamped to 84
  to 996 px, each with a CSS notch pointing at its cell.

## Checks in code
FIG integer; placed count == FIG; drawn large + small == FIG; scene groups named *-lymphocyte-* == FIG; rails == FIG;
pills sit on the right class.

## Acting (TXT.act)
scan-bar drive (cold white emissive bar along +z, starts off frame at t 0), detections fn (each rail flashes as the bar
passes), gold rails pulse (amp 0.035). TXT.film with develop, 9.5 s.

## Renders
1. First look: good read; RBCs blue, pill outside the safe margin, 7 qa fails (RBC edges under dek and site line).
2. Glass more lilac, RBC salmon, more RBCs, nuclei matte, env 0.62, pill placement + notch. Still qa fails, RBC torn blue dimples.
3. Two level defocus (fails cleared, qa WARN), RBC receive shadow off.
4. Far indigo falloff at top (blotchy furniture seats gone).
5. RBC DoubleSide (the torn blue was culled lathe faces), kicker seat 0.46.
6. Deeper RBC dimple, more matte nuclei. qa WARN (0 fails), value_register ok (vivid 0.52, grey mid 0.003).

## Still weak
- The cells sit on an even spacing that can read as laid out, a little like a specimen layout; nuclei still a touch
  glossy (candy). A rework could pack the field denser (red cells crowding into box corners, a few overlapping cells)
  and make the cytoplasm more translucent.
- The bottom 45 percent is type on a defocused blue field: composed, but the art owns only the top 55 percent.
- qa warns left: dek worst point 4.2 (mean 4.8), kicker worst point 4.3 (mean 4.9), both under 4.5 at one point.

## Motion plate
- First strict plate run (after render 6) was killed by the 30 min background limit: each Reel frame ran two full
  2160x2700 canvas blurs in develop. No verdict was printed.
- Fix made after render 6: the defocus pass now blurs at a quarter of the canvas (BQ = 4) and scales back up. It should
  look the same, but the t = 0 still has NOT been re-rendered since this change (six renders used). Re-render the still
  once to confirm it before the critic reads it.
- A second strict plate run was started (log: out/2026-12-23/work/render-03/plate.log). The coordinator then said to
  stop strict plate re-runs because they starve the shared GPU, and plates are re-run one at a time in Phase 19b. So no
  plate verdict is on record for this frame. Rigged actors: scan-bar:drive, detections:fn (rails flash as the bar
  passes), gold-rail-N:pulse.
- The second plate run ended with exit 143 (terminated, no verdict). Phase 19b needs to run the plate for this frame.

## Round 2 (rework, fresh artist)
Findings fixed (r1-slide-03.json; flow.json has no must_fix on frame 3, it names 3 as the one frame where gold already means right):
- Plate gone: `#l-small` lost its inline `background:rgba(15,31,92,0.86)` and now uses the chassis/TXLOOK `.lab.plain` style (notch rgba 0.55). The navy veil under the type is gone too: hook/dek seat a 0.55 to 0.36, the 34 px deep blur removed (one 6 px near and far soft focus only). deck_chassis: ok.
- No sky, no void: `TXT.sky` removed; `TXT.studio(R, CH.studioOpts() + {w 140, d 140, h 44, radius 8, y -0.08})` is the room and light (render verdict "ROOM IN FRAME", print_ban's place_verdict reads it as `shown`). Fog pushed to 26 to 50 so the far field reads as cells, not haze; far indigo gradient 0.62 to 0.46.
- Camera tipped toward plan: CAM [0, 19.5, 13.5] to LOOK [0, 0, -2.6], fov 30 (still raking: rails show top, front, cast).
- Quiet made in the picture: the smear ends at a feathered edge (Z_EDGE solved in screen at BAND.y1 + 4) into bare glass where the stain pooled: `pooled-stain-margin` plane (2048 px canvas, wandering blurred tide front, dried clouds, drying rings, grain), red cells thin out past the edge and flow around the type boxes (screen space `clearOfType` against hook, dek, src, site, kicker, counter), plus 240 glossy `stain-droplet-glaze` beads that catch the key. This keeps qa's bottom third craft density (first try without them failed "top-loaded composition").
- Pills off the boxes: each pill's screen rect is reserved first (large at 300,418; small at 600,232), its own cell is seated under its notch by unprojection, every other lymphocyte is rejected if it touches a reserved rect. All 38 countable by eye. New checks: large split == round(0.3 N), notch inside its pill.
- Red cells: deeper biconcave lathe (centre 0.006, rim 0.086) and vertex colours, pale centre to rose rim.
No copy, figure or claim id changed. Pill font stays 24 px. No display string changed.

Renders (round 2): 7 fail (37 of 38 placed? no, 31 placed, camera too close), 8 qa FAIL (horizontal tide lines struck hook, bottom third dead), 9 qa FAIL (density), 10 qa WARN (strays + droplets), 11 fail (37 placed: gap 0.09 to 0.06), 12 WARN (23 px pills tiny-text), 13 WARN 1 (24 px), 14 WARN 3 (stronger mottle, wider tide front; a dek line "rule could not be measured" warn, nothing visible by eye).
Gates at the end: qa WARN fails 0 warns 3 (ROOM IN FRAME verdict; two "drawn rule could not be measured" on dek line 1), value_register ok (vivid 0.726, grey mid 0.001, near black 0.001). deck_chassis ok.
print_ban still FAILS as run, but only because it reads the stale deck report out/2026-12-23/render/render_report.json (round 1 render, 06:52). My render report (work/render-03) gives the verdict `shown`; it will clear when the showrunner re-renders the deck into render/.
Motion: rig unchanged (scan-bar drive, detections fn, gold-rail pulse); plate NOT run this round, per the showrunner.
Still weak: the pooled-stain margin reads as an even electric violet band under the type; its front wave is mostly hidden by the near soft focus. A next pass could let the field's last cells straggle deeper on the right and make the stain front visibly lobed.

## Round 3 (rebuild, fresh artist): concept 3, THE SORTING SIEVE
Built new at the same path (round-2 slide is in runs/carousel/2026-12-23/round2/slide-03.html).
- Picture: a stainless test sieve (lathed frame with rolled lip, mesh clamp ring, plain-weave mesh built wire by wire as
  TubeGeometry with over/under waviness) held in a retort stand ring (enamelled cast base, chrome rod, boss head, screw
  knob, arm, support ring) over the kit `petri_dish` (open, scale 86, agar tinted eosin 0xeca4cb, colonies 0, lid removed
  from the group because its cast stained the sweep). The 11 intermediate-to-large lymphocytes sit on the mesh, each with
  a gold anodised torus ring; 17 small ones settled in the dish and 5 falling between, each with a thin violet ring.
- Checks in code: N = FIG.cells_per_image; N_LARGE = round(0.3 N) (illustrative, dek says drawn to illustrate); aperture
  (pitch - 2 wire) must lie between small and large diameters or throw; seated large == N_LARGE; dish + falling == N - N_LARGE;
  scene groups *-lymphocyte-* == N; gold-ring-* == N_LARGE and every gold cell is on the mesh; pill notches inside pills;
  small pill wholly over the agar (screen polygon test).
- Pills: large pill auto-placed above a mesh cell (search over offsets, fewest cells hidden). Small pill's quiet is
  reserved first on the agar's front middle, its own cell seated under the notch by ray to the agar plane, other dish
  cells rejected under it, so all 38 stay countable.
- Camera: perspective fov 34 from [2.2, 12.2, 23.5], aimed so [0.6,1.6,-0.9] lands at (560,880). Key az -55 el 38
  (chassis), KEY_SCALE 1.25, env 0.85. Studio sweep w120 d70 h50 r14 with own colours floor 0x6a80e8 wall 0x3f52cc
  top 0x2c3aa8, accentStrip 0 (the studio's accent strip reflected gold on the steel frame), softbox 3.0. No TXT.sky.
- Type: top left on the quiet sweep wall, hook fit 78 to 96 over 2 lines, dek 28 px 880 wide, 3 lines. CH.seat a 0.44.
- Acting: sieve-gyrate fn (shaker gyration, ramps from rest), falling-cell-0..4 fn (fall and loop, tumbling), gold-ring-N
  pulse. TXT.film 9.5 s. Plate NOT run (per showrunner).
- Renders: 1 pale cream sweep, steel read copper (value_register vivid 0.171 refused, contrast warns); 2 blue sweep,
  bigger nuclei, qa FAIL dish edge through site line; 3 dish moved, metals cooled, same strike + c4; 4 dish scaled 86,
  recomposed: qa WARN, vr ok; 5 falling cells moved to the visible front, nucleoli darkened (they read as eyes);
  6 camera lowered to el ~28 and sieve raised so the fall reads; small pill struck dish rim (FAIL); 7 pill kept on agar
  but hid cells, lid shadow; 8 lid removed, pill strike from cells (FAIL); 9 failed render (dish packing); 10 reserved
  pill quiet: qa WARN fails 0 warns 3, value_register ok (vivid 0.869, grey mid 0.002, near black 0.000).
  Renders went past six only to clear qa refusals.
- Gold share measured on the png (hue 0.03 to 0.11, sat > 0.35, v > 0.55): about 1.7 percent of the frame (rings + pill).
- qa warns left: hook worst point 4.4 (mean 5.0), dek worst point 3.9 (mean 4.3), ROOM IN FRAME verdict.
- No copy, figure or claim id changed.
- Still weak: the sieve frame wall reads as a plain lavender band (satin, little detail, no brushed grain visible at feed
  size); the stand base is an electric blue slab; the dish cells pack a little evenly. A next pass could add a stamped
  rim band and brushed streaks to the frame and make the base deep navy cast iron with a fillet.

## Round 4 hard-fail (fresh artist, rework in place of the round-2 smear version; r3 sieve findings do not apply)
Fixed both r2 fixes (r2-slide-03.json) in out/2026-12-23/slides/slide-03.html; copy, FIG, claim ids, pill text and the 11 + 27 split (N_LARGE = round(0.3 N), all checks kept) unchanged.
- Coverslip edge is the band's cause: `coverslip` (TXT.roundedBox 46 x 0.1 x 22, r 0.045, `coverslip-glass` physical, opacity 0.12, clearcoat 1, lifted to y 0.11 clear of the red cells, no cast) whose far edge sits at CS_Z = Z_EDGE + 0.3; a glass lip cylinder (`coverslip-edge`) along that edge and one specular streak (`coverslip-streak`, MeshBasic with a canvas map peaking at u 0.4, narrow) across the frame. New check: throw if any lymphocyte reaches past CS_Z - 0.08.
- Pooled stain: margin texture rewritten. The old blurred wandering front is gone; the stain now wicks right under the lip (front at CS_Z - 0.14, 5 px blur, small capillary ripple), deepest meniscus rgba(58 to 64, 36 to 40, 166 to 172) for 0.2 past the edge, then the band. Red cells and platelets that would straddle the lip are rejected, so the edge runs unbroken.
- Type: DEK_BOTTOM 1168 to 1184, BAND.y1 = hook top - 66 (was 46) so the edge has clear air above the headline (the first try put the lip in the hook's glyph band: qa FAIL "text struck by a drawn rule").
- Detection boxes: satin anodised aluminium (`gold-anodised-satin-alu` metal 0.62 rough 0.38, `violet-anodised-satin-alu` metal 0.55 rough 0.42, txSurface 'brushed'), softer bevel (bevelThickness 0.45 t, bevelSize 0.4 t, 6 segments, corner radius 2.2 t), gold taller and thicker (H 0.17, T 0.056) than violet (H 0.08, T 0.034), and a faint key glint tube along each box's left and near top edge (key az -55 is front left). Glints cast no shadow.
- Renders this round: 1 baseline (round-2 state), 2 failed (JS `-x ** 2` syntax), 3 qa FAIL (lip struck hook), 4 pass, 5 streak sharpened and gold glint up, 6 final. Counted toward six: 5.
- Gates at the end: qa WARN fails 0 warns 2 (top-loaded composition: bottom third 74 percent of craft density; ROOM IN FRAME verdict). value_register ok (vivid 0.730, grey mid 0.001, near black 0.001). Gold share measured on the png about 6 percent.
- Motion: rig unchanged (scan-bar drive, detections fn, gold-rail pulse); plate NOT run, per the prompt.
- Still weak: the band under the coverslip is still a large even violet field (now with a cause); the near-field strays under the glass are blurred and few, hence the top-loaded warn. Self score 8.1.
