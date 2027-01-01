# notes-07, slide 7 of 2026-12-31 (The next paragraph lets these six skip it)

## Concept
Key board (concepts file pick 1): varnished oak board on painted teal brick, seven brass hooks four over three, seven
ambulance keys with coloured rubber heads on split rings, six bare, one (Other first licenses, lower right) with a thick
ember orange tag on a beaded chain. Only the tag carries the accent.

## Camera and light
Perspective, fov 24, camera 3.05 m out, turned 20 degrees right of square on, aimed with CH.aim so the key middle
sits at (548, 846). Board top edge at about y 470 with the type above it on the brick; board runs off both sides and
the foot of the frame (so no horizontal edge meets the footer). Key: TXT.deckRig light az -42 el 36 (from upper
left), VSM radius 1.2, shadow box 2.6 m. Environment: TXT.studio (env 0.42, hemi 0.22) behind the brick wall, only
for the IBL the brass and chrome reflect.

## Built here (no kit model fits)
Painted running bond brick canvas map + bump (teal 0x12809a), blue chair rail, oak board with its own fine quarter
sawn texture + bump, brass screws, lathe rosette hooks with tube arm and ball tip, double turn split rings, extruded
rubber key heads with hole and grip ridges, extruded toothed blades (nickel or brass) with milled groove, tag as
extruded rounded card with two steel grommets and embossed bars, instanced bead chain. Hooks and keys at S = 1.28.
Checks: FIG keys exactly kinds_listed and keys_total, 7 labels, 7 hooks, 7 keys, tags = keys_total - kinds_listed = 1,
bare keys = kinds_listed, tagged label is last. Labels are DOM .lab pills pinned by CH.pin under each key.
Motion: each key pivot swings (axis z, amp 0.035 to 0.055, periods 2.6 to 4.8 s), tag pivot swings (0.16, 2.1 s), tag
turns on y (0.22, 3.3 s). develop() draws the GL frame, seats kicker/counter, footWash, seats hook+dek, src, site.

## Renders
1. roundedBox returns a Mesh (not a geometry): fixed.
2. First picture: board grain smeared, shadows long and blurred, labels hit footer, Emergency pill outside safe margin.
3. Board bleeds bottom, keys 1.28x, spacing 0.236, light turned az -42 el 36, studio for IBL: qa fail gone but frame washed pale.
4. Studio env/hemi down, deeper teal, calmer oak: qa WARN (only ROOM IN FRAME verdict), value_register ok. Good.
5. Flatter stepped rosette and thicker hook arm so hooks read as hooks, not brass balls.

## Still weak
Keys are still modest in size versus the frame (about 200 px tall); the hook rosettes read a bit like knobs.
6. Fine hairline grain and stronger oak bump so the board reads crisp, not airbrushed. qa WARN fails=0 warns=1 (ROOM IN
   FRAME verdict only), value_register ok (grey mid 0.046, vivid 0.834, near black 0.001). Stopped here (5 counted renders).
Motion probe: ok, changed_share 0.0317, no unrigged or weak.

Self score 7.8. Weakest: the keys are about 200 px tall under cyan pills nearly as wide, so the pills compete with the
keys for the eye; the VSM shadows carry a little speckle. Next fix if reworked: larger keys (S about 1.4) with
single-line smaller pills, or a lower, closer camera on the bottom row.
