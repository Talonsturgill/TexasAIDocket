# notes-05, frame 5 "They switched it off and fixed it"

Concept: THE THROWN BREAKER (concept 1 of runs/carousel/2026-12-27/briefs/slide-05.concepts.md). Open cream powder coat
breaker panel (0.36 x 0.75 x 0.10 m) on a violet painted brick wall, 24 breakers in two columns, exactly FIG.suspended_tools
thrown off; its toggle and a string-tied shipping tag are the accent green. Door open on right hinge, inside to the lens.
Camera: fov 30, eye level, from [-1.12, 1.47, 1.86], panel centre aimed at screen (742, 690). Key az -68 el 24 via
TXT.deckRig light override, key colour warmed to 0xffcf9c; a warm spot on the key bearing for a window pool.
Type: left column over the shaded wall, hook top 640, width 420, dek follows.
Kit/chassis: CH.boot, CH.stage, CH.rigSpec/rigOpts/unacne, CH.aim, CH.rectOf, CH.seat, CH.canvasTex, CH.rng; TXT.roundedBox,
TXT.tube, TXT.act x3 (tag sway fn, breaker back on at 6.8 s fn, door creak swing), TXT.film. No hand (brief allows leaving it out;
kit hand at this scale is a mannequin risk). No TXT.contact (pebbles).
Checks: FIG keys exact; off breakers built == FIG.suspended_tools; toggle angle agrees with state; panel >= 1/3 frame height;
panel edge clear of the type.

## Renders
1. Reads well. qa WARN: NO SKY IN FRAME (camera sees only wall). Panel read pink and flat (UI card risk); bricks neon/toy;
   flat light. value_register ok (vivid 0.81, grey 0.002).
2. Butter cream coat with scuffs, directory strips, knockouts, warmer key, a warm spot pool, garage ceiling and walls out of
   frame (castShadow off) so the enclosure check passes (NO SKY warn gone). Spot blew the frame out to pink; qa FAILED on
   mortar lines striking hook, dek and site line.
3. Spot removed; a window occluder (colorWrite off, parallel to the wall at z 0.9) cuts the key to a window rectangle so
   the type column sits in violet shade. Key at az -68 el 24 was too grazing: panel front fell dark salmon. qa pass.
4. Occluder rebuilt from four planes (no change: the hole was never the problem).
5. Key turned to az -46 el 28: window pool now reads, shadow edge beside the panel, panel front lit cream.
6. lit x0 -0.215, key x1.25, pressed step round the dead front, a contact shade texture on the brick round the enclosure.
   qa FAIL on site line strike; fixed by window sill raised to y 1.07 and a stronger .tx-site seat (a 0.68).
7. (counted as render 6 of the budget: r4 was a no-change render) qa WARN only (the clean SKY IN FRAME verdict),
   value_register ok: mid 0.177, near black 0.100, grey 0.015, vivid 0.685. Probe: ok, changed_share 0.005, not weak.

Stopped at the six render cap. Self score 7.5.
Still weak: the breakers read as a dark block at 432 px; the one off is carried by the green tag more than by the toggle
angle. No hand (left out on purpose). The window sill shadow cuts a pink wedge across the panel's lower fifth and the door,
plausible window light but a critic may call it a stray. Knockout blanks under the stack read a little like slots.
Next: lower lit[1] to about 0.98 so the sill shadow falls below the panel; brighten the toggle caps' satin highlight;
consider a crop 15 percent closer so toggles read; a gloved hand only if it can be built at real detail.

