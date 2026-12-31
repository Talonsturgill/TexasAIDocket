# notes-05, frame 5 of 9 (2026-12-30), "10 to 18 minutes earlier, by another measure"

## Concept (from runs/carousel/2026-12-30/briefs/slide-05.concepts.md, pick 1)
THE RACK ACROSS THE MARSH. A fat banded steam line (CH kit `jacketed_pipe`, r 1.05 m) rises out of a concrete anchor at top left,
turns onto a rack of red oxide W-section bents and folds in one U (rounded corners, bend 7.5 m) around a deep turquoise marsh
channel, then runs back out of frame at bottom left. Type on the calm water inside the fold.

## Measure (honesty)
- FIG.sooner_hi = 18 bays, 19 bents (bent 0 at the anchor elbow, bent k at minute k). Bays are equal TRUE arc lengths along the
  pipe curve (BAY computed so bent 18 lands at x 128 px). Bays on the right leg run toward the camera, so they draw foreshortened
  (parallel camera, honest in world).
- Sleeve = kit `wrap` from arc(bent 10) to arc(bent 18): the stretch 10 to 18 minutes on a minute ruler (8 bays, marks 10 and 18).
  If a critic expects 9 sleeved bays ("bays 10 to 18 inclusive"), that is the reading choice: marks, not bay numbers.
- Checks that throw: FIG keys exactly sooner_lo/sooner_hi; hook and dek carry "10 to 18 minutes"; bent count; equal bays;
  every bay >= 60 px on screen; every bent on frame; a 19th bent would be off frame left; sleeve tube ends within 5 cm of bents
  10 and 18; no rack, tie, pipe ground trace or foot inside the hook+dek box.

## Camera and light
- OrthographicCamera, SPAN 66 m across, pitch 40 deg down, yaw 22 deg. Run laid out in screen px via unproject to pipe height.
- deckRig light az -72 el 33 (low from left, slightly front), shadow size 80, map 4096; hemisphere 0x7f8cff/0x2f8a6a 0.42 for
  violet/teal shade; env 0.85. World: v2win copy, fog 0.

## Build
- Ground: displaced plane (0.36 m grid), channel by distance to a screen-laid centreline (half width 24 m +/- noise), three tidal
  creeks, a crowned shell road with ruts and a grassy crown at top (y 120 to 180). Vertex colours + grass streak map/bump.
- Water: one physical sheet at y -0.35 with a computed ripple normal map; marsh stands above it.
- Cordgrass: 56k instanced 7-blade tufts. Egrets: 5 standing (1.5x life), 1 flying.
- Bents: I-section columns/beam, knee braces, galv base plates, pipe shoe with guides, square concrete pedestals on marsh, round
  piers with tidal band in water; longitudinal W-section ties down both sides of every bay.
- Sleeve: rest emissive 0.16 so it shades round, stitch seams every 1/6 bay, a pink strap mid each sleeved bay.

## Motion (TXT.act)
accent-sleeve fn (emissive breathes, period 2.4 s), egret-flying fn (wing flap 0.9 s + glide), channel-ripple fn (normal map drift).
Probe: ok, changed_share 0.0305.

## Renders
1. First build: works; toy cone grass, white road under footer, contrast warns.
2. Road moved to top, creeks, blade tufts, seats 0.5.
3. Denser finer marsh texture, sleeve stitches, narrower creeks.
4. Road ruts and verge, pipe r 1.05, creek branches from channel.
5. Longitudinal ties, heavier sections, kicker seat 0.58. qa pass (1 warn), value_register ok.

## Gates (render 5)
qa pass, fails 0, warns 1: "console error: TXT: NO SKY IN FRAME [r1]" - an aerial over the marsh shows no sky by design; the
ground fills the frame (the brief asked for this aerial). value_register ok: mid 0.872, grey mid 0.015, vivid 0.637, near black 0.

