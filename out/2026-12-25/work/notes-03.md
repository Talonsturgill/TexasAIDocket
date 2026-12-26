# Notes, slide 03 (The desk), 2026-12-25

## Concept (concepts file: runs/carousel/2026-12-25/briefs/slide-03.concepts.md, pick 1)
The clinician's own desk from over her chair, about 57 degrees down: oak desk in window sun crossed by sash shadows,
three tall paper piles (count from FIG.paperwork_tasks, check throws), the ambient_recorder (green ring, the only accent)
on the centre billing pile, a clipboard and pen, her blue sleeved hands resting flat and empty lower left. Pickup blue
plaster wall with a cream chair rail across the top. Type bottom right on the shaded near oak.

## Camera and light
- PerspectiveCamera fov 54, from [0.03, 1.86, 0.1] looking at [-0.04, 0.76, 0.74]. Desk centre z 0.66, yawed 0.1 rad.
- Key: chassis az -50 el 36 via TXT.deckRig(CH.rigSpec(W, 2.6, 4096)). Sun comes from past the desk.
- Sun pool: an invisible (colorWrite false) shadow caster wall with a 1.15 x 0.4 m opening and two mullions plus a
  transom, hung 1.7 m up the sun direction from (0, desk, 1.0). Gives the pool and the diagonal sash shadows.
- TXT.interior (w 4.4, d 4.0, floor tinted clay), my own wall at z 1.16 (0x5a86c8 plaster, cream rail and baseboard,
  castShadow false).

## Kit and helpers
K.make('desk', {wood 0xc07a3c, pedestal right}), K.make('ambient_recorder'), K.make('person', CH.CLINICIAN + role
official (long blue jacket sleeves), sit_read, hands rest, handDetail near, skin 0x8a5a40); meshes with centre y > 1.12
(head, hair) hidden; camera above her head. Piles built in the slide (bundles with striated edge texture, manila folders
in billing, sticky flags on prior auth, greeked top sheet on a hinge, binder clip on documentation). Clipboard, pen built.
Labels `.lab.plain` (ink, never the accent) pinned over each pile's far top edge, non-overlap guard, seated.

## Motion
recorder ring emissive breathes (fn), top sheets of prior auth and documentation piles lift (fn rotation on hinge).

## Renders
1. Too close, piles mirrored (camera faces +z so +x is screen left), hands huge. qa margin + label contrast warns.
2. Camera up; labels mis-anchored (used far edge), short sleeves (rng changed by build/skin), brown floor dull.
3. role official gives long blue sleeves; labels fixed side; floor still dull. qa pass.
4. Added window wall with glass: muddled, mint sill, kicker struck by frame. Refused.
5. Plain wall, desk yaw (breaks horizontal grain strikes), hid legs: that hid the sleeves too (reverted). Wall read olive.
6. Wall pickup blue: vivid, clean. qa WARN (fails 0), value_register ok.

## Still weak
- The kit hands: smooth, stiff, read a little mannequin; the biggest risk with a critic.
- Paper edges in shade take a teal-green cast from the env; the chair rail reads mint.
- Bottom centre shows a sliver of her lap/chair in dark.
Next: warm the paper edge shade (lower env on paper or warmer side colour), crop the hands lower or cover more with
cuffs, make the rail warmer.

## Rework, round 1 (critique r1-slide-03.json 7.2, flow.json weakest: hands upright like gloves; empty blue top)
Fixes, all in the existing slide, copy and FIG untouched:
- Hands: grip points pulled in toward her midline ([0.085, DESK_Y, 0.4], [-0.075, DESK_Y, 0.425] in her frame) so each
  rests angled a little inward along its own heading. Contact shades now read from `attach.hands[i].palm` and laid
  along each hand's heading (a palm shade and a tighter fingertip shade), a worn rubbed patch in the varnish under them,
  and a narrow warm SpotLight spill (0xffe2b8, cone 0.3, casts shadows) from the key direction so the hands are modelled
  and cast real shadows on the oak instead of sitting flat-lit in shade. Throws if the two hands are not measured.
