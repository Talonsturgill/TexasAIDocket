# Slide 05 notes (artist, first build)

Concept (concepts file pick 1): the fat license packet standing on its tail edge on a station desk, 31 pressboard
dividers whose rounded tabs step along the fore edge, tab 1 low at the back, the last (31, FIG.list_items) high at the
front corner nearest the lens and the only orange one. Why: the size of the file and the smallness of the new line are
one object, and the low close lens differs from frame 4 (50 degree top down) and frame 6 (aerial).

Build: all in the slide. Legal leaves 0.216 x 0.356 m; each section = a manila divider body (recessed 2.5 mm) plus a
separate rounded extruded tab (blues and creams, the last CH.ACCENT physical plastic with emissive) plus 2 to 3 leaf
bundles (TXT.roundedBox, custom UVs so a leaf-line canvas tile runs along the stack on fore and head edges). The packet
fans 2.6 degrees at the head. Front page = hinged bent plane with grey bar form texture, navy binding strip, 2 chrome
posts, all parented to the front section so they lean with it. Desk: K.make('desk') honey wood. Bay: cobalt ribbed steel
panel wall, open door right with navy hood, K.make('ambulance', lights) parked outside, epoxy floor, peach apron ground.
Camera: fov 36, just above desk top (+0.09 m), ~1 m out, packet yaw -50 so the lens sees the fore edge ~64 degrees off
the front page. Key az 34 el 56 (from above right of the lens), KEY_SCALE 0.62.
Checks: FIG keys exactly list_items; tabs drawn == FIG.list_items; exactly one orange, the last; tabY monotonic; first
and last tab project inside the frame.
Motion: front page lifts at the spine hinge (fn), orange tab emissive breathes (fn), ambulance lamp bar flashes (fn).
Type: hook column upper left over the wall (left 72, width 420, up to 4 lines), dek follows (width 340).

Renders:
1. (ok #1) packet far too big and close, page blown white, no door. 2. (#2) pulled back, door at right, still huge,
   blue divider edges read as barcode stripes. 3. (#3) legal size, column layout, page hidden by fanned front section.
4. (#4) page reparented, tabs reversed (orange at top front), manila divider bodies, ribbed wall: reads as a file now;
   orange hidden behind the page's top curl, wall hotspot behind hook, dek touching packet's binding (qa warns).
5. curl moved to tail corner, orange emissive up, wall matte, camera back a little, dek narrower.
6. (render 6, last) orange tab material made matte (MeshStandard, low env, emissive 0.22) because clearcoat sky sheen
   washed it to salmon; pressboard tabs matte; the navy door hood replaced by a butter door bottom bar; desk textures at
   anisotropy 16; wall ribs crisper. qa pass (0 fails, 1 warn: SKY IN FRAME verdict), value_register ok
   (grey mid 0.108, vivid 0.464, near black 0.002).
Motion probe: ok, changed share 0.0374, no unrigged or weak actors.

Self score 7.0. Still weak, in order:
- the orange tab is one small tab at the packet's top front corner; at 432 px it reads as a dot. A rework could bring
  the lens closer to that corner (wider lens) so the last tab is largest, or lower the camera so it sits against the wall.
- the desk foreground below the packet is still soft at the grazing angle (large blur area), and the cobalt wall left
  of the packet is a wide flat field holding the type.
- the ambulance in the door is a cropped sliver at the right edge; reads as a vehicle, barely as an ambulance.
- the leaf stack reads lavender grey in the indigo fill; the fore edge could use more wear and a raking cast.
