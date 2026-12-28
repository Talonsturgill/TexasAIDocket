# notes-08, frame 8 of 9, 2026-12-27 (The policy)

## Concept (concepts file: runs/carousel/2026-12-27/briefs/slide-08.concepts.md, pick 1)
The tabbed plan: a thick bound plan on a lacquered walnut boardroom table, fore edge to a raised low lens, exactly
FIG.plan_years laminated year dividers (red, yellow, pink, orange, violet; never the accent green) standing proud of the
sheet block with their card edges striping the fore edge. A walnut gavel with brass bands on its sound block behind
right. Picked because it carries both the vote (gavel) and the written five fiscal years (tabs) in one object.

## Camera, light, type
- Perspective fov 30, from [0.2, 0.6, 0.98] (about 30 deg down), plan centre aimed to screen (530, 915) with CH.aim.
- Far table edge solved by bisection to fall at y 660, under the dek (dek bottom about 525). Back wall is a painted
  plane (violet plaster, window light pooled low right), studio sweep under it for env and room credit.
- Key: TXT.deckRig light az -58 el 24, shadowSize 1.4 m, 4096 map. Studio env 0.7, hemi 0.4.
- Shallow focus drawn in develop: a blurred copy of the GL frame masked in above the plan (and lightly at the bottom).
- Type: hook top left (72, 150) width 920, 2 lines at fit max 96; dek follows at 22 px, width 840. Seated with CH.seat
  a 0.42 fade 140; kick and count seated; TXLOOK.footWash.

## Checks in code (throw)
FIG keys exactly plan_years; tabs and divider edges count == FIG.plan_years; colours distinct and not CH.ACCENT;
tab tips at least 70 px apart, inside 80..1000 x, below dek+40 and above 1200; dek bottom above the table edge.

## Motion
TXT.act fn on each year tab (lift and settle, period 2.4 to 3.8 s) and on the front board hinge (breathes, 4.2 s).
develop() does all 2D work; TXT.film seconds 9.5. Probe: ok, changed_share 0.1171.

## Renders
1. First build: tabs tilted the wrong way read edge-on, table pink like water, plan small. 
2. (two failed renders on the tab frame check, camera too close / too low, not counted)
3. Camera raised, tabs drooped slightly and longer: five tabs read clearly. Table red stripes, gavel cropped.
4. Walnut browner, gavel moved back, cream label added (rendered as a blank salmon card: roundedBox UVs).
5. Broad walnut figure and cathedral arcs; label as a PlaneGeometry with greeked bars; linen bump on the boards.
6. Gavel handle was crossing into the plan's top right. After render 6 the gavel was turned (rotation.y 2.4) so the
   handle runs right and back, clear of the plan; that change is proved only by the motion probe running, not by a look.

## Still weak
- The board cover is a big flat ultramarine field; the linen bump barely shows. A critic may call it a card.
- The tabs are smooth laminated slabs, a touch thick and toy-like.
- Walnut reads red more than brown under the coral key.
- The gavel after the last turn is unseen; check it sits inside the frame and in focus where it lands.
Gates at render 6: qa pass (0 fails, 1 warn: "console error: TXT: ROOM IN FRAME [r1]. A verdict, not a defect"),
value_register ok (mid 0.314, near black 0.108, grey mid 0.000, vivid 0.925).

## ROUND 2 REWORK (fresh artist, 2026-12-28), per out/2026-12-27/work/repair-r2.md
Findings: r1 critic 6.1 (closed blue box read as binder icon, flat tab planks, gavel a red primitive, wants boardroom cues);
flow (open the plan, five tabs fanned to a raking key, whistle across the page in place of the gavel; 8 and 9 differ in camera
and world); showrunner (open plan, tabs fanned at the lens, raking macro in a boardroom, rescue whistle on its cord as bookmark,
no gavel, no legible text). No gate item named frame 8.

Rebuilt the picture in the same file:
- THE OPEN PLAN: two leaf blocks built as custom geometry (curved top falling into the gutter, profile fn `prof`, fore edge plane,
  head and tail caps as ShapeGeometry with leaf stripes), right block T 34 mm, left 13 mm, ultramarine linen boards, spine.
  Book yawed -1.05 rad so the right block's fore edge faces the lens. Top leaf of the right page carries greeked lines and an amber
  heading bar (nothing legible); its front corner lifts (liftFn).
