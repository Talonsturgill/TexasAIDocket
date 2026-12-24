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
