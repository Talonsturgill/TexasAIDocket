# Directors brief, extra edition in the December 22nd slot (real date December 24th, 2026)

## The story
Record item tx-2026-0436. Texas A&M's DreAMS, an AI tool that searches patient records for "clinical role models": people with a similar medical history, health characteristics and lifestyle to a high risk patient, who have a lower predicted risk. A doctor uses them to set treatment goals a patient like this one has actually reached. Research, proof of concept, NOT in clinical use.
- Verified claims: `out/2026-12-22/claims.json`, story `tamu-dreams` only (c89, c90, c99 to c134). Nothing outside those claims exists.
- Computed figures: `out/2026-12-22/figures.json`. Every numeral on a slide or in the art comes from there. Read the bases: "less than 20%" is a ceiling and "more than 60%" a floor, never exact shares.
- Honest limits the deck must carry: proof of concept on a clinical trial and a national health survey (c110); risk is PREDICTED risk from a model (c89, c107); less represented patients may get fewer matches (c108); three steps remain before clinical use (c90, c114, c115). No patient outcome was measured. Never say it lowers risk, saves lives or is used by doctors today.
- The page names no county. Never draw or name Brazos County or a map pin as a fact. "Texas A&M" and "Mays Business School" are safe.

## Mode
BESPOKE and LOOK V2 (read `knowledge/carousel/BESPOKE.md` first, then the LOOK V2 and THE ARTWORK CARRIES THE DATA sections of `knowledge/carousel/ILLUSTRATION_SYSTEM.md`, then the ENGINE and KIT sections of `knowledge/carousel/ARSENAL.md`, lines 66 to 410). Look at `examples/bespoke-proof/2026-11-14/contact.webp` and `examples/look-v2-proof/2026-11-14/before_after.webp`.
Pitch: the deck's ONE visual argument, ONE tone, the accent colour with its ONE meaning, at least two continuity devices from ILLUSTRATION_SYSTEM.md, and nine BEATS. A beat says what the frame makes a reader feel and know, the subject you would put in front of the slide artist (named by kit model and options from ARSENAL.md wherever the kit has it, in metres otherwise), which figure from figures.json the art itself draws (`data_in_art`, at least six of nine frames, counts as counted objects or lengths at one scale), the claim ids, and the medium (txthree spatial scene or txbench material relief, at least six physical). No archetype layouts, no rects, no fixed headline position, no one world for every frame. Name the hardest frame and the build risk.

## Tone rotation
The last six decks were watch (Dec 9), wonder (Dec 11), explainer (Dec 15), watch (Dec 16), wonder (Dec 17), explainer (Dec 23). `people` and `win` have gone longest unused. A third `watch` in seven is refused. Colour, never black: shadows lean violet or navy, saturated tone albedos, subject at least half the frame.

## Variety exclusions (what recent decks drew, do not repeat)
- Dec 23: microscope and phone, glass slides, stained cells, tally counter, ream pile of sheets beside a person, staining racks, slide boxes.
- Dec 17: parking lot of cars, plate stacks, striping relief, bars on a sheet.
- Dec 16: pole camera, road as calendar, specimen tray, crosswalk bars, enamel tags, county relief.
- Dec 15: truck cab, empty seat, logbooks, machined columns against a 0 to 100 staff, acrylic sleeve.
- Dec 11: helicopter, smoke, burned squares relief, laptop map.
- Dec 9: pen nib, law reporter bay, card drawers with guide tabs, hearing table.
- Dec 7: card drawer with tabs, records room cartons, evidence tray, laptop hub.
So: no card drawer with tabs, no ream pile, no columns against a staff, no rows of identical units on a tray. Find this story's own objects.

## The feed directive (from the view loop)
Instagram is on hold for early answers: the cover line opens the question the deck answers and the answer waits for a later slide. Explore freely today, no topic lean.

## What the machine has learned (instincts, top five)
1. Read every repair at 432px against the defect it was meant to cure, because a repair can be worse than the defect.
2. A claim's own paraphrase can assert more than its quote, and every surface downstream inherits the excess.
3. Rebuild every artifact derived from a thing you just changed in the same commit.
4. Write every acceptance item so that rendering NOTHING fails it.
5. Run house_style_check straight after admitting anything to the record.

## House rules for any copy you propose
Month first ordinal dates with no year, no dashes, no colons or semicolons, no emojis, "can't" never "cannot", never "gap", "matters" or "pattern", no sentence opening with "And" or "But", no first person. Every factual string names its claim id.

## Hand back
Write your whole pitch as JSON to the `out_file` your prompt names. Hand back only a three sentence concept and the path.