- Top quarter: a window in the wall over the piles (x -0.22 to 0.38, sill y 1.0), stained mesquite casing, proud sill,
  apron, sash rail and muntin with shadows; through the glass (MeshBasic, txSurface false) a painted yard seen from
  above: sunlit red clay, caliche track, wire fence on cedar posts, a mesquite with its navy shade. Texture repeat fits
  the view into the band of glass the camera sees. Rail and baseboard warmed to 0xf4b77a (cream had gone mint).
- Oak top swapped to MeshPhysical with clearcoat 0.7 (varnished), found by size and throws if absent.
Renders this round: 5 completed (one shader compile failure retried, passed on rerun unchanged).
1. hands in, spill, window top left: window corner read as a frame, casing olive, kicker contrast 3.9 warn.
2. window centred: big olive casing, glass abstract orange blocks.
3. mesquite stained casing (no more olive), repainted yard; view only showed its bottom band.
4. texture repeat fits whole view in the visible band: fence, tree, track read.
5. mesquite toned olive, finer leaves, branches; shade navy not magenta. qa WARN fails 0 (ROOM IN FRAME verdict only),
   value_register ok (vivid 0.379, grey mid 0.113).
Still weak: the kit's rest hand keeps straight fingers and a splayed thumb (finger curl needs a kit change in
people.js, not this lane); the white shirt cuffs are a hard edge at the wrist. Window glass is a painted view (flat).
Motion plate: strict run started twice; the first hit the 30 minute background limit (GPU shared with eight artists), the second was stopped on the coordinator's finalize order before it printed a verdict. Rig unchanged from round 0 (recorder ring breathes, two top sheets lift).

## Rebuild, round 2 (2026-12-26): concept 2, the paper skyline at desk height. No person, no hands.
Findings answered: r2-slide-03.json (hands stand up like gloves; flat blue top right; oak sun pool a smear) and flow.json
(hands). The person is gone entirely. Copy, labels, FIG and claim ids verbatim. Hook moved bottom left (72, 800, w 520),
dek follows (w 470, 27 px), labels 26 px.
Camera: fov 52 from [0.02, DESK_Y+0.1, 0.05] to [0, DESK_Y+0.08, 1.3], lens 10 cm off the oak. Desk K.make('desk', w 1.9,
d 1.5 partners desk, wood 0xc8742e, front edge at z 0 so no edge shows), varnished top (MeshPhysical clearcoat 0.6).
Key own light az 125 el 28 (front left, raking along page edges), via deckRig light override; ghost sash caster (colorWrite
false) with a tall opening so the window light falls on the piles AND the upper wall as a pool crossed by mullion shadows.
Wall pickup blue 0x4a7ad6 at z 1.6; window x 0.14 to 0.9 (screen left), sill 0.96, view canvas: deep sky, cumulus,
mesquite crowns at the sill (looking level). Chair rail removed (read olive).
Piles from FIG (throws on mismatch): documentation left (z 1.24, h 0.21), prior authorization centre back (z 1.38, h 0.17),
billing right front (z 1.12, h 0.28, manila tabs). Edge texture now a handful of striations per bundle (no aliasing), warm
tints, envMapIntensity 0.3 on paper to cut the teal cast. Loose pushed out sheets (fn rig), binder clip removed (read as a
router). Recorder on the oak foreground right (z 0.47), clipboard plus pen right midground.
Rig: recorder ring breathes, up to four loose sheets lift, prior auth top sheet lifts. motion_plates NOT run (caller order).
Renders: 4 (attempts 16 to 19 in render-03).
1. far too close, piles filled the frame, paper teal, qa strike on hook and label, vivid 0.159 refused.
2. desk deepened, camera back, warm sun: skyline reads; label strike on prior auth.
3. piles pushed back with air; strike remained (prior auth label over billing top).
4. tallest pile moved to the right edge, short pile centre; wall lit by the sash pool. qa WARN fails 0 (ROOM IN FRAME only),
   value_register ok (vivid 0.550, grey mid 0.118, near black 0.010).
Still weak: billing pile cropped by the right edge; paper in shade still a little green; the near oak grain smears at the
grazing angle; the recorder is plain at this size. Self score 7.6.
