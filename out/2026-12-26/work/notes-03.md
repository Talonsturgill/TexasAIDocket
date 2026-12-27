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
