# Slide brief, frame 4 of 9, 2026-12-28 (BESPOKE, LOOK V2 explainer)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md` first, then CLAUDE.md LOOK V2 and `knowledge/carousel/ARSENAL.md` (ENGINE, KIT, LIBRARIES), each once. The story in one line: San Antonio's freeway ramp sensors flagged harmless traffic, mainly street sweepers, as wrong-way drivers, so TxDOT added AI to sort the alerts, and nobody has published how well it works.

## Paths
- slides dir: `out/2026-12-28/slides`, your file `out/2026-12-28/slides/slide-04.html`
- your private render dir: `out/2026-12-28/work/render-04`. Render and look with `python3 scripts/carousel/artist_look.py --slides-dir out/2026-12-28/slides --render-dir out/2026-12-28/work/render-04 --nn 04`. Never render into `out/2026-12-28/render`.
- concepts: `runs/carousel/2026-12-28/briefs/slide-04.concepts.md` (three concepts, your pick and why)
- longer notes: `out/2026-12-28/work/notes-04.md`
- scratch only inside `out/2026-12-28/work/`, never /tmp
- the spine chassis: `assets/js/deck/2026-12-28-rampwatch-bespoke.js` (global `CH`). READ ITS HEADER AND ITS KIT. It declares tone explainer, light az -48 el 34, sky v2explainer, accent #C8F22B. Shared models installed by `CH.boot` and made with `K.make`: `wrong_way_sign`, `ramp_detector`, `exit_ramp`, `street_sweeper`, `patrol_car`, `bicycle`, `grackle`, `wall_clock`, `lineup_wall`, `index_drawer`. `CH.flag(THREE, {rx, rz, w})` is the accent ring. Colour names: CH.ASPHALT CH.VERGE CH.CALICHE CH.PAINT CH.SIGN_RED CH.BLUEBONNET CH.SWEEPER CH.AMBER CH.TEAL CH.CORAL CH.MANILA CH.ENAMEL. Helpers: CH.boot CH.stage CH.rigSpec CH.rigOpts CH.develop CH.dress CH.seat CH.studioOpts CH.aim CH.project CH.pin CH.ortho CH.put CH.canvasTex CH.rng CH.pool CH.flood CH.lampGlow. Use them or beat them inside your own file (you may clone a shared model and add detail). NEVER edit the chassis, other artists are using it.
- working minimal slides on this spine: `out/2026-12-28/work/kit/slides/slide-01.html` (outdoors, the ramp and the sweeper) and `slide-02.html` to `slide-09.html` (each model in a studio), with their renders in `out/2026-12-28/work/kit/r/`. They are kit tests with flat plain light. Beat them by a mile. A shipped bespoke slide for file shape: `runs/carousel/2026-12-26/slides/slide-06.html` (copy the shape, never the picture).
- known on this spine: `exit_ramp` flow 1 means lawful traffic runs toward +z, so a camera at +z looking up the ramp stands where a wrong-way driver would and sees the face of the sign. flow -1 is for a vehicle that faces +z and is going the wrong way, and then the sign shows the camera its back. White enamel clips under a strong key with the studio environment, so keep a visible shaded side on anything white. Studio walls can show a hard edge at the frame side, so size the sweep past the frame. Live oaks render very dark, so give them light or use few.

## The beat
The punch line. The menace on the ramp was the crew cleaning it.

## The planned picture (the directors room's plan, yours to improve, not to abandon without a stronger concept)
- subject: a white municipal street sweeper coming straight up an exit ramp toward the lens, brooms spinning, dust lifting, a driver in a hard hat at the wheel, a lime detection ring lit on the asphalt round it
- shot: WIDE and low, three quarter front, eye about 1.1 m, a wide lens, the sweeper filling two thirds of the frame
- world: exterior, bright v2explainer morning, navy tinted asphalt, green verge, San Antonio far off
- largest object and how it is modelled: the street_sweeper, white enamel with a blue stripe, two bristle brooms, chrome lamps, amber beacons, road dust on the skirts, hard morning key, contact and cast shadow under the tyres
- how to build it: Kit: street_sweeper, CH.flag for the ring, ramp_detector in the soft near foreground or on the shoulder, exactly FIG.test_ramps roadside delineator posts along the ramp edge, shrub, streetlight, city_skyline
- why: The reveal of the cover's shadow, and it is funny because it is so harmless.
- type seat suggested: the open sky over the hopper
- hard notes: This is the showstopper. The joke is on the sensor, never on the driver. Exactly ten posts and all ten visible.

