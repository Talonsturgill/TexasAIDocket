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
