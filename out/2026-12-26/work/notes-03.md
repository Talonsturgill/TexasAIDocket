# notes-03 (frame 3, The jobs)

Concept (1 of 3 in runs/carousel/2026-12-26/briefs/slide-03.concepts.md): THE HAT WALL, RAKED. A turquoise painted plywood
board (7 x 3 sheets of 4x8, 3 mm seams, on pine furring) on a cobalt painted CMU wall carries FIG.jobs_presented galvanized
J hooks in 10 rows (COLS = 500/10); the 10 columns nearest the lens (HATS/10) carry glossy accent yellow hard hats in one
solid block, the other 400 hooks are bare and run away along the wall casting raked shadows. Picked because the count is a
physical object anyone reads (a hook with no hat is an empty job), and it avoids frame 2's bench and frame 4's sand.

Type: top right, right aligned, hook 2 lines (left 300 w 700 top 150), dek under it (left 500 w 500), on the quiet deep
cobalt wall above the receding far end. CH.seat a .3 fade 200.

Camera: level PerspectiveCamera with lens shift (setViewOffset, full height 2*HOR, HOR 1112 px, focal 901 px), eye 1.15 m,
yaw 35 deg off the wall, 2 m left of the near end and 4 m out. Verticals plumb. A check throws if any corner hook/hat
projects outside the frame (crop honest, all 500 in frame).
Light: TXT.deckRig with light {az -72, el 19} (raking from the left, camera side), KEY_SCALE 1.45, 4096 map, normalBias .004;
plus a warm SpotLight 'window-pool' (430, angle .7, penumbra 1) on the near end so the far upper wall stays deep cobalt.
Room: TXT.studio (w170 d12 h90 r.05, env .62 hemi .4) with my own block-wall plane, navy rubber cove base, epoxy floor plane.
Models: all built in the slide (no kit hard hat exists): hook = merged tube J + ball tip + rounded plate + 2 screw heads,
InstancedMesh x500; hat = lathe oval shell + rim bead + front peak + 3 crown ribs, CH.capPaint, InstancedMesh x100;
navy webbing chin straps on ~45% of hats. Checks: FIG keys exact, counts fill whole columns, instance counts == FIG.
Film: TXT.act fn 'hard-hats-sway' (each hat sways on its hook) and 'chin-straps-swing'. Probe: ok, changed_share 0.041.

Renders: 1 hats faced inward (lathe winding), fog pink, wall edge visible, near column cropped. 2 lens-shift camera, profiles
reversed: reads. 3 own cobalt CMU wall (studio wall was cFoot pink). 4 floor plane, cove, straps moved behind visor, hats out.
5 warm spot pool (too strong, washed), qa strike on claim ids from wall/floor line, fixed by HOR 1112. 6 spot 430: final.
Gates (render 6): qa WARN fails 0 warns 3 (ROOM IN FRAME verdict; busy art under hook and dek, edge density .04, the block
joints); value_register ok (vivid .93, grey mid .002, near black 0).
Still weak: the far half of the board reads a little smooth and the bare hooks are thin at 432 px; the block wall joints sit
under the type (qa busy warn); the near hats' faces are bright and slightly flat-yellow.

## Rework round 1 (second artist, 2026-12-26), from r1-slide-03.json (7.4, crafted 6)
Findings: board a paper thin flat card with no edge or fixings; hats one identical glossy instance (emoji on a chart);
hook shadows too faint to count the bare side; no visible frame edge at the far right end.
Changes, one pass (backup of the pre-rework file: out/2026-12-26/work/slide-03.pre-rework.html):
- Board: battens now 0.07 m stand-off (2x3 on flat); a rounded 1x4 pine trim frame (wood grain map+bump, txSurface wood)
  boxes all four sides, proud of the paint, giving a lit top edge, a shadowed underside and a closed far end; a pine
  ledge under the board adds a second lit edge; 228 zinc screw heads along the batten lines; veneer grain and bump
  stronger (bumpScale 1.7, roughness .84 to kill pale env glints).
- Hats: per instance yaw +-0.65 rad (visors point different ways), roll +-0.15, tilt, scale .95 to 1.04, instance colour
  .84 to 1 (still the accent family), worn paint map and bump (scratches, dust) on a clone of CH.capPaint (mergeParts now
  keeps uv); chin straps on ~72% with a random hang angle. Hats seated so the hook sits inside the crown (render 2 had
  the hook tip poking through the shell).
- Light: key el 19 -> 13 for longer rakes, shadow frustum 13 -> 10.5 at 4096, radius 1, env .5 hemi .34; hooks thicker
  (r .0105) and longer (tip .163 m). The bare 400 now read as a field of cast J marks out to the closed end.
- Crop check extended to the far trim corners (throws if the frame edge leaves the picture).
Renders: 3 (r1 frame+hats+light; r2 hats over hooks fix, roughness). Gates: qa WARN fails 0 warns 3 (ROOM IN FRAME
verdict, busy art under hook .05 and dek .04 from block joints); value_register ok (vivid .87, grey mid .003, near black .002).
Probe ok, changed_share .0465. Still weak: hats are one lathe model, so at full size the block still reads slightly
cartoon glossy; floor at the foot went dusky violet rather than warm orange; block joints under the type (qa warn).

## Rebuild round (round 3, fresh artist, 2026-12-26), from critiques/rebuild.md and r2-slide-03.json (7.8)
Kept the hat wall concept (rebuild.md's staging line for 03 names hard hats; concept 2 was passed over as chart-like) and
restaged it. Type box unchanged (top right). Backup of the round 2 file: out/2026-12-26/work/slide-03.pre-rebuild.html.
- Hats now hang UPRIGHT, crown up, hung by the suspension on the hook (hook tip inside the crown), front peak out into the
  room and turned toward the lens (yaw -0.45 +-0.35). Brim, front peak and centre ridge read in profile at 432 px. Scale
  1.14 to 1.22. Shell DoubleSide; a navy woven suspension disc + headband ring (InstancedMesh 'hat-suspensions', same matrices)
  closes the crown so the upper rows, seen from below, show a dark underside, not a see-through shell.
- Chin straps re-shaped to hang as a loop under each upright hat.
- Hooks darker galvanized (0xa9b3c0) so they read on the turquoise; key az -76 el 9 (was -72/13) for longer crisp hook
  streaks; studio env .42 hemi .27 for more shadow contrast.
- Camera: eye 2.05 m (was 1.15), yaw 36, CD 3.5, CA 2.25, lens shift HOR 905. Whole board with all four trim ends in frame.
Renders: 1 upright hats, eye .85 (upper hats see-through). 2 suspension + eye 1.5: qa FAIL wall/floor line struck claim ids.
3 eye 2.05 HOR 990: FAIL, same strike. 4 HOR 830: FAIL strike + board touched dek. 5 HOR 905 yaw 36: pass. 6 closer
camera, lighter suspension (0x39448e): pass (kept; render 5 file kept as work/slide-03.r5.html, board slightly larger/left).
Gates (render 6): qa WARN fails 0 warns 2 (ROOM IN FRAME verdict); value_register ok. Probe ok, changed_share .0674.
Still weak: the floor bottom right is a large plain orange area and there is a quiet blue strip left of the board; the
upper rows' dark suspensions could read as bowls; hats at 432 px are small (about 20 px).
