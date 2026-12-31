# notes-04, slide 4 "12 minutes before the alarm" (showstopper)

## Concept (from runs/carousel/2026-12-30/briefs/slide-04.concepts.md, concept 1)
Low eye between the rails of a straight prairie line. FIG.lead_minutes ties glow signal pink across their tops (a routed
seam, three runs between/outside the plates, plus an additive spill plane on the crib), contiguous from the bottom of the
frame to the near edge of a skewed farm road crossing. Gate arm raised, both round lamps dark, blank crossbuck. Past the
crossing the ties run on unlit to the vanishing point. Type in the cobalt sky top left; mast in the right column.

## Why the run starts at the lens, not past the crossing (projection)
Eye ~1 m, f ~1590 px: a tie at distance d sits ~f*EYE/d below the horizon, so neighbours are f*EYE*S/d^2 apart. With the
run starting past the crossing (d 10 to 17 m) the spacing falls under 5 px and 12 cannot be counted. Starting at the lens
(d ~2.8 to 9 m) the closest pair of lit ties is >= 9 px apart (checked in code, throws). The crossing's far side mast
cannot be seen from the crossing itself, so the camera stands on the line before it and the lit run ends at the crossing.
No far headlight: a train beyond the crossing would put the lit ties on the wrong side.

## Camera and light
FOV 46 vertical, eye 1.0 m over tie tops, yaw PSI right, horizon solved at y 612, first lit tie solved by bisection to y 1172.
Key from behind the right shoulder (az 32, el 47), CH.rigSpec(W2, 22, 4096), target [1.5,0,-9]. Sky = deck world v2win copy.

## Built in the slide
ties (TXT.roundedBox + K.uvBox, canvas creosote grain/checks), extruded rail section + polished running band, instanced
plates and cut spikes, ballast bed strip (canvas granite map + bump), instanced granite stones near the lens, precast
crossing panels, skewed road grid on a raised grade with paint lines, mast (galv pipe, back plates, hooded dark lenses,
back-to-back housings, crossbuck boards blank, bell, gate mechanism, raised striped arm, counterweight), hand made seed
grass clumps. Kit: K.make('pasture') blocks, K.make('refinery_skyline') far at 1 km, TXT.ground grass, TXT.scatter grass.

## Checks the code makes (throw)
FIG keys exactly lead_minutes; lit tie meshes and seams == FIG.lead_minutes; adjacent lit tie centres >= 9 px apart; every
lit tie below the type box; crossing edge projects above the last lit tie (closes the run); the unlit tie before the run
projects below the first lit tie; mast stands in its column right of the type.

## Motion
fn chase: a pulse runs up the 12 seams and spills toward the crossing (rest = full at t 0); swing on 7 near seed grass clumps.

## Renders
1. Works as a picture. Weak: stones oversized faceted blobs; crossing panels plain cream slabs (tray read); gate arm stripes
   not showing; flat lime ground near mast (block exclusion); type contrast warns 3.2/2.5 on the pale sky (qa FAIL on warns);
   gate arm runs through the counter. Accent share measured 3.0%.
2. PSI 3 (gate arm clears the counter), deeper sky, textured crossing panels + flangeway angles, gate arm stripes via
   K.uvBox + RepeatWrapping, stones halved and detailed, seams 0.1 m wide, spill 0.3. qa still warned on type contrast.
3. Sky span 0.3, cobalt zenith; footWash 0.64/210; src seat. qa FAIL: site line struck by a tie edge; dek worst 3.0.
4. Sky span 0.2, site seat, dek extra seat, pasture blocks split 8 -> 4 -> 2 -> 1 m toward the road. qa pass (WARN dek 3.8).
5. Near pasture density 2.4 (z > -36), thinner tie checks, darker tie tint and panels.
6. Panels: lower bump and speckle, steel nosing on the near face; type lifted 14 px. qa pass (fails 0, warns 2:
   "SKY IN FRAME [r1]" verdict, dek worst point 3.9 box mean 5.3). value_register ok (vivid 0.506, grey 0.074).
   Accent share measured ~3 to 4%. Motion probe: ok, changed_share 0.0673, nothing unrigged or weak.

## Still weak (for a rework)
- the crossing panels still read a touch like plain slabs from this distance; a rubber or asphalt approach would help.
- a flat lime wedge of turf between the road's near edge and the bed on the right (blocks rejected near the road).
- the type seat shows as a soft darker cloud behind the dek where the sky pales toward the horizon.
- the last four lit ties before the crossing are ~11 px apart at 1080 and merge at 432 px (count reads at full size).
Self score 8.

## Rework round 1 (fresh artist; findings r1-slide-04.json, flow.json, gates-r1.md)
Findings: (1) far lit ties compress into thin pink lines, nearest under the footer, pink spill bleeds onto the ballast;
(2) crossing three flat tan planks, crossbuck a flat cutout, no far headlight; (3) gates: dek worst contrast 3.9.
Changes, one pass:
- Camera: EYE 1.0 -> 1.4, PSI 3.0 -> 1.6, YH 612 -> 592, Y0 1172 -> 1158. The projection caps the far tie spacing near
  11 to 13 px whatever the lens (spacing = f*E*S/d^2 with the first tie pinned), so the eye goes up to the best point:
  the run now spans y 1158 to ~810 at 1080, last pair ~13 px, one unlit tie sits under the footer. Seam 0.10 -> 0.13 m.
- Spill opacity 0.30 -> 0.13, plane 0.95 -> 0.42 m deep: pink stays on the ties, the crib reads as stone.
- Crossing: moulded rubber panels (diamond lug tread, tyre paths worn pale, bevel 0.035, txSurface rubber), 4 per strip,
  galv lag bolts with washers along both ends (instanced), full height steel end restraint on the near face, asphalt
  header strips at both outer ends, road paint dropped out of the flangeways.
- Crossbuck: 45 mm blades with rolled aluminium borders and rivets, galv channel bracket, two U bolts with nuts. Blank.
- Far train at z -360 (throws unless 100 m past the crossing): rounded cobalt body, cab, nose, trucks, butter stripe,
  windshield; square star glow headlight (core + halo) and two ditch lights. Rig adds ditch lights alternating (fn) and
  headlight pulse; existing seam chase, spill and grass swing kept.
- Dek seat 0.26 -> 0.48: contrast warning gone.
Renders this round: 4 (baseline + 3). qa WARN fails 0 warns 1 (SKY IN FRAME verdict only). value_register ok
(vivid 0.495, grey 0.098, near black 0.005). Motion probe ok, changed_share 0.0359.
Still weak: the outer panel ends and header strips read as plain mauve slabs at the frame sides; the train is ~30 px,
a lit box rather than a detailed loco; ballast under the footer goes blue grey in the footWash.
Self score 8.3.
