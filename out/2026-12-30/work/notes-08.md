# notes-08, 2026-12-30, rebuild after panel round 1 (new beat: For the neighbors, c14 c35)

Concept (concepts file, pick 1): a green school slate in an oak frame hung by a cotton string from a nail on a turquoise porch post,
wiped clean, chalk stub on its own string, porch rail with a cobalt enamel mug, gold-green marsh, one small far generic flare
on the horizon at sundown. Coordinator addition: window.FIG = {"events": 5} (figures.json events, c35); the slate carries
FIG.events ruled, EMPTY rows (scored coral line with a dark groove edge and pale lip, in the face texture and bump), counted in
code (rowsDrawn) with a throw if it differs. Dek is the coordinator's new body, word for word, at 26px.

Camera: eye 1.5 m on a porch floor 1.2 m above the marsh, fov 48, yaw about 8.5 deg right, pitch about 11 up. Slate 0.7 x 0.52 m
at 1.5 m, turned -0.5 rad so its face takes the sun; left part runs off the frame edge.
World: TXT.worlds.v2win copy turned to sundown (zenith 0x2440c0, horizon coral 0xff9f7a, span 0.26), own rig colours
(honey key, violet fill). Key TXT.deckRig light az -55 el 34, shadow box 7 m, map 2048.
Ground: TXT.ground grass 200 m (near marsh), ShapeGeometry marsh shelves, reflective water with ripple normal map, TXT.scatter cordgrass.
Kit: CH flare_stack (h 85 at 900 m), refinery_skyline; flame = glow sprites, halo, glitter streak on water.
Type: hook top right in the cobalt sky (left 580, width 420, fit 56 to 64, 4 lines), dek follows, 26px. Seated with CH.seat a 0.36.
Checks: slate px height >= frame/3, slate right edge clear of type, slate width in frame >= 40 percent, flame top below dek, flare >= 90 px.
Motion: chalk swing, flame breathe (fn), halo pulse, water glitter (fn). Probe ok, changed_share 0.0032.

Renders: 1 fail (slate under type), then 6. r1 too close, grass wall; r2 rescale, pitch up; r3 ripple water, near grass, lighter seat;
r4 rows added (invisible: roundedBox UVs), FIG, ground; r5 face on PlaneGeometry, rows read; r6 mottle and wipe arcs toned down.
Gates last: qa WARN fails 0 warns 1 (SKY IN FRAME verdict note), value_register pass (grey mid 0.011, vivid 0.822, near black 0).

Still weak: the hook/dek seat reads as a soft navy cloud behind the type; refinery skyline tanks are pale toy whites; slate's
cast shadow on the post is slight (sun from front left); oak frame is a saturated orange.
