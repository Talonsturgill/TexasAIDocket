# notes-04, frame 4 "The deal sets no duty to build" (c23)

## Concept (concepts file: runs/carousel/2026-12-26/briefs/slide-04.concepts.md, pick 1)
A stapled letter agreement on wind rippled sand inside an empty plywood slab form, a rusty #4 rebar across its head,
a red carpenter's pencil on the sand beside the one greeked line it underlined, the free bottom right corner curled back by the wind.
Pink flagging tape knotted round the bar's left end streams down the gap by the form wall. The form is ready; the page is
all that was put in it.

## Camera, light, type
- Perspective camera FROM [0.16, 1.2, 0.9], fov 25, aimed by CH.aim so the page centre lands at screen (384, 858); about 53 deg down.
- Key TXT.deckRig with light { az 98, el 21 } (raking from the right, a touch behind), shadow size 2.4 m, map 4096, normalBias 0.0006.
- World: chassis world unchanged (v2wonder) for IBL; no sky in frame (see qa warn below).
- Shallow focus done in develop(): a 14 px blur of the GL frame masked by a vertical gradient (full at top, gone by 50%, 35% at the foot).
- Type: column upper right, hook left 478 top 156 width 522 (3 lines, fit 70 to 94), dek follows at 29 px, width 520. Seated CH.seat a 0.58 fade 200; furniture seats a 0.62.

## Built in the slide (no chassis edit)
- Own sand: 900x950 displaced mesh 2.4 x 2.55 m, asymmetric wind ripples (lambda 62 mm, amp 4.2 mm, lee faces away from the sun), noise warped bifurcations,
  ripples damped under the page and in the type area, drift banked on both walls, heavy mineral colour in troughs, crest highlights (vertex colours),
  a 1024 grain texture at 0.2 m tile (quartz, feldspar, dark minerals) as map and bump; shell grit and pebbles scattered.
- Form: CH.plywood (tint 0xd08850) strips 18 mm, sawn top edge caps, pine stakes, snap tie rods with steel wedges.
- Paper: three sheets, top one a greeked canvas texture (rounded bars, no glyph), a graphite underline and margin tick, fibre bump;
  sheets drape over the sand's crests; the corner rolls on a cylinder (curlAt) so its underside shows.
- Rebar: core + 72 instanced deformation rings + two longitudinal ribs, cut ends; rests on its own support line (upper hull over page and crests).
- Pencil: flat red lacquer body, knife cut cedar chisel, flat graphite lead; also rests on its support line.
- FIG is {} (the brief gives none); the code throws if FIG gains a key.

## Motion (TXT.act, 2 actors; probe ok, changed share 0.031)
- page-corner-in-the-wind: fn re-shapes the top two sheets' curl every frame.
- flagging-tape-streaming: fn ribbon flutters and twists.

## Renders
1. Scale wrong (page small), rebar floating with comb shadows, walls off at top left. qa safe zone warns.
2. Tighter camera, support line rebar, type moved inside the 80 margin; pencil sank into ripples, tape too big and magenta.
3. Walls brought in (left wall and near wall read), pencil buried in pieces.
4. Pencil on its own support line on the sand by the underline; tape moved to bar's left end; blue tie cones removed.
5. Corner curl rebuilt as a real roll; lower blur reduced; stakes darker.
6. Curl lift 1.3 so it reads at 432 px. Final.

## Gates (render 6)
qa WARN, fails 0, warns 1: "console error: TXT: NO SKY IN FRAME [r1]" (the planned 50 to 60 deg down close shot shows no sky by design).
value_register ok: grey mid 0.049, vivid 0.405, near black 0.

## Still weak
- The form walls are soft (in the blurred band) and read as orange boards more than formwork at 432 px.
- The tape hangs a little upright from the knot; the left wall's top is blurred with the far sand.
- No sky in frame (qa warn) may be charged by the showstopper test.
