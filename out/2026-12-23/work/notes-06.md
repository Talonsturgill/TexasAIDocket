# notes-06, THE SAMPLES (first build, 2026-12-23)

## Concept (concepts file: runs/carousel/2026-12-23/briefs/slide-06.concepts.md, pick 1)
Two custom kraft board slide folders on a cobalt epoxy resin lab bench. Left folder holds FIG.aspirates_non_lymphoma (11)
glass slides, right folder FIG.aspirates_lymphoma (34), one recess (with thumb notch) and one chassis `glass_slide` per
aspirate, same 31 mm pitch in both, far ends on one line, so the counts read as two lengths. The short folder's cover lies
folded flat to its left; the long folder's cover stands propped open (0.64 pi) on its right and casts across the bench.
The headline and dek sit on the bench where the short folder's missing slides would lie. No dog, no count of dogs, no gold.

## Camera and light
- Parallel camera (CH.ortho, span 0.86 m), elevation 44 deg, looking along -z; folders yawed 0.30 rad so each slide shows an
  edge and the columns lean top left to bottom right. Never plan.
- TXT.studio(R, CH.studioOpts(...)) for the environment (camera sees only the bench). Key via deckRig light {az -122, el 30}
  (left, a little behind). A no-shadow SpotLight on the key's own bearing (i 4.5, radius 0.55 m) gives the bench a pool
  that falls off toward navy at the edges.
- Materials: kraft canvas texture (mottle + fibres, txSurface fabric), liner kraft, frost end swapped for a matte lilac grey
  ground glass (0xaab1c6), resin bench with fine speckle (txSurface false), chassis glass + smear (stain 1.5 to 2.1).

## Checks in code
- folder slide counts === FIG values (throws), lengths ratio (minus rims) === 34/11 (throws), FIG integers > 0.

## Acting (TXT.act, then TXT.film seconds 9.5)
- count-no-lymphoma / count-lymphoma: smear emissive lights slide by slide at one speed (0.24 s per slide) down both
  columns, so the lymphoma column takes three times as long. Zero at t = 0.
- lymphoma-cover: swing axis z amp 0.09 period 4.2.
- lift-sample: the short folder's last slide lifts 12 mm, tilts and sets back (period 4.6), at rest at t = 0.

## Type
Hook bottom left at top 700, width 500, fit 56 to 66, three lines; dek follows (25 px, width 470). Pills `.lab.plain`
"No lymphoma" and "Lymphoma" pinned above each folder's far end. Seats: CH.seat on hook+dek a 0.42, pills a 0.25.
(I tried `<br>` breaks in the hook; fitText re-wraps anyway; spaces kept so textContent equals the copy.)

## Renders
1. failed: TXT.roundedBox returns a Mesh when given a material (I wrapped it in another Mesh).
2. first look: idea reads; bench neon flat, pills crowding kicker, hook 4 lines.
3. moved scene down, speckle bench (too coarse, blotchy), hook overlapped long folder; qa refused (site line struck, then hook struck by folder edge).
4. el 50 -> 44, span 0.86, scene right, hook to 700 w 500: qa pass, value pass.
5. frost recoloured, bench toward violet cobalt.
6. key pool spot + darker bench: falloff now visible. qa WARN (only ROOM IN FRAME verdict), value_register ok
   (median L* 30.6, grey mid 0.003, vivid 0.869, near black 0).

## Still weak (for a rework)
- The bench is still mostly one saturated blue field; reads as a colour field more than a lab top. A rework could give it
  a visible rounded front edge or a second real surface, or a stronger light gradient.
- Slides are small (about 100 x 28 px each); glass reads as frost tab + violet strip, little refraction or edge glint.
- Long propped cover is a long plain kraft plane; its top edge and the cover near the key run close to blown.
- Two parallel columns can be read as a bar chart by a cold critic; the kraft, notches and glass are what argue against it.

