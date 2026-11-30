# Slide brief, frame 6 of 9, 2026-11-28 (BESPOKE, LOOK V2, tone WONDER)

**You are the artist for this frame only.** Read `knowledge/carousel/BESPOKE.md`, `.claude/agents/carousel-slide-artist.md`, the LOOK V2 section of `CLAUDE.md` and `knowledge/carousel/ARSENAL.md` first. The deck plan is `out/2026-11-28/storyboard.md` (your dossier is its slide 6 yaml block, which carries your acceptance list; the CRAFT PLAN row is your starting concept). Claims are `out/2026-11-28/claims.json`.

## The story in one line
Riot Platforms said in its third quarter release of November 4th, 2026 (c11) that it signed a 15 year triple net powered land lease for the whole of its Corsicana campus, 910 MW of critical IT capacity on a contiguous 332 acre parcel, with a leading frontier AI lab it does not name (c1, c2). It calls it the largest lease in its history (c9). Riot delivers the land, the power infrastructure and the powered pads and keeps owning the high and medium voltage equipment (c6). The tenant buys, installs, owns and runs the computing and bears substantially all operating costs, power included (c5). Rent is payable on the full 910 MW irrespective of utilization (c4). Delivery is 400 MW in September 2027, 200 MW in January 2028 and 310 MW in July 2028 (c3). Riot estimates about $28 billion of total contract value and about $1.8 billion of average annual rent (c7), and a capital need of $6 million per IT MW, $5.5 billion overall (c8). The same lab leased at Rockdale earlier this year (c10). The state's accessibility filing for Riot's Corsicana data center building lists Navarro County (c25). The site has a direct 345 kV interconnection (c13) in the ERCOT market (c12). The close carries the utility commission's draft standard agreement for every large load in ERCOT, Project 59999 (c27, c32), which would require water and energy disclosure (c28), with comments due December 14th (c30). The fact check rejected every report naming the tenant.
RULES: the tenant is unnamed, never name, hint at or draw any AI company, logo or product. No Riot logo, no likeness of the real Corsicana site, no real building. Nothing for the tenant is built yet: no machine stands on any bay unless it is a clearly empty ghost. No people. No legible text in any art. Dollar figures are Riot's own estimates.

## The beat
6. THREE PHASES. Know: 400 MW in September 2027, 200 MW in January 2028, 310 MW in July 2028, rent within 60 days of each. c3.
Planned picture (a strong starting concept, not a cage; pitch three and you may beat it): three blocks of empty taped bays on black clay seen axonometrically at a raking three quarter, four full rows, then two, then three rows and one bay, separated by chalk access roads, a date pill at each block
Camera and largest object: AERIAL axonometric raking orthographic | three blocks of chassis compute_bay, warm concrete with yellow tape on umber clay and chalk roads, key at el 30 from the right, contact under every bay, tyre tracks on the roads
Data in art: bays_p1: bay counts of the three blocks, FIG.bays_p1, FIG.bays_p2 and FIG.bays_p3, with FIG.bays_per_row to a row, asserted in code
Planned type seat: see the dossier's composition bands. Put the type where YOUR picture leaves quiet.

## The copy (fixed)
- kicker: `Three phases`
- counter: `06 / 09`
- headline (verbatim): `Delivered in three phases by July 2028`
- dek (verbatim, except the one exception below): `Riot says 400 MW arrives in September 2027, 200 MW in January 2028 and 310 MW in July 2028. Rent on each phase starts no later than 60 days after its powered pads arrive.`
- labels: ["400 MW, September 2027", "200 MW, January 2028", "310 MW, July 2028", "One bay, 10 MW"]
- claim ids (the `src` furniture): `c3`

**The one exception.** A dek sentence that only describes the picture must describe YOUR picture truthfully. Rewrite only that sentence, add no number, date, name or claim. "Drawn to illustrate" is printed on frame 1 ONLY. Every other sentence stays word for word. House rules on any word you set: no em or en dashes, no colons or semicolons, no first person, can't never cannot, no sentence opening with And or But, straight quotes, banned words gap, gaps, matters, pattern, patterns.

## The figures (window.FIG, exactly)
`{"bays_p1": 40, "bays_p2": 20, "bays_p3": 31, "bays_per_row": 10, "bay_mw": 10}`
Every count or length you draw is computed from window.FIG in your code with a check that throws on a mismatch. Write exactly this line into your slide: `<script>window.FIG = {"bays_p1": 40, "bays_p2": 20, "bays_p3": 31, "bays_per_row": 10, "bay_mw": 10};</script>`

