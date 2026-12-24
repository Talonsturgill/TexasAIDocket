# Directors room brief, December 23rd, 2026 (BESPOKE + LOOK V2 run)

## The story (read these files, never retype them)
- Docket item: tx-2026-0429 in ledger/docket.json. Texas A&M College of Veterinary Medicine and Biomedical Sciences trained an AI (YOLOv11) on smartphone photos of dog lymph node cytology taken through a microscope. It measures the share of small versus intermediate-to-large lymphocytes, and on its independent test set it called every aspirate correctly as lymphoma or not, though it misread some single cells. Published in Veterinary Pathology (online August 30th). University story December 23rd. Brazos County.
- Verified claims: out/2026-12-23/claims.json, claims c1 to c15 ONLY for the deck. Nothing else exists.
- Computed figures: out/2026-12-23/figures.json (cells_annotated, images, smartphones, dogs_non_lymphoma, dogs_lymphoma, dogs_total, map50_pct, f1_pct, cells_per_image, days_paper_to_story). Every drawn count is read from here.
- The counter-image is in the source: Dr. Candice Chu says the study does not establish that the system can diagnose every form of lymphoma, and clinical use would need samples from multiple institutions (c6, c7, c15). The deck must carry it.
- Selection reasoning: out/2026-12-23/selection.md.

## Mode
BESPOKE (knowledge/carousel/BESPOKE.md wins) under LOOK V2 (CLAUDE.md section LOOK V2). Pitch the deck's visual ARGUMENT, a TONE and nine BEATS (what each frame must make a reader feel and know, the figure it carries, the claim ids). Do NOT pitch archetype layouts, rects or depth blocks; each slide's artist owns its world, light, camera, type seat and medium. Name the kit models you expect from knowledge/carousel/ARSENAL.md (K.make names) and any model the kit lacks in metres.
- Tone: the last six decks were win, watch, wonder, explainer, watch, wonder. Do not pitch `watch`. `people` or `explainer` are preferred; argue your choice.
- Accent: ONE meaning, never two joined by "or".
- "Drawn to illustrate" is printed once a deck at most.
- At least one beat draws the evidence directly with a measured scale (cells, images, the 11 and 34 dogs).

## What the last three decks were charged for (do not repeat)
- Dec 15 (Kodiak trucks): the hero kit mannequin cropped with head cut off, empty sky, tiny props.
- Dec 16 (Flock cameras): 63 tiny repeated tiles on a flat violet tray in a void; top 38% empty field behind type.
- Dec 17 (TxDMV AVs): a figure the dek named that never appears in the render; empty lower third; aerial read as stripes.
- Shared: subjects too small, empty bands, kit primitives left as primitives, data in the copy but not in the art.
- Recent subjects to stay away from: drone/aerial A&M survey (Nov 24), a wildfire helicopter (Dec 11), a radiology clinic (UTMB, Nov 25, gold beads on scans).

## Instincts (survived three runs): out/2026-12-23/instincts.txt
## Social feedback experiment this week: none ([]).

## Read
knowledge/carousel/BESPOKE.md, CLAUDE.md (LOOK V2 and THE ARTWORK IS RENDERED), knowledge/carousel/ARSENAL.md (KIT and ENGINE), knowledge/carousel/ILLUSTRATION_SYSTEM.md section "What still fails", knowledge/carousel/TECHNIQUE_LIBRARY.md (surfaces), prompts/carousel_studio.md.

## Return
Write your full pitch as JSON to out/2026-12-23/treatments/<lens>.json with: lens, tone, tone_reason, visual_argument, accent {name, meaning}, continuity_devices (at least two), beats [9 x {n, beat, feel, know, figure (figures.json key or null), claim_ids, picture_idea, medium (txthree|txbench|mix), kit_models}], hardest_frame and why, distinct_from_recent, risks. Hand back about 600 characters.