## Motion plate
`motion_plates.py ... --strict` ran past my 900 s shell timeout (killed after the mp4 was written, 06:20). I measured the
written clip with `sound_motion_check.motion()` directly: problems [], acting_share 0.875, still_share 0.125,
seconds_checked 0.8 (the clip may be short if the encoder was cut; rerun the strict command with a longer timeout to confirm).
Plate: out/2026-12-23/work/render-06/plate/slide-06-plate.mp4

## Gates on the last render (6)
qa WARN, fails 0, warns 1 (console verdict "TXT: ROOM IN FRAME [r1]", not a defect). value_register ok.
Self score 7.5: one idea in a second and type composed into the missing-slides space; craft held down by the flat blue bench.

## Round 2 (rework, fresh artist, 2026-12-24)
Findings fixed: r1-slide-06 (top down chart read, flat kraft flap, sticker slides), flow must_fix 0 (no gold on tabs or
folders), flow must_fix 2 (kicker echo of slide 2, "2 smartphones" repeat of slide 1).

### Display strings changed (sync copy.json)
- kicker: "The samples" -> "The study set"
- dek: cut the last sentence "The images were taken with 2 smartphones." The dek now reads
  "Each was a lymph node aspirate from a dog. Every lymphoma sample was the same type, intermediate-to-large B-cell lymphoma."
- headline, labels ("No lymphoma", "Lymphoma"), counter, src c11, FIG unchanged.

### What changed in the picture
- Camera: ortho, el 44 -> 32 (low axonometric), span 0.86 -> 0.70, so slides are about 23 percent larger and show edges.
- Bench: top raised to a real 0.9 m height, cobalt resin with a clearer coat (roughness 0.3, clearcoat 0.9), a rounded
  bullnose front edge (r 18 mm) across the bottom of the frame, and a violet laminate cabinet set back under it, so the
  folders sit on a real bench. Bench front at z 0.60; at 0.66 qa struck the site line (render 6), so it stays at 0.60.