## The spine
- chassis: `assets/js/deck/2026-11-28-groundlease-bespoke.js` (declares `bespoke: true`, LOOK V2 tone `wonder`, accent wonder yellow `#ffcc00`). Load it after `txdeck.js` and `txlook.js`, exactly as the probe `out/2026-11-28/tmp/probe/slides/slide-01.html` loads it (copy its head and boot shape, never its picture; its render `out/2026-11-28/tmp/probe/render/slide-01.png` shows the compute_bay at a bad camera, the white blown slab is a camera and exposure problem to avoid). Use `CH.develop(await TXT.snapshot(R, {}), gl)`, then seat type with `CH.seat`, footer with `TXLOOK.footWash`, and `TXDECK.finish(cx)` last.
- accent on this frame: YES: the yellow accent means ONLY the leased capacity the rent is owed on. Use CH.tapeMat(K) or a compute_bay's tape.
- MATERIAL CODE: warm white chamfered concrete with yellow tape is a powered bay (`K.make('compute_bay', { lit, tape, apron, lod })`, userData.top is its top height). `K.make('pad_row', { count, perRow, lit, tape, lod })` is a block of exactly `count` bays (userData.count, userData.rows). Umber blackland clay (#5a4033, never near black, violet in shadow) is the ground. Galvanized steel and glass are the power. Helpers `CH.tapeMat`, `CH.concreteTex`, `CH.aim`, `CH.rigSpec`, `CH.rigOpts`, `CH.studioOpts`, `CH.roomOpts`, `CH.ortho`, `CH.pin`, `CH.project`, `CH.canvasTex`, `CH.rng`, `CH.lampGlow`. Plus every kit model in ARSENAL (transmission_tower, power_line, substation, padmount_transformer, power_transformer, chain_link_fence, checkpoint_gate, lath_stake, pickup, shipping_container and more). The chassis models are BASIC geometry; REFINE their look inside your own frame (dust, wear, clay splash) but never edit the chassis file. Anything else you need you build in your own frame, at true size in metres, never as a bare primitive.
- a TXBENCH relief file shape to copy (never its picture): `runs/carousel/2026-11-25/slides/slide-03.html` (CH.bootFlat, TXBENCH.relief under the chassis key).
- WONDER tone: golden hour, cobalt zenith, peach horizon, honey key, violet shade. Colour, never black. Grey mid tones fail value_register, so surfaces take saturated colour.
- type faces, counter, kicker, site line and `TXDECK.finish` are fixed. Everything else is yours.
- file: `out/2026-11-28/slides/slide-06.html`
- your render dir: `out/2026-11-28/work/render-06` (yours alone): `python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-11-28/slides --out-dir out/2026-11-28/work/render-06 --only 6 --timeout 300000`
- your concepts: `out/2026-11-28/briefs/slide-06.concepts.md`
- `@@ASSETS@@` resolves to `assets/` at render time. All scratch stays inside `out/2026-11-28/`; never write under any .claude directory.

## The neighbours
- frame before: 5. USED OR NOT. Know: rent is payable on the full 910 MW irrespective of utilization. c4.
- frame after: 7. NO NAME. Know: the tenant is unnamed, it also leased at Rockdale, and Riot has 1,151 MW leased in all. c2 c10 c14.

## What already ran, so do not repeat it
November 27th drew paper reams, Register pages, a server rack with a clipped page, a council dais and a pigeonhole sorter (watch). November 26th drew a turboshaft engine on a stand, a flight recorder, a blisk, a hangar bench and an open hangar door (explainer). November 25th drew glass lungs, manila folders, a card drawer and a family under a live oak (people). November 24th drew drone aerials over roofs and plate racks (wonder). Judges lately charged: small subjects on wide fields, flat red walls, a 3D bar chart of blocks on a flat field, primitive extrusions, grey pill labels, capsule people, flat elevations, top down trays reading as charts, uncountable units at feed size, missing contact shadows, a hero under a tenth of the frame, accent colour drifting under the grade, 'drawn to illustrate' on every dek (now ONE per deck, on frame 1 only). Place your type where THIS picture leaves quiet; neighbours put theirs elsewhere.
