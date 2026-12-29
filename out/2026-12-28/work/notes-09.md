# notes-09, frame 9 of 9 (the open question), round 1 artist

## Concept (concepts file: runs/carousel/2026-12-28/briefs/slide-09.concepts.md, pick 1)
Two blue steel index_drawer drawers lifted out of their catalog, set side by side on a honey butcher block counter
against a cerulean plaster wall in morning window light, fronts toward the lens. Left: exactly FIG.test_alerts (97)
manila cards. Right: empty, set nearer (ZE 0.12 vs 0.0) so it is nearer and draws wider; bare scratched steel floor
plate and its teal pressboard guide. Picked because full vs empty reads in one second and the count is checkable.
Cabinet dropped after render 3: a desktop file's lid filled half the frame as a flat slab holding the type.

## Camera and light
Fixed pinhole plan (python arithmetic): FROM [-0.03, 0.34, 0.52], look [0, 0.06, -0.05], fov 50 (about 26 deg down,
not the brief's 40, so the wall shows above the drawers for the type). Rear rims at about y 520, throws if outside 470..580.
Key: chassis declared light az -48 el 34 (front left) via TXT.deckRig + CH.rigSpec(W,1.6,4096), unacne 0.0006,
plus a warm non-shadow bounce DirectionalLight 0xffc89a 0.55 from front right. TXT.studio(CH.studioOpts + w5, radius .05,
y -.045, hemi 1.0) for env/room; own wall mesh 'wall-plaster-paint' 0x2f7fe0 at z -0.275 (studio wall rendered pink).
Leaf gobo: leaf ShapeGeometry meshes with colorWrite:false/depthWrite:false (invisible to the lens, cast only),
placed on the key's ray through target spots (cards, right counter, one wall spot at the right).

## Type
Hook centred top 132, width 900, 2 lines over the wall; dek centred under it (data-follow 14). CH.seat hook+dek a .5,
extra dek seat a .35, furniture seats .45/.55, footWash .5.

## Checks in code
FIG keys exactly test_alerts; full drawer userData.cards and counted 'card' meshes == FIG.test_alerts; empty == 0;
empty drawer nearer the lens and drawn wider than the full one; rear rim y in range.

## Motion (probe ok, changed_share 0.083)
oak-branch swing (leaf shadows stir on the cards), drawer-empty fn slides 3 cm toward the lens over 9.5 s,
front-card fn leans the full drawer's front card forward.

## Renders (7, one over budget)
1 cabinet + lid, too close, white lid clipped. 2 navy cabinet, lid became a flat type slab. 3 solver, lid still dominant.
4 solver diverged (low camera). 5 fixed camera, drawers on counter, wall pink. 6 own wall cerulean, site line struck by
empty drawer label (qa FAIL). 7 empty drawer nearer (ZE .12), leaf spots trimmed, bounce light: qa WARN 0 fails, VR ok.

## Still weak (next artist start here)
- Dark navy, near-black patches on the counter hugging both drawers and bottom left. Probably TXT.contact(R, full/empty)
  (big dark falloff). Remove those two contact calls; the shadow map already gives contact. Counter wood barely reads.
- Steel floor of the empty drawer reads pale lavender; scratches faint. Could use darker scratches or a warmer tint.
- Wall plaster speckle from the surface pass plus the seat's navy cloud; a critic may call it blotchy.
- No enamel edge wear on drawer fronts yet (brief asked "worn bright at the edges").
- qa warn: top-loaded composition (bottom third lower craft density).

## Repair round (fresh artist, 2026-12-29), 5 renders incl. one baseline
Findings fixed in one pass (r1-slide-09.json, flow.json, owner ruling):
- Near black void gone: removed TXT.contact(R, full/empty) (it made the dark blobs); the honey butcher block now reads lit and warm to the frame foot, contact from the key's shadow map. VR near black 0.000.
- Wall: own canvas radial gradient (#357fe0 to #1a52b8), txSurface false (no mottle); dropped both wall leaf gobo spots; one hook+dek seat a .42 fade 160 (extra dek seat removed). Dek worst point contrast 4.5.
- Empty drawer floor: 1024x2048 brushed grain (2600 strokes) + 260 scratches (70% along, 30% across), metalness .2 rough .5 warm tint, anisotropy 16, txSurface false. A window mullion gobo (invisible bar on the key ray) lays a shade band across it.
- Full drawer: each card gets its own bowed geometry, random lift/tilt, one of six manila tones (handled paper).
- THE ACCENT: every card carries a child lime tab (0.026 x 0.012, x -0.036), MeshBasicMaterial 0xB6E83E toneMapped false fog false (base pre-compensated for the grade). Renders near #C1FC14, Lab distance about 9.8 from #C8F22B; covers 1.8% of frame (pixels within 60 RGB sum of hex). Check throws if tabs != FIG.test_alerts or any tab in the empty drawer. Tabs are children so the front-card lean carries its tab.
- Motion probe ok, changed_share 0.0517.
Gates: qa WARN 0 fails (ROOM IN FRAME verdict; dek worst point 4.5 box mean 4.9), value_register ok.
Still weak: the lime tabs, unlit, merge into one flat strip at 432 px; drawer fronts have no enamel edge wear; bottom third softened by footWash.

## Round 3 (final) rebuild, 2026-12-29, 7 renders (one over budget, to confirm gates on the last scratch tweak)
Ruling applied: NO lime anywhere (flagged-tab material and every lime tab removed; studio accentStrip 0 so no accent-coloured light).
Concept now: a blue enamel card catalog, 6 columns x 5 rows, built in the slide (body, rounded face frame rails and stiles,
enamel top 0.52 deep, navy-violet cavities 0x26206a round the two open cells). Neighbours are kit index_drawer count 0 pushed
home (pull, label). Every front gets: dull card label recessed behind a clear film (MeshPhysical opacity .22) in a chrome rim,
4 to 7 worn bright steel slivers on its edges. Zinc plated slide rails (+ lip) on both sides of each open drawer, running back
into the cabinet. Cabinet stands on the studio floor (its base and the floor show under the footer, so both corners are clean).
- Full drawer: front face z 0.335, all FIG.test_alerts cards outside the cabinet. Each card: own bow and curl geometry, height
  scale .95 to 1.03, lift, x jitter, lean +-0.035 rad, one of six manila tones, a worn top edge strip (3 tones) and a dark
  'card-gap-shade' strip behind its top (the shadow line). Guide tabs teal, coral, amber on cards 9 28 47 66 85 (of the 97,
  check throws if not 5). Checks: cards == FIG, empty holds no paper.
- Empty drawer: front z 0.365 (pulled further, rear still inside), camera offset x +0.03, so nearer (dE < dF) and wider
  (wE > wF), both throw. Floor: brushed canvas grain (short strokes, low contrast) + 46 geometric scratches (85% along,
  light zinc / lavender groove), paperclip TXT.tube mid floor, two dust lines at the back and left wall.
- Camera [0.03, 0.72, 0.89] look [0.015, 0.1, 0.12] fov 40, about 45 deg down (python pinhole search: cabinet face top below
  y 950, empty front's corner (<=2080, <=2420), full front >= 70 px from left). Key: deck rig az -48 el 34, colour lerped
  .45 to 0xffe6c4 (warm window); warm bounce 0xffc089 .65 from front right. Window sash cross (invisible gobo bars) on the
  key ray over the empty floor: four soft panes of light.
- Type: hook left 80 top 118 width 920 centred 2 lines, dek left 100 width 880 centred, 3 lines, all over the cabinet's enamel
  top and the wall strip; seat hook+dek a .46, footer seats .6, footWash .4.
- Motion: drawer-empty-slide fn (slides 0.16 m home and back out over 6 s), cards-riffle fn (a lean wave runs front to back
  through the 97 cards every 3.2 s, at rest at t 0). Probe ok, changed_share 0.0811.
Renders: 1 first cabinet (too many small closed drawers, src struck by a label rim: qa FAIL); 2 flat camera (interiors hidden);
3 steeper, interiors still small, cavity electric blue; 4 45 deg, full pulls, both drawers whole (big win); 5 sash gobo, warm
key, floor tint, wear slivers; 6 geometric scratches (too dark, read as ink); 7 scratches toned down.
Gates (render 7): qa WARN 0 fails (ROOM IN FRAME verdict only), value_register ok (grey mid .047, vivid .757, near black 0).
Still weak: frame is mostly one blue (warmth only in the cards, floor, tabs); a thin dark line along the left of the empty
floor and a short one at its front (likely a gobo bar or rim shadow) not traced; window light patch soft rather than hard;
the teal pressboard guide in the empty drawer is a flat-ish slab.
