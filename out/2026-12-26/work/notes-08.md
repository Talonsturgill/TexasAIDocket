# notes-07, frame 7 "The way out" (c20 c22), 2026-12-26

## Concept (concept 1 of runs/carousel/2026-12-26/briefs/slide-07.concepts.md)
Worm's eye from the sand track of a dune crossover, 0.4 m off the sand, looking out through an open galvanized pipe
beach gate to the Gulf. Latch post on the left with a loose chain hanging off a hook (open brass snap at its foot), hinge post
right of centre with the leaf swung 95 degrees back toward the camera so it stands in front of the fence and reads whole.
Silvered cedar slat sand fence (instanced slats, three wire rows, stakes every 3 m, sag, drift burial, landward lean) off both
posts; sea oats (custom clumps: arching blades plus nodding panicles of flat spikelets, back-light translucency shader) on
the hummocks. Two tyre ruts in the heightfield through the gap, chevron tread decals on the crest ruts, faded rut decals on
the beach to the swash. No vehicle, no person, no yellow.

## Camera and light
- Local shore frame G (chassis coords, Gulf toward -z) is turned about y so the deck's own key (az -50 el 20, no override)
  stands 26 degrees left of the view, over the water, off the frame's left edge: backlit, long shadows run toward camera right.
  Sky from the deck world W (v2wonder), so the sky glow and the key agree.
- fov 54, camera solved in code: hinge post top at x 760, latch at x 160, horizon row 800; camX in the left rut side (tx - 0.4).
- CH.beach (dune 0) and CH.sea (tint 0x3fe6cf, mid 0x19c2bd, deep 0x1683c8, foam 0.4) are re-parented into G with G.add
  (NOT attach: attach kept them in world coords and broke render 1).
- Own dune heightfield: ridge (1.85 m dune face from z 12.4 to 20.8, then 0.45 m more), mounds beside a cut, ruts.
- Kit: K.make('ranch_gate', {w 2.3, open, fence:false}) at scale 1.3, posts recoloured galvanized, kit chain removed,
  own chain; rust weep stains under welds. Rig: CH.rigSpec(W,16,4096) + CH.rigOpts.

## Figures
FIG {exit_months: 6}. The art draws no count (no honest count exists in an open gate); the code checks FIG's keys and that the
headline prints FIG.exit_months + " months", and throws otherwise. Copy verbatim, no labels.

## Motion
TXT.act: gate leaf swing (y, 0.05 rad, 6.2 s), loose chain swing (x, 0.22, 2.3 s), 18 near sea oat clumps swing.
Probe: ok, changed_share 0.0313, no unrigged, no weak.

## Renders
1. world mismatch (attach bug), gate tiny, dek contrast FAIL 3.0.
2. (failed) camera solve target bug.
3. gate bigger, sea ahead; leaf swung landward off frame right; ruts invisible.
4. leaf aimed seaward, end on behind the post: unreadable.
5. oblique gate, leaf seen behind the fence: cluttered, gate small.
6. narrow 2.3 m leaf swung back toward camera, hinge at 760, latch 160, horizon 800, type lifted. qa WARN fails 0 warns 2,
   value_register ok. FINAL.

## Still weak (for a rework)
- Foreground: the bottom third is plain sand; ruts read only as soft troughs and the chevron tread decals do not show at all
  (check the alphaMap decal, opacity, or press the tread into the heightfield).
- Breaker faces render violet blue (backlit foam and faces under the violet fill); want more turquoise.
- Fence slats read mauve in the back light; sea oats sparse on the left hummock.
- Welds were red blobs in render 5; toned to galvanized brown in 6.

## Rework round 1 (2026-12-26, frame now 08 / 09, fresh artist)
Findings: r1 critique 7.2 (planned tyre tracks and open padlock missing, empty lower 40 percent, gate small, smooth rods),
flow must_fix (eventless lower third, tracks missing), gates.md (fill the bottom third with evidence or seat type there).
Changed, in one slide (backup of the pre-rework file: out/2026-12-26/work/slide-08.pre-rework.html):
- Camera closer and lower in frame: HINGE_X 900, LATCH_X 118, HOR_Y 915, EYE 0.42, camX centred between the ruts
  (tx + 0.05) so both ruts run in from the bottom corners and converge on the opening. Posts now frame the type column.
