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
