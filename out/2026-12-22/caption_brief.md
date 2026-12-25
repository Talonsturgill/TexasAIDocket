# Caption room brief, extra edition in the December 22nd slot (real date December 24th, 2026)

Read `knowledge/carousel/CAPTION_CRAFT.md` in full and `config/brand.yaml` (voice, `linkedin_post`). Then:
- Story: record item tx-2026-0436, Texas A&M's DreAMS tool. Verified claims `out/2026-12-22/claims.json`, story `tamu-dreams` ONLY (c89, c90, c99 to c134). Figures `out/2026-12-22/figures.json`. Storyboard `out/2026-12-22/storyboard.md`.
- Every numeral in the caption is a value in figures.json, or a date. "less than 20%" is a ceiling and "more than 60%" a floor. Write them that way.
- Hard honesty limits: research and proof of concept, NOT in clinical use. Risk is PREDICTED risk. No patient was treated and no outcome measured. Never say it lowers risk, saves lives or is used by doctors. "Thousands" of records and the "10 year" horizon are not in the claims file and stay out. Name no county and no city. For the comparison cite c111 (the university's "at least 20%") or c130 (the abstract's "over 20%"), never a blend.
- The university story is dated December 22nd. Never present that or the slot date as today. The paper is dated July 9th. Dates in the post's own year carry no year.

## Off the table (ledger_check --exclusions)
Opening moves: the who, the before and after, the two things, the object, the number that is wrong, the correction.
Structures: Zoom out, Ladder, Ledger.
Closing substance: name what is still not public, and how big that is.
Recent first lines, so no skeleton survives a change of nouns: "Perfect on one kind of lymphoma." / "532 more vehicles across 18 companies." / "A Round Rock plate reader, gone dark." / "Nobody in the cab. IKEA freight in the trailer." / "Wind and smoke too often keep the aircraft down. On December 8th in Bryan, autonomy went up."

## The feed directive
Instagram is on hold for early answers: the first line opens the question the deck answers and does not give the answer away.

## House rules
Month first ordinal dates with no year, no em or en dashes, ranges read "X to Y", no colons or semicolons, no emojis, straight quotes, "can't" never "cannot", never "gap", "gaps", "matters", "pattern" or "patterns", no sentence opening with "And" or "But", no first person, no comma after a coordinating conjunction, few commas (split the sentence instead). The body's last character is a question mark, then the tag block of exactly three niche hashtags alone on the last line. LinkedIn depth: 900 or more characters in three paragraphs. The site is texasaidocket.com.

## What the machine has learned
A claim's own paraphrase can assert more than its quote. Write from the quote.

## Output
Write JSON to your `out_file` with keys `caption` (the complete post), `opening_move`, `structure`, `closing_move`, `first_line`, `claims` (ids used). Hand back the first line and the path only.
