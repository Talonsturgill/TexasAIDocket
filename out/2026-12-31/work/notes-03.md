# notes-03, slide 3 "In an emergency, telling you can wait"

Concept (concepts file pick 1): the patient's own eye from the head of the cot inside a moving ambulance. Knees raised
under a mint wool blanket (hero), wristband with the ember line on the lap, rear door windows full of a divided highway
falling away in the morning. Chosen because it puts "you" inside the emergency; neighbours are a macro (2) and a raked top view (4).

Camera: perspective, fov 76 vertical, eye (0, 1.27, -0.42), roll -1.4 deg, pitch SOLVED so the door header lands 34 px
under the dek bottom. Type: centred in the cobalt quilted ceiling, hook top 128, dek follows.
Light: deck key turned to az 11 el 17 (sun low behind the ambulance, lays the windows on the blanket); two warm spots from
the ceiling LED strips (one casts), a door-side warm point, a warm/indigo hemisphere. Sky: V2 explainer copy, clouds 0.3.
Kit: ambulance_cot (back 30, blanket off, straps off), highway (820 m, no gantry, embank 0), utility_pole x8, crossover.
Built in slide: compartment (quilted vinyl ceiling, doors extruded with rounded window holes + gasket, cabinets with
acrylic doors, grab rails, LED strips, bench, drawers), the blanket (parametric drape with knee tent, folds, hem, stitch),
the wristband (vertical loop ribbon, inner wall, ember stripe, clasp, flat tail with stripe).
Rig: highway drive +z span 48, car falls behind (fn), strap swing, panel lamp blink.
Checks: FIG empty; header under dek; blanket crest gives >= 0.34 of height; wristband inside y 820..1180.

## Renders
- r1: composition worked; knees read as cat ears, interior overexposed, ceiling centre pale, quilt seams struck the dek (qa fail).
- r2: eye 1.2, fov 78, plain padded vinyl ceiling, lights down. Ceiling middle hidden by the roof skin (arch poked above it); blanket read as terrain.
- r3: roof skin raised; waffle weave; cuff with satin band; two-knee cross-section. Header band still struck the dek's last line.
- r4: pitch solved on the ceiling/header junction (GAP 10), doors at 1.75, dek 888 wide (3 lines). qa pass (warn: dek worst point 3.1 near cabinet corners), value ok vivid 0.42. Blanket reads as blanket; satin band too loud.
- r5: LED strips moved under the cabinets (out of the type), satin band narrower and mint, acrylic fronts show shelves, seat a 0.56.
