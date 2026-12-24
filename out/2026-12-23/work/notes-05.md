# notes, slide 05 THE TRAINING COUNT (2026-12-23)

Concept (concepts file #1): one kraft ream tower (kit ream_pile) of FIG.cells_annotated - 1 sheets plus the last sheet
in the air above it (printed with one violet-boxed small cell, no gold), the deck scientist (CH.PERSON) at its foot turned
three quarters away, a glass_slide across the torn top, a smartphone leaning on the bottom ream flicking cell fields.
Why: the only picture where the headline's count becomes a height a person stands beside; one column of paper, low
camera, long cast shadow, so it is not Dec 17's woman between two metal plate stacks.

Camera: perspective fov 30 from [1.05, 1.05, 6.7], CH.aim puts pile mid [0,1.29,0] at screen (410, 690).
Light: TXT.deckRig key az -55 el 26 (front left), plus a violet HemisphereLight fill so shadows lean violet.
Studio: TXT.studio(CH.studioOpts + w16 d7.5 h8 r1.5).
Type: right column, hook left 604 top 178 w 396, 3 lines in the blue upper sweep; dek follows, 26 px.
Checks: pile sheets/reams/loose vs FIG-1, height 0.1 mm a sheet, pile+last sheet == FIG.cells_annotated, pile > 1.3x her
height, pile spans >= 0.5 of frame height.
Acts: last-sheet fn (drifts down, lands, loops 4.75 s), phone-images fn (screen texture swaps every 0.45 s), slide-glint fn.

Renders
1. person too near the camera, last sheet up under the kicker, seat a heavy blue blob, hook over the safe margin.
2. person moved to the pile's depth (honest scale), sheet moved just above top, type up into the deep blue, seat lighter.
   Long hair curtain clips through the shirt collar (dark streaks on the white back).
3. dek width fixed (3 lines), seat a little stronger; hair still clips.
4. stand pose, key el 26, violet fill, shallower studio. Hair still clips; right lower half empty floor.
5. tried to move the hair curtain mesh by bbox; it picked the trousers (people are merged meshes). Reverted.
   (one failed render: material filter found no mesh; failed renders do not count)
6. hair fixed by easing the merged hair mesh's vertices below 0.865 of her height 20 mm back and 6 percent wider in her
   own frame, so the curtain lies over the collar. Dek seat a 0.3. Final. qa WARN 0 fails (worst-point contrast 4.1 hook,
   4.4 dek, ROOM IN FRAME verdict note), value_register ok (grey mid 0.065, vivid 0.354, near black 0.008).

Self score 7.5. Weak: lower right is a quiet empty floor; the pile reads as a striped column at 432 px; kit hair clip.

What I would change next: fill or tighten the empty lower-right floor (lower the camera to about 0.6 m and come closer so
the tower looms and the floor band shrinks, or let the long violet shadow climb the sweep under the type); make the
shadow more violet than grey; give the top a camera angle that shows the glass slide (it is barely visible from below).

Motion plate: strict run 1 hit its 900 s timeout (machine shared by nine artists) after writing an mp4; run 2 was still
running when the coordinator stopped plate re-runs (Phase 19b re-runs plates one at a time). Not measured by me.
Rig: last-sheet fn (drift and land, 4.75 s loop), phone-images fn (screen field swaps every 0.45 s), slide-glint fn.
Plate run 2 ended with exit 143 (terminated, no verdict printed). The plate is still unmeasured, so Phase 19b has to run it.

## Round 2 (rework, fresh artist)

Findings fixed (r1-slide-05.json; flow.json names frame 5 only as the scale payoff and the deck's breathing frame, no must_fix):
1. Story where the eye lands: the loose sheet in the sky is gone. The last counted sheet (pile is still FIG.cells_annotated - 1,
   the draped sheet makes FIG.cells_annotated, check kept) now lies on the torn top and drapes over the front end toward the
   camera, its printed face showing one stained cell (violet nucleus, rose cytoplasm, eosin red cells round it) in a violet box,
   no gold. Drape is a parametric bend (flat on top, 12 mm radius round the edge, 150 mm hang with an outward curl), drape(lift).
   The glass slide (stain 1.6) is tucked into the fanned top sheets behind the fold, standing at a 1.2 rad lean, smear end up,
   so it shows against the sky. The phone now gets TXT.contact (contact shadow) at the base.
2. Void world: added a pale lab sheet vinyl floor (canvas texture, lilac and rose flecks, welded seams at 0.6 m, roughness 0.48,
   material 'vinyl-floor', surface 'plastic') over the studio floor; it ends at the cove so the horizon reads as a line.
   Key raked lower, el 26 -> 15 (longer shadow, crisper ream edges). Camera lower, [1.05,1.05,6.7] -> [0.95,0.62,6.5]; aim
   pile mid at (410, 665).
Also: hook/dek seat a 0.42 -> 0.48 (worst-point contrast warn cleared).
Acts: last-sheet-draft (the hanging part lifts and falls in a draft, period 3.1 s, rest pose lift 0.12), phone-images (as
before), slide-glint now on the slide's group. Motion plate not run this round (showrunner runs plates).
No display string changed. Copy, FIG and c10 unchanged.

Renders: 3 (r1 drape + floor + camera; r2 camera back to 6.5, slide lean; r3 slide at the fold, seat).
Final gates: qa WARN 0 fails 1 warn (ROOM IN FRAME verdict note), value_register ok (grey mid 0.017, vivid 0.392, near black 0.008).
Self score 8.0. Still weak: the front floor is a cool pale blue band with little detail; the slide is small (true scale) at
1080; the kit person's hair curtain still reads heavy; the pile is a striped column at 432 px.
