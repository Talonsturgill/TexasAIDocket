# Slide brief, frame 5 of 9, 2026-12-28 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: San Antonio's freeway ramp sensors flagged harmless traffic, mainly street sweepers, as wrong-way drivers, so TxDOT added AI to sort the alerts, and nobody has published how well it works.

## Paths
- slides dir: `out/2026-12-28/slides`, your file `out/2026-12-28/slides/slide-05.html`
- your private render dir: `out/2026-12-28/work/render-05`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-28/slides --render-dir out/2026-12-28/work/render-05 --nn 05`. Never render into `out/2026-12-28/render`.
- concepts: `runs/carousel/2026-12-28/briefs/slide-05.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-28/work/notes-05.md`
- scratch only inside `out/2026-12-28/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-28-rampwatch-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone explainer, light az -48 el 34, sky v2explainer, accent #C8F22B. Shared models installed by `CH.boot` and made with `K.make`: `wrong_way_sign`, `ramp_detector`, `exit_ramp`, `street_sweeper`, `patrol_car`, `bicycle`, `grackle`, `wall_clock`, `lineup_wall`, `index_drawer`. `CH.flag(THREE, {rx, rz, w})` is the accent ring. Colour names: CH.ASPHALT CH.VERGE CH.CALICHE CH.PAINT CH.SIGN_RED CH.BLUEBONNET CH.SWEEPER CH.AMBER CH.TEAL CH.CORAL CH.MANILA CH.ENAMEL. Helpers: CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file (you may clone a shared model and add detail). NEVER edit the chassis, other artists are using it.
- working minimal slides on this spine: `out/2026-12-28/work/kit/slides/slide-01.html` (outdoors, the ramp and the sweeper) and `slide-02.html` to `slide-09.html` (each model in a studio), with their renders in `out/2026-12-28/work/kit/r/`. They are kit tests with flat plain light. Beat them by a mile. A shipped bespoke slide for file shape: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: `exit_ramp` flow 1 means lawful traffic runs toward +z, so a camera at +z looking up the ramp stands where a wrong-way driver would and sees the face of the sign. flow -1 is for a vehicle that faces +z and is going the wrong way, and then the sign shows the camera its back. White enamel clips under a strong key with the studio environment, so keep a visible shaded side on anything white. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Live oaks render very dark, so give them light or use few.

## The beat
The whole test on one wall. Half of the suspects were innocent traffic.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a lineup wall of painted block with white height rules, four painted columns whose heights are the four shares, a street sweeper in front of the tallest, a sedan at the next, an empty spot at the third, a bicycle with a grackle on its saddle at the shortest
- shot: WIDE and straight on at 1.5 m, a longer lens, the whole wall across the frame
- world: interior or studio stage with a hard overhead key, the wall in one strong blue, columns in coral, teal, yellow and violet
- largest object and how it is modelled: the lineup_wall, painted block with raked joints and a gloss sheen under a hard top key, four glossy painted columns, contact shadows on a scuffed concrete floor
- how to build it: Kit: lineup_wall, street_sweeper, sedan, bicycle, grackle, CH.flag rings on the floor under each. Column height is share times one constant in metres, all four from FIG. The rules are one per ten percent
- why: A lineup is what a sensor does. It points at whoever is standing there.
- type seat suggested: across the top of the wall above the columns
- hard notes: The columns must be tall, near and bold, never thin bars in a flat chart. The empty spot is empty on purpose. DOM labels 50%, 39%, 8% and 3% sit at the head of each column. People are never suspects here.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `Before the AI`
- counter: `05 / 09`
- headline (verbatim): `Meet the ramp sensor's usual suspects`
- dek (verbatim): `Those 97 radar alerts came before the AI. 50 percent were other vehicles and 39 percent real wrong-way drivers. 8 percent were false calls. 3 percent were pedestrians, bicyclists and animals.`
- labels: ["50%", "39%", "8%", "3%"]
- claim ids (the `src` furniture): `c21 c25 c26 c27 c28 c29`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: bright, curious, saturated, cerulean over ice blue with a clean near white key and navy shadows. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, detector lime #C8F22B, means exactly: a thing the ramp sensor flagged as a wrong-way driver. It appears only on that, never on anything else, and never as a label. It IS on this frame, at least half a percent and under eight percent of it, unlit so the grade keeps its hue.
- Honesty: no logo, no brand, no badge, no plate text, no likeness of a real person. The only legible words allowed in the art are the standard sign's own WRONG WAY. Numerals only in DOM type from the copy. Nobody is hurt.

## The neighbours
- frame 4: a white street sweeper coming up the ramp at the lens under morning sky, ringed in lime. Type: the open sky over the hopper
- frame 6: a patrol car and an officer at the foot of an empty ramp at dawn, quiet. Type: the deep blue upper sky
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 22: clinic corridor, four shadows, carpet, doorways, shirts on pegs. Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board with hard hats, page in the sand, tiles, pilings in surf, mailbox, gate. Dec 27: city pool and rings, patchwork quilt, street lamps, hospital tower, breaker switches, cowboy boots, door frame, binders, lifeguard stands and a coin jar.

## The figures (window.FIG, exactly)
`{"share_other_vehicles": 50, "share_real": 39, "share_false": 8, "share_animals_people": 3}`
Every count, height or angle drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
