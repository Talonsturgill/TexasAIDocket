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
