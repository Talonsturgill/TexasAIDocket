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
