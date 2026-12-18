# Directors brief, run 2026-12-17 (BESPOKE + LOOK V2)

## The story (record item tx-2026-0188, statewide)
The Texas Department of Motor Vehicles publishes an Automated Vehicle Authorization Program report.
Its December 14th report lists 4,678 authorized automated vehicles from 18 companies. Tesla Robotaxi
holds 2,295 (49 percent), Waymo 1,535. On October 29th the total was 3,164 and Tesla held 1,080.
Between the December 1st and December 14th reports 532 vehicles were added, 454 of them Tesla (85
percent). Tesla's count grew about 2.1 times in 46 days. The other 16 companies hold 848 together
and barely moved (one new company, Volvo, with 1 vehicle). The counter-image: authorization has no
fee and no expiry, the department says enforcement is unlikely below a serious bodily injury
standard, and TxDMV says the law does not let it require crash history (Dallas had asked for it).

- Verified claims: `out/2026-12-17/claims.json` (use only status verified; c101 to c142 are the
  TxDMV report and program page claims; c22 to c27 in the record item).
- Computed figures: `out/2026-12-17/figures.json` (every numeral on a slide comes from here or a
  claim; never type a number yourself). Computation: `runs/carousel/2026-12-17/compute.py`.

## Tone rotation
LOOK V2 tones: wonder, explainer, win, watch, people. At most two `watch` decks in any seven; the
last seven decks already carry two watch (December 9th and December 16th), so **watch is off the
table today**. Recent tones: Dec 16 watch, Dec 15 explainer, Dec 11 wonder, Dec 9 watch, Dec 8 win,
Dec 7 people. Pitch one of explainer, people, win or wonder and argue it.

## Rotation rule (travels with every brief)
> The rotation rule changed on 2026-09-16. Read `knowledge/carousel/ILLUSTRATION_SYSTEM.md`,
> "THE DECK IS THE UNIT", and judge against that. If anything in your own definition disagrees
> with it, this paragraph wins. At most TWO of the same archetype in a row and at least THREE distinct,
> not five. ONE visual argument, ONE light, ONE grade for the whole deck, and no screen at all,
> because the print register is deleted. Judge
> whether the nine frames read as one deck and whether at least two continuity devices are
> doing real work, and treat a deck that turns the page nine different ways as a FAULT.

On this BESPOKE run (`knowledge/carousel/BESPOKE.md` is the art doctrine and wins over one world,
one light, one rig and archetype rotation rules): pitch the deck's VISUAL ARGUMENT, its TONE and
nine BEATS (what each frame must make a reader feel and know), plus at least two continuity
devices from `ILLUSTRATION_SYSTEM.md`. The deck shares a SPINE (tone, palette, grade, type faces,
counter, site line, accent meaning); each slide is drawn by its own artist.

## Read before pitching
- `knowledge/carousel/BESPOKE.md`, CLAUDE.md LOOK V2 section, `examples/look-v2-proof/2026-11-14/`
  and `examples/bespoke-proof/2026-11-14/contact.webp` (approach, never subject).
- `knowledge/carousel/ILLUSTRATION_SYSTEM.md` (THE ARTWORK CARRIES THE DATA, What still fails).
- `knowledge/carousel/ARSENAL.md` KIT and ENGINE sections: name every object by its kit model and
  options (`K.make('...')`); for anything the kit lacks, give its size in metres.
- At least six of nine frames must carry a figure from figures.json in the drawn geometry
  (`data_in_art`: forty vehicles are forty rendered units, a ratio is two lengths at one scale).

## Exclusions (variety)
- Last four decks drew (do not repeat their subjects or devices): see `out/2026-12-17/tmp/last_four.txt`.
  December 15th was a driverless truck deck (an empty air ride seat, a safety observer, a county
  relief of a route): **no empty driver seat, no cab interior, no hands-off-wheel image today.**
- Topics off the table in the last 30 days include Kodiak IKEA trucks (Dec 15), Round Rock Flock
  cameras (Dec 16), TX Supreme Court Rule 13, ERCOT ride-through, Lubbock zoning.
- No reliability verdict, no safety verdict about any company. The record states what the report
  counts and what the law does and does not require.

## What the machine has learned (instincts.py --top 5)
See `out/2026-12-17/tmp/instincts.txt`.

## House rules for any words you propose
No em or en dashes, no colons or semicolons, never "gap", "matters", "pattern", no first person,
never "cannot" (use "can't"), no sentence opening with And or But, dates as "December 14th".
