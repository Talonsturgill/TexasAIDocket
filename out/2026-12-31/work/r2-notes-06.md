# Slide 06, round 2 rework notes

Findings fixed (r1-slide-06.json, score 7.0; flow.json names nothing about frame 6):
1. Toy from boxes, red mark as emblem -> toy rebuilt in the slide: body module radius 0.075 with 4 segments, lower bevelled cab (step down from box), raked windscreen standing proud, bigger side glass, ONE cobalt stripe (sides + rear, pinline dropped), tyres pushed out past the body (z 0.19, w 0.078) with chrome hubs, clear lenses on the light bar. All red corner lamps and red bar lenses removed at rest; red shows only in motion (lampOn + halo). New per toy contact shadow (instanced navy alpha plane, 1.2L x 0.62L).
2. Camera lower and closer on a three quarter rake -> perspective lens FOV 38, EL 35, YAW 38 (from SSE/SE), fitted by loop so the board spans x 40 to 1040 with its top at y 250. Gulf coast toys are nearest and largest. All 745 toys inside the frame (throws if any toy corner is within 40 px of an edge), per the caller's limit; no cropping.

Gate fixes:
- craft_floor: fetch() replaced by XMLHttpRequest loader (as 2026-12-15 slide-03 line 64). No "fetch(" string anywhere in the file.
- print_ban NO SKY: TXT.sky dropped. TXT.studio(R, Object.assign(CH.studioOpts({w:9,d:9}), {env:0.42, hemi:0.26, softbox:3.0})) is the tabletop's room; the felt (12 m) lies on its floor. Snapshot now prints "TXT: ROOM IN FRAME".
- board group (felt + board) and main group (fleet + contact shadows) added with TXT.add(R, group).

Type: moved from top right to BOTTOM RIGHT, right aligned, hook 2 lines (left 340 width 660), dek 29 px (left 470 width 530), block foot at y 1168 computed from the measured block height. Neighbours 5 and 7 both set type high, so this frame now differs.

Light: deckRig key az YAW-98 (= -60), el 27, KEY_SCALE 1.35; warm window-pool spot. Felt txSurface=false (the fabric pass streaked at this rake), anisotropy 8. Furniture seats a 0.46 (0.3 dropped kicker/counter contrast to 3.7/4.0).

Renders (render-06b): 1 fail (toys outside frame at X0 30) -> margins 40; 2 type bottom left collided with Brownsville tip, felt streaky; 3 type bottom right, streaks fixed; 4 FOV 38 EL 35; 5 board lowered YT 250. Final: qa pass WARN fails 0 warns 2 (FRAME06 debug line, ROOM IN FRAME verdict); value_register ok (mid 0.775, grey 0.028, vivid 0.755, near black 0). Motion probe ok, changed_share 0.0065, weak [].

Still weak: at 432 px the fleet still reads as a white textured fill (toy ~30 to 45 px long at 1080, the price of all 745 in frame); toy casts are short and mostly hidden by neighbours; plywood edge strata look a bit chunky; lower left felt is plain.
Backup of the round 1 file: out/2026-12-31/work/render-06b/slide-06.r1.html