## Still weak
- The type sits on a large flat dark teal water area (seat a 0.5); a critic may call it a quiet field holding the type.
- Marsh reads a little game-like at full size; egrets are small.
- Seat alphas: furniture 0.5 (kicker 0.58, it sits on bright grass), hook+dek 0.5.

## REWORK r1 (second artist, 2026-12-31)
Findings: print_ban blocked (no sky, ortho 40 deg). Critic r1 6.9: bents thin sticks at uneven spacing round corners, bay 10/18
unfindable; blue grid on water (ladder shadow), uniform noisy marsh.
### What changed
- Camera: PerspectiveCamera FOV 70 vertical, height CAMH 44.1 m, level yaw, pitch solved so the horizon sits at y 130 px
  (29.5 deg). Snapshot logs "TXT: SKY IN FRAME". Sky W2: zenith 0x0c4cae, horizon 0x4a9fe6, haze 0x8cc6ee, clouds 0.42,
  FogExp2 0.00055, far 9000. Kit refinery_skyline at 1650 m on the horizon, x ~700.
- Layout (offline tuned in out/2026-12-30/work/tmp/s05/lay2.mjs): run A1 at (550,560) px, legs toward (850,585), (935,1040),
  (-400,1085). Bays world-equal BAY 7.0 m; N1 4 bays on the anchor leg, N2 7 on the side leg, the rest on the near leg. Elbows
  (radius 3) are solved into the middle of bays 4-5 and 11-12 (iteration on leg lengths); a check throws if any bent stands
  within 0.5 m of an elbow. Bent 18 lands near x 150 on the near leg, a 19th would be off frame left (check).
- Bays on screen: far leg ~70 px, side leg 37 to 90 (foreshortened), near leg ~140. Check floor 34 px.
- Bents: I-columns 0.62x0.6, beam 0.5x0.78, new lower strut, knee braces, pedestals 1.25 m / round piers r 0.72 in water.
  Stainless strap band at every bent on the jacket (r 1.235 PR over the sleeve), so sleeve ends land on a bright band.
- Ground: built row by row in frame px (3 px grid) out to 4200 m, so detail per px is even to the horizon; water/land as a
  signed distance in metres from screen-space channels (lagoon down the left holding the type, channel to the horizon, creek
  through the fold, foreground creek); mud banks dry to wet at the water line; clumped cordgrass (dense dark clumps, pale flats);
  shell road with ruts on the right running to the plant. Grass casts no shadow (no shadow-box rectangle).
- Type: column, hook left 84 top 344 width 440 (fit 62-80, 4 lines), dek 27 px width 436, on the lagoon (check that the type
  box corners sample water).
- All meshes added with TXT.add. Motion unchanged (sleeve breathe, egret flight, ripple).
### Renders (rework)
r1 (attempt 7) failed: bent 19 check at x 14 -> CAMH 44.5 to 44.1.
r2 (attempt 8): qa pass 3 warns (kicker contrast 3.5, counter 3.9), value_register ok. Anchor block sank in the lagoon.
r3 (attempt 9): sky deeper, lagoon edge moved off the anchor, block on max(ground, water), bigger marsh colour zones.
  qa pass 2 warns (kicker worst-point 3.9), value_register ok (vivid 0.583, grey mid 0.009).
r4 (attempt 10): haze 0x62a8e2 / horizon 0x3a8fe0 (deeper cobalt band, kicker contrast now clears), mid-bay pink straps
  removed so only the stainless strap marks a bent on the sleeve. qa pass, 2 warns: "TXT: SKY IN FRAME [r1]" (the verdict,
  not a defect) and "busy art under text (bg edge density 0.03) beneath 'c1 c16 c36 c41'". value_register ok: mid 0.861,
  grey mid 0.009, vivid 0.627, near black 0. Motion probe ok, changed_share 0.0347.
Self score 8. Still weak: the side leg runs into depth, so bents 5 to 8 are foreshortened (37 to 50 px) and crowd at the
thumb; the lagoon holding the type is a broad calm field with a visible seat halo; kicker/counter seats show as soft darker
patches on the sky.