What the judges have marked down on every recent deck: a row of small things in a thin band, a flat empty field holding the type, a kit figure seen small and from behind, blotchy textured walls, bare primitives, art that reads as a flat chart. So go closer and lower, let the subject own two thirds of the frame, and give every surface a real material with wear, light and contact.

Type place is yours to decide where this picture leaves quiet. The deck needs type in at least four distinct places and no more than two neighbours in the same spot, so stay near the suggested seat.

## The copy (fixed)
- kicker: `The answer`
- counter: `04 / 09`
- headline (verbatim): `The sensor saw a street sweeper`
- dek (verbatim): `In a test before the AI, radar on 10 Interstate 35 ramps kept flagging vehicles that weren't wrong-way drivers, mainly street sweepers. One roadside post stands for each ramp.`
- labels: []
- claim ids (the `src` furniture): `c21 c25 c26`
- site line `.tx-site`: `texasaidocket.com`

Every factual sentence stays word for word. A dek sentence that only describes the picture is yours to rewrite to describe the picture you drew, with no new number, date, name or claim. "Drawn to illustrate" wording appears once a deck, on slide 1 only.

## The spine
- Tone explainer: bright, curious, saturated, cerulean over ice blue with a clean near white key and navy shadows. Outdoor frames `TXT.sky(R, W)` from `TXT.V2_WORLD.explainer` (tune a copy). Studio frames `TXT.studio(R, CH.studioOpts())`. Shadows lean navy, never black. No dark room, no black type band. value_register measures grey mid tones (at most 0.30 of the frame), vivid share (at least 0.20) and near black (at most 0.25).
- THE ACCENT, detector lime #C8F22B, means exactly: a thing the ramp sensor flagged as a wrong-way driver. It appears only on that, never on anything else, and never as a label. It IS on this frame, at least half a percent and under eight percent of it, unlit so the grade keeps its hue.
- Honesty: no logo, no brand, no badge, no plate text, no likeness of a real person. The only legible words allowed in the art are the standard sign's own WRONG WAY. Numerals only in DOM type from the copy. Nobody is hurt.

## The neighbours
- frame 3: a big brass beam balance on a studio sweep, 15 small signs against one detector. Type: under the beam between the pans, or the clear studio above it
- frame 5: a lineup wall ruled for height with four columns, a sweeper, a sedan, an empty spot and a bicycle with a bird. Type: across the top of the wall above the columns
Do not pick the same camera or composition as either neighbour.

## What the last decks drew (do not repeat)
- Dec 22: clinic corridor, four shadows, carpet, doorways, shirts on pegs. Dec 23: microscope, slides, tally counter, ream pile. Dec 25: exam room, adding machine tapes, paper piles, monitor, clinics on a road, rain gauges, glass door. Dec 26: Gulf beach, cylinders, hook board with hard hats, page in the sand, tiles, pilings in surf, mailbox, gate. Dec 27: city pool and rings, patchwork quilt, street lamps, hospital tower, breaker switches, cowboy boots, door frame, binders, lifeguard stands and a coin jar.

## The figures (window.FIG, exactly)
`{"test_ramps": 10}`
Every count, height or angle drawn is read from window.FIG in your code, with a check that throws on a mismatch. Never type a figure into the art.

## Acceptance (the critic grades against these)
- the largest object above is present, modelled and in contact with its ground at 432 px, and owns at least a third of the frame height
- the count or proportion drawn matches FIG and the picture says its beat without the text
- the type is seated with CH.seat where the picture left quiet, never on a plate, hook and dek clear of every hard edge
- no legible text, logo or brand mark is drawn in the art, except the standard sign's own two words
- `TXDECK.finish(cx)` is the last call on the art canvas
- THE SLIDE BAR in BESPOKE.md
