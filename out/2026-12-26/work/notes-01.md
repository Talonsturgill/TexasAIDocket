# notes-01, frame 1 (The Starbase deal), artist round 1

Concept (concepts file pick 1): one square rebar cage in plywood formwork, full height H = FIG.presented_bn metres, concrete cast to H*FIG.pour_ratio (checked equal to required_bn within 0.01 m, throws otherwise), top face of the pour painted #FFCC00 (the only accent use). Column built in the slide (not the chassis form_tower) so the two front faces (+z, -x) stand open above the pour and the yellow floor shows inside the hollow; back faces (-z, +x) are hung full height with walers, strongbacks, snap ties.
Camera: raised three quarter, from [13, 16.5, TZ+41], column mid height aimed to screen (785, 668), fov 47. Light: chassis key az -50 el 20 via CH.rig (shadow size 90, map 4096). World: deck v2wonder, clouds 0.22. Shore: CH.beach (dune 0.7, duneZ 150), CH.sea calm 0.45.
Contact: sand drifts built from the beach's own material (aD=60 so no wet band) around the column foot and each palm, plus TXT.contact. Palms: K.make('palm') heights 8.5 and 7.2, left of the column.
Detail: sargassum wrack line (instanced flattened dodecahedra) at the high tide mark, foredune hummock mesh in the near sand (same sand material) with instanced sea oat tufts.
Motion: obstruction lamp + glow blink (1.5 s), two palms swing (amp 0.025), sea oats fn sway.
Type: hook top left (76,168) width 600, 3 lines, fit 62-88; dek data-follow width 520 28px; seats hook+dek a .4 and dek a .36.

Renders
1. tower too close, cropped top and bottom, cap top face read cream (clearcoat glare), site line struck by tower base. -> camera back and up, own matte cap paint, sparser thicker rebar.
2. reads: yellow floor inside the hollow. Weak: tower top hit counter, empty flat pink foreground. -> fov 47, wrack line, sea oats.
3. top clear. Weak: tufts sparse sticks, wrack read as brick rubble, foreground still flat. -> foredune hummocks with grass clumps, darker smaller wrack, denser tufts.
4. hummocks were under the camera; moved the hummock field to x -60..28, z 25..68 with geometry wind ripples (0.035 m), humps kept off the camera to column sightline; grass only on taller humps. Foreground now has form and cast shadows.
5. camera block moved before the dunes so tufts under the claim ids and site line are culled by screen position; rebar verticals get a ragged staggered top (every 7th bar at full height, check still H+0.1). Probe: ok, changed_share 0.0426, no unrigged, no weak.
6. .src furniture seat a 0.62 (contrast warn cleared). qa WARN 0 fail 1 warn (SKY IN FRAME verdict only), value_register ok (grey mid 0.046, vivid 0.557, near black 0.001).

Still weak (for a rework): the cage reads as a regular square grid (could read as a "jail"); a soft violet shadow blob of an off-frame hummock sits under the claim ids at bottom left; mid sand between the palms and the column is smooth and pale; the blue strongbacks on the shaded +x face are loud.
Self score 8.0.