- Leaf re-aimed AFTER the camera solve (sweep, end at least 2.9 m from camera, nearest x 985): it now swings wide past the
  right edge (an open leaf toward camera with posts at the frame edges can't also stay whole; checked by a debug sweep).
- Ruts deeper (0.11 m) with crisp berms tinted light; floors darker. Tread decal rebuilt as an RGBA chevron (dark groove,
  lit lip), lifted 0.018 m, lug pitch about 0.13 m, starts 2.4 m ahead of the camera (it struck the site line nearer,
  qa FAIL 'text struck by a drawn rule' on texasaidocket.com, now gone). Beach rut decals to the swash darker and 0.8 opacity.
- Old latch-post chain removed. New galvanized chain wrapped once round the latch post, hangs to the sand and lies 1.5 m
  toward the camera, ending in an OPEN laminated brass padlock (rounded body, 5 bands, keyway, steel shackle sprung and
  swung 0.88 pi), propped face to camera at the post foot.
- Hinge pins (pin, collar, nut, bolt) at two heights on the hinge post; rust weep streak decals under each hinge and the cap.
- Dek moved to left 230 width 620 to stay between the posts.
- Rig: leaf swing amp 0.018 (6.2 s), hanging chain swing (x, 0.09, 2.3 s, pivot at first hanging link), 18 sea oat clumps.
  Probe ok, changed_share 0.0096, unrigged none, weak none.
Renders: 5 counted (2 failed renders: a debug throw, a scoping bug). Final gates: qa WARN fails 0 warns 2 (SKY IN FRAME
verdict; busy art under 'c20 c22' edge density 0.04), value_register ok (vivid 0.463, grey mid 0.045, near black 0.001).
Note: the render dir report still lists a stale slide-07 'png missing' FAIL from the old numbering; not this frame.
Still weak: the band of empty sky between the dek and the horizon (about a third of the frame); the leaf is cropped by the
right edge; tracks beyond the dune crest to the water read faintly; padlock is small (about 45 px at 1080).

## Rebuild round (round 3, 2026-12-27, fresh artist)
Findings: rebuild.md line 08 (seat top centre, raise horizon so opening and sea fill the middle, posts rise past the dek,
low sun in the opening, sunken ruts to the foam, no empty lilac band) and r2-slide-08.json (7.5; ruts read as raised berms
ending short of the water; fatten posts to spangled galv pipe with welded cap and hinge knuckle; denser sea oats at post feet).
Concept kept (concept 1, open beach gate) with a clearly different staging; concept 2 (chain macro) says "unlocked", a meaning
problem, so the staging route per rebuild.md. Round 2 file kept at out/2026-12-26/slides_r2/slide-08.html and
out/2026-12-26/work/slide-08.pre-rebuild.html.
Changes:
- Camera: EYE 0.9 (was 0.42), HOR_Y 690 (was 915), camera now near level; posts still solved to x 118 / 900. Post tops land
  at about y 490 (1080 frame), just past the dek's foot, bracketing the type column.
- Sun: SUN_LEFT 4 (was 26) so the glow is inside the opening; sky drawn from a copy of W with skyEl 4.5 (sun disc low over
  the water at about y 585), key turned with deckRig light {az -50, el 11} (same bearing, lower) so the casts run long at camera.
- Ruts: real trenches (0.15 m, flat floor, steep walls, crumbled lip with noise), full length down the ramp and across the dry
  beach; on the beach the track bed is lifted 0.2 m over the chassis sand (lift()) and drops under it at the wet line (wetF()).
  Across the wet band to the foam, soft painted groove decals (gradient, faint chevrons) laid on max(T, sandY), ending under
  the water at edgeZ - 0.35. Tread mesh now runs to z 7.2.
- Posts fattened 1.5x (cylinder, dome cap, weld bead) with a hot dip spangle map (cast-metal surface); hinge knuckle barrels
  with domed pin heads, collars and welded straps at two heights; leaf galv metalness 0.5 so it reads less chrome.
- Fence slats warmer and lighter. Ten more sea oat clumps drifted round both post feet; near (swaying) clumps 18 -> 28.
- Wrack line of sargassum along the high tide mark, cut where the tyres went through. Shells tried in render 4, removed
  (read as violet blobs, one big one near the site line).
- Seat a 0.62 fade 240 for hook+dek (render 1 had dek worst point contrast 3.6, fixed in render 2).
Renders: 5. Final gates: qa WARN fails 0 warns 2 (SKY IN FRAME verdict; busy art under 'c20 c22' 0.05), value_register ok
(vivid 0.438, grey mid 0.037, near black 0.000). Probe ok, changed_share 0.0277, unrigged none, weak none. (slide-07 'png
missing' FAIL in the render dir report is stale from old numbering.)
Self score 8.3. Still weak: the near crown between the ruts is a broad plain of sand; the gate leaf rails still pick up blue
sky reflection; the dry beach strip between the dune crest and the wet ruts is mostly hidden by the crest.