- FIVE YEAR TABS from FIG.plan_years: coated card ExtrudeGeometry tabs with rounded die cut corners and bevel, fanned (rotation.y
  0.18 to -0.18), drooping under their weight (top divider most), each with its coloured edge line in the fore edge and the tail.
  Checks throw: count == FIG, colours distinct and not the accent, tips 70 px apart, inside x 70..1010, below dek+40, above 1130.
- WHISTLE: classic pea whistle lying on its side (barrel cylinder, tangent mouthpiece, window, bore, lug) in CH.GUARD_RED on the
  right page, braided navy cord (TubeGeometry, resampled to rest on the page surface) down the gutter, off the tail, coiled on walnut.
- BOARDROOM: walnut table as before (browner, less clearcoat), far edge solved to y 600 under the dek, transmissive water glass
  placed by raycast at screen (905,690), capped navy and brass pen at (925,840) (mostly hidden behind the book). Exec chair tried and
  dropped: at that depth it was a huge dark slab behind the dek and struck the type (qa fail).
- Camera fov 34 from [0, 0.28, 0.82], plan point W*0.42 aimed to (330, 830). Key az -62 el 19. Wall window glow lowered and softened
  (at full strength it made qa read horizontal "rules" through the headline).
- Type unchanged: hook top left (72,150) 2 lines, dek follows, on the violet wall.
- Film: five tabs lift and settle (fn, amp 0.16 rad, periods 2.6 to 4.2 s), top leaf corner breathes (geometry fn, 3.8 s).
  Probe ok, changed_share 0.031.

Renders: 6 successful (2 with qa FAIL: chair behind dek, then window glow band), plus 4 failed on the tab frame check.
Final gates: qa pass (0 fails, 1 warn "ROOM IN FRAME [r1]", a verdict), value_register ok (mid 0.223, near black 0.140, grey 0, vivid 0.875).

Still weak: the leaves read pink and a little blown under the coral key, with flat paper (no deckle); the boardroom reads only from the
walnut, far edge and a ghost glass; the pen is mostly hidden behind the book; tabs are clean but plain flat colour. Self score 7.6.

## rebuild
subject: five thick ring binders, one per fiscal year, stand side by side on a lacquered walnut boardroom credenza with a red pea whistle hanging from the first binder's finger hole.
shot: raked three quarter from a close lens above and left of the row, the row receding to the right, the type across the violet wall above it.
noun: five ring binders
depth: interior, camera eye height 0.74 m above the credenza top, horizon about 0.30 from the top (wall meets credenza far left at about y 870/1350)

Round 3 REBUILD (fresh artist, 2026-12-28) per out/2026-12-27/work/rebuild-r3.md, concept 2 "five years on the shelf".
Old r2 slide kept at out/2026-12-27/work/r3-08/slide-08.r2-backup.html (ships if this scores lower).
- Binders built in the slide (no kit binder at this detail): curved vinyl spine as an extruded crescent shell with bevel, bowed
  covers (subdivided box, 3.5 mm bow), pebbled vinyl bump plus a wear map (gradient, mottle, scuffs), a dark hinge crease on each
  cover, chrome bottom edge trims and top corner caps, chrome ring mechanism and top ring, paper block as 9 sheaves of varied height
  (leaves separate at the top), blank cream label pocket (curved patch, clearcoat), finger hole as a recess disc with a chrome torus lip.
  Colours ultramarine, coral, sun, magenta, violet; checks throw if count != FIG.plan_years, colours repeat, or any is CH.ACCENT.
- Whistle: lathe barrel with rounded rims, tapered extruded mouthpiece with bevel, window and bore slots, lug, chrome split ring,
  scale 1.45; hangs on a two strand navy braided cord loop from binder 0's finger hole through a cord lock.
- Credenza: transparent lacquered walnut top (opacity 0.64) over a mirrored clone of the row (scale y -1) and a mirrored wall plane,
  which gives a real reflection; walnut doors with reveals and brass bar pulls below. Brass bookend at the far end.
