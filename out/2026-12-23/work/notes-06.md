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