- Colour: kraft (read as gold) replaced by a rose pressboard (#a8436f, fine fibre, low mottle) and a rose liner
  (#cf7c9e). No gold anywhere; thumb notches now show rose liner.
- Folders thicker (base 3.5 mm + top 0.8 mm). Short folder's cover lies open on the bench left with a rolled crease
  (half cylinder) and a free edge curled up 0.2 rad. Long folder's cover is folded back under (only its rolled crease shows
  on the right), so no big flat plank and no wall.
- Slides: frost end recoloured matte lilac (#a7a3c9) and thickened; smear swapped to a glossy physical film (clearcoat 1,
  roughness 0.22) raised over the glass, stain 2.8 to 3.6 so the violet reads; two polished edge strips per slide catch a
  highlight; slides stand 0.5 mm proud and cast onto the board. The short folder's last slide rests lifted by its thumb
  notch (tilt 0.22 rad, frost end on the recess floor), showing glass thickness and a cast.
- Light: key az -122 el 22 (was 30), directional key x1.5, hemisphere x0.75, and the pool spot now casts shadows
  (4096 map), so every board edge and slide drops a navy shadow.
- Acting: count-no-lymphoma and count-lymphoma (smear glow scan) kept; cover-curl swing now on the short folder's curled
  edge; lift-sample rocks the lifted slide about its rest pose (t = 0 is rest). Motion plate not run this round (showrunner).
- Checks unchanged: slide counts === FIG (throws), length ratio === 34/11 (throws); new: long folder must stay on bench.
- Tried and removed: a stack of blood agar petri dishes at the right edge (read as a toy puck).

### Renders this round
1 recompose (hot pink blotchy board, white slides, cover plane bleeding right). 2 darker rose, long cover folded under,
key el 22. 3 lifted slide + petri dishes. 4 dishes out, firmer key. 5 spot casts shadows. 6 qa FAIL (bench edge struck
site line). 7 bench edge restored: qa WARN fails 0 warns 1 (ROOM IN FRAME verdict), value_register ok (median L* 33.2,
grey mid 0.000, vivid 0.941, near black 0.011).

### Still weak
- The right upper third is empty cobalt; the two columns can still read as two diagonal bars to a cold critic.
- Glass thickness only reads in a crop; at 1080 the slides read as glass tiles with violet smears, the lifted one helps.
- Bench front edge is a set of horizontal bands behind the footer.
Self score 7.5.

## Round 3 (rebuild, concept 2, fresh artist, 2026-12-24)
Findings addressed: r2-slide-06 (top-down chart read, flat bench stripe, sticker slides), flow must_fix 0 (no gold anywhere),
layout_check silhouette (largest piece 0.38 of the subject at thumb scale, under 0.50).

### The picture
Two stainless slide staining racks stand side by side in one stainless staining dish with a finger of violet stain, on a
cobalt epoxy resin bench. Both racks start at the dish's left end. Front rack: FIG.aspirates_non_lymphoma slides; back rack:
FIG.aspirates_lymphoma; one slot per aspirate at one pitch (8.5 mm), so the counts read as two lengths of standing glass. Each
slide is the chassis `glass_slide` stood on end (frosted end up, lilac ground glass, smear facing the camera side, two
polished edge strips). Racks built in the slide: windowed end plates, four rails with a tine between every slot, feet, a
wire bail handle on the start plate. Dish: rounded-rect floor, walls, rolled rim tube, stain slab, a ripple ring.
Pills: "Lymphoma" above the long rack's far end plate, "No lymphoma" on the dish's front wall under the short rack
(at the short rack's far end the rail struck the pill, qa FAIL on render 1).

### Camera and light
Perspective long lens fov 21, az -44, el 38, dist 1.2, dish centre aimed at screen (610, 905). Key deckRig az -104 el 34
x1.35, hemisphere x0.8, a shadowing spot pool on the key's bearing. Steel tinted cool (0xa6bbf2 dish with brush map,
metalness 0.88, envMapIntensity 0.75; racks 0xbccaf0 envMapIntensity 0.45): the studio env reflected peach in render 1 to 3,
which read as gold.

### Type
Hook top left (left 80, top 168, width 600, fit 62 to 76, three lines), dek follows at 24 px gap, over the open bench above
the start line. Seats: hook+dek a 0.30 fade 140, furniture a 0.40, pills a 0.20, footWash a 0.22 (lighter seats keep the
silhouette ground clean).

### Checks in code
counts === FIG (throws), length ratio === 34/11 (throws), FIG positive integers.

### Acting (not plated, per showrunner)
count-no-lymphoma / count-lymphoma smear glow scan (fn), bail-short and bail-long swings (axis z), stain-ripple (fn).

### Silhouette measure
out/2026-12-23/tmp/sil06.py reproduces layout_check's silhouette on rect [0,54,1080,1242]: round 2 frame 0.38;
this frame cover 0.489, largest piece 0.95, 1 piece, detail 0.35.

### Renders
1 first build: steel read tan/gold, qa FAIL (rail through "No lymphoma" pill). 2 cooler steel, el 38, pill on front wall,
qa pass; bench speckle blotchy. 3 finer speckle, mirror steel: outer wall still peach. 4 envMapIntensity down: lilac,
plastic-ish. 5 brushed map on dish, more metal: reads as brushed steel. qa WARN fails 0 warns 1 (ROOM IN FRAME verdict),
value_register ok (median L* 38.0, grey mid 0.013, vivid 0.829, near black 0).

### Copy
No string changed this round (kicker "The study set" and the shortened dek from round 2 stand).

### Still weak
- The short front rack overlaps the first third of the long rack, so at thumb the two runs touch; the long rack's far half
  reads clean.
- Smears read as pink feathers between slides, not strong violet films; frosted tops dominate.
- The dish is a large plain steel wall across the lower frame; a critic may call it a tray.
Self score 7.8.