- Wall: violet painted plane with one soft blurred glow low right. Straight edged window panes in the wall texture were removed:
  qa read the horizontal colour change behind the dek as "drawn rules" (the detector measures runs off the line's median colour).
- Light: deckRig key az -98 el 27 (side key from the left, raking the near cover and tops), studio env 0.75 hemi 0.45.
- Camera fov 40 from [-0.70, 0.74, 0.92], row centre aimed to (520, 800). Type: hook top left (72,150) 2 lines, dek follows, width 930.
- Checks throw: spine tops 60+ px apart, inside x 70..1010, below dek+20; feet above H-150; whistle on frame and clear of the credenza.
- Film: whistle-hang swing (axis z, amp 0.3, period 3.4 s), whistle-turn fn (rotation y, 0.32 rad, 5.2 s). Probe ok, changed_share 0.0037.
Renders: 6 failed on camera checks or a render error (not counted), 6 looks. r1 qa FAIL (wall glow read as rules), camera too low
(no tops). r2 key raked, glow softened, still qa FAIL. r3 camera raised to 0.74 so paper tops show, whistle moved onto the spine:
qa pass. r4 bigger whistle, lighter doors, crease, footWash lighter. r5 vinyl wear map.
Final gates: qa pass (0 fails, 1 warn "ROOM IN FRAME [r1]", a verdict), value_register ok (mid 0.311, near black 0.061, grey 0, vivid 0.939).
Still weak: the near binder's left cover is still a large evenly lit lilac plane; label pockets read as pink rectangles; the doors read
red more than walnut and the brass pulls look orange; whistle is small at 432 px; the motion is small (whistle only).
Self score 7.8.

## panel repair (2026-12-28), per out/2026-12-27/work/panel-repair.md charge 08
Pre-repair slide backed up at out/2026-12-27/work/tmp/slide-08.r3-before-panel.html. Words, FIG and all throws kept.
- Camera turned toward the spines: FROM [-0.32, 0.62, 0.86] (yaw about 26 deg, was about 40), row centre aimed to (540, 805).
  The near blank cover is about half the width it was and now carries a clear overlay sleeve (welded seam, glint).
- Binder colour order ultramarine, sun, violet, coral, magenta (so the red whistle sits on blue, not on coral). Still distinct, never the accent.
- Each binder: rolled hinge capsules at both spine edges, chrome foot trim following the spine curve, raised clear label window
  (glazed cover 2.6 mm proud, rolled clear rim tube, vertical glint) over a white card, pressed chrome grommet with two rivets,
  a chrome finger ring hanging through it (rings 1 to 4 flick on a fn rig). HOLE_Y 0.168, pocket 0.205 to 0.284.
- Whistle scale 2.6 (was 1.45), hung from binder 0's finger ring, mouthpiece down left across the blue spine; new throws: whistle
  box min y above 0.012 (never into the wood) and at least 120 px tall on screen.
- Wall: painted vertical panelling (stiles with lit and shaded edges), skirting low, a window light patch with mullion and transom
  shadows placed by unprojecting screen (905..1075, 330..650) onto the wall. It reads faintly; the panelling reads as vertical light streaks.
- Walnut: straight grain (no arcs, low amplitude), doors browner (#5e4434 base, emissive lift so no near black), frame and panel
  bevel painted on each door, reveals lifted to #4a2858, brass paler. Reflection clone faded to opacity 0.32; contact shade tighter and darker.
- Rig: whistle swing (amp 0.22, 3.4 s), whistle turn, four finger rings flick. Probe ok, changed_share 0.0233.
Looks: 4 (plus 2 failed renders on the foot and whistle checks). Final gates: qa pass, 0 fails, 2 warns (top-loaded composition
bottom third 80 pct of average craft; ROOM IN FRAME verdict), value_register ok (mid 0.481, near black 0.090, grey 0.001, vivid 0.899).
Still weak: the window patch and its mullions barely read, the wall panelling reads as vertical streaks; the near cover is still
a plain lilac face though smaller; the whistle hangs a little stiffly angled. Self score 8.0.
