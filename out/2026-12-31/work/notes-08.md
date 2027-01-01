# notes-08, slide 8 "Behavior analysts have to ask first" (first build)

Concept (concepts file pick 1): macro across a cobalt painted play table in a buttercup and mint therapy room; a fibreboard
clipboard lies across the lid of a shut kit laptop (K.make('laptop', {open:0})), cream consent page with grey bars, an empty
signature line, a fat glossy cobalt pen with its tip on the line's start; painted wood blocks with chipped corners, a
stacking ring toy, a wooden top. No orange, no letters, nobody. Type LOW over the near shaded table (neighbours 7 and 9 put
type high), hook 2 lines at left 80, dek follows.

Build: TXT.interior (buttercup wall, back wall pushed near the table) + own mint beadboard wainscot and chair rail; table,
clipboard, clip, pen, blocks, ring stack, top all built in the slide (CH.rb, CH.lathe, CH.woodMat, extrudes). Key via
TXT.deckRig with light az -58 el 36 (window light upper left). Motion: laptop sleep LED blink, spinning top spin + precess,
pen rolls a hair (fn). Checks in code: FIG empty, laptop shut (lid height), clipboard >= 1/3 frame height and clear of hook,
dek clear of footer band.

## Render 1
qa pass (2 warns: bottom third low density, room in frame verdict), value_register ok (vivid 0.71). Camera too high and
close: table reads as a flat blue field, toys out of frame, wall only a strip; clip renders black (dark interior env in the
chrome); table clearcoat shows env streaks. Next: lower wider camera (child eye), studio env for colour in chrome, bring toys in.

## Renders 2 to 8 (failed renders 2 and 4 were my own layout throws: clipboard into hook, clipboard under a third)
- r3: FOV 50 low camera; studio env added for colour in chrome and gloss (TXT.studio sweep hidden, R.room = interior room). Toys cropped at top.
- r5: camera too close (FOV 50 at 0.4 m): the laptop grew wider than the frame and read as a slab, crayons struck the dek (qa refused "text struck by a drawn rule"). Crayons removed.
- r6: FOV 42, FROM [0.12, TOP+0.31, 0.62], aim [0, TOP+0.02, -0.04] to screen (545, 500). Toys placed by screen point (onTable helper). Laptop silver read as a pale blue tray.
- r7: laptop 'space' finish (now reads as a shut laptop, front lip and sleep LED visible), wall pulled to z -0.76 with mint beadboard to 0.58 and a cream chair rail, off-frame window wall gobo (four pane hole) between key and table for a sun patch, furniture seats a 0.68 (kicker and counter contrast warns gone).
- r8: crayon scribbles in the table texture came out as grey blotches on the far table: removed. A foreground yellow block at lower right to break the quiet zone: too big and pulled the eye, reverted.
- r9 (confirmation of the revert, one over the six render stop, because the file had to match a seen image): qa pass (warns: top-loaded lower third density, room-in-frame verdict), value_register ok (vivid 0.72, near black 0.088, grey mid 0.007).
- motion probe: ok, changed_share 0.0217 (rigs: sleep LED blink, top spin + precess, pen roll).

## Still weak
- The lower 40 % is a deep cobalt table under the type seat with little incident; qa warns "dead lower zone". A critic may call it a flat field holding the type.
- The shut laptop lid is a large dark trapezoid; reads as a laptop by its lip and LED, but the lid top has little brushed detail.
- The window sun patch is soft and barely reads; the buttercup wall is only a pale strip at the very top.
- The clip lever is a simple extruded profile.
