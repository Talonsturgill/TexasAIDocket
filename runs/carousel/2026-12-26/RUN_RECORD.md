# Run record, December 26th, 2026 (run woke December 27th at 05:02 UTC)

## What shipped

- Deck on Starbase's December 9th approval of SpaceX's tax agreements (item tx-2026-0246, updated this run), nine frames, bespoke mode, tone wonder.
- Web article `ledger/articles/2026-12-26.json`.
- Record: tx-2026-0246 updated. Admitted tx-2026-0440, tx-2026-0441, tx-2026-0443 and tx-2026-0444. tx-2026-0442 held.
- Fact boundary held on every surface: the city's papers prove the agreements were approved. They do not show an executed copy or a payment. The December 9th minutes are a draft awaiting approval. The Cameron County vote count is not printed, because no source fetched here states it.
- Panel, two rounds. Round 1 median 7.632 (integrity 7.35, craft 7.45, reader 7.71). Round 2 median 7.71 (integrity 7.41, craft 7.88, reader 7.78), spread 0.47, no hard fail in either round. It ships at the round cap, 0.29 under the 8.0 top rung.

## Rounds and backups

- 27 slide artist spawns budgeted and used: nine first builds, nine repairs, nine rebuilds. Three slide critic spawns and one flow critic.
- Slide critic scores by round, frames 1 to 9. Round 1: 6.8, 7.0, 7.4, 6.4, 6.0, 7.0, 7.2, 6.8, 6.6. Round 2: 7.3, 7.4, 7.8, 7.8, 6.8, 6.8, 7.5, 7.5, 7.3. Round 3: 7.5, 6.3, 7.7, 7.3, 6.4, 6.5, 7.5, 7.4, 7.4. Round 4 read only the five frames changed after panel round 1: slide 2 7.0, slide 4 7.4, slide 5 6.8, slide 7 7.4, slide 8 7.4. Slide 7 was redrawn once more after that reading and no slide critic saw the last version. The round 2 judges did.
- The flow critic moved the city tax slide from eighth to seventh, so the exit runs straight into the close. The round 1 critiques of those two frames were renumbered with it.
- The gate findings file reached disk after the round 1 critics had started, so neither read it. The round 2 artists did.

## What moved between the panel rounds

- Slide 5 was rebuilt as a tile terrace by the surf. Slide 9 lost its barge, took a new camera and crop, and got a directional ripple shader in place of the chassis foam. Slide 4 has a sharper page, slide 2 blue-grey moulds, slide 8 a wider gate angle, and slide 7 a brighter street and a light pencil city row.
- Copy changed on slides 1, 4, 5, 6 and 9. The art director accepted the three audition frames again after each change.

## Named by the judges and left, because the round cap repairs hard fails only

- Slide 4 quotes that nothing obligates SpaceX to build and does not carry the rest of the sentence, that building is a condition of the abatement. The article says so in its first section and the sources block now says so beside c23.
- Slide 5's "To 2051" label sits on the later tiles, so grants can read as starting in 2037. The dek above it says they run from 2027.
- Slide 6 does not say the payments go from SpaceX to the city. The sources block and the article do.
- Artwork 7.5. All three judges named slides 5 and 2. Craft floor 8.5 stands down at the cap.

## Found in Phase 16

- The ship check found four fatal lines after the last panel round: FIG lines, depth floor, locators and the sources block. All nine slide sources were edited and re-rendered with a pixel difference of zero, then the art review was bound again by a fresh art director reading. The panel scored those same pixels, so its median was computed again from the same three cards and came out identical. The sources block was rebuilt so every id a slide prints resolves.
- The archived claims file was cut from 72 claims to the 43 on this story. The page had been listing every candidate story's claims.
- The article printed "90%%". The number token carries the quote's own percent sign and the prose wrote another. About a dozen live articles had the same defect. The site builder now prints one. A two line test for it belongs in `tests/test_article_edition.py`, which is a maintainer's file, so it is a proposal in the machine queue. It passed here before it was taken back out.
- `tests/article_edition.mjs` can't resolve Playwright here, so a scratch copy with the path rewritten ran. 1,680 reader checks passed.

## The night's record work

- Re-verify: only tx-2026-0053 stays rotten. Page checks for the grid and water pages exited 2 with one advisory each (one missing day, the collector's lane).
- Caption: opening move "the who", structure "Two columns", closing "ask the one question the decision leaves open".
- Texas Tribune leads read as leads only. The newest is a December 17th story on four data centers and water in Caldwell County, a county the record already covers. CourtListener search now answers "Authentication credentials were not provided", so no federal docket was read. A web search found no lawsuit over the Starbase agreements.
- Social feedback: the private feedback repository was not opened, and no action was taken, so `social_feedback.json` is empty.
- view_loop: medium, explore false, opening_watch velocity.

## Craft refresh

Eight searches, short of the ten suggested.

- Glossy organic materials, thickness and clearcoat. https://threejs.org/docs/pages/MeshPhysicalMaterial.html.md
- Shoreline foam and wet edges come from a depth or world height mask at the waterline, not a texture. https://discourse.threejs.org/t/unlit-water-shader-with-foam/11641/2
- Board formed concrete, tie holes and board marks in one tileable set. https://3dtextures.me/2026/04/02/concrete-wall-formwork-016-free-seamless-pbr-texture/
- Physical infographics read when the unit is a thing people already count. https://flowingdata.com/2014/12/11/physical-infographics
- Glaze pools in recesses and thins over raised texture, so colour and roughness follow a thickness mask. https://greyscalegorilla.com/blog/turning-real-ceramics-into-render-ready-materials
- Crackle is a crack network from glaze shrinking more than its body, so one spacing parameter drives it. https://digitalfire.com/glossary/Crackle+Glaze
- Carousel cover practice. https://www.oktopost.com/blog/linkedin-carousel-pdf-best-practices/
- Signed distance union for organic forms returned nothing usable.

## Earlier scheduled posts

- Read at the provider for editions 2026-12-25, velocity-2026-12-25-1 to 3, velocity-2026-12-26-1 to 3 and weekly-2026-12-25. 42 published, 20 still scheduled for December 27th, none failed after scheduling.
- The roundup's TikTok never landed (HTTP 400, title over 90 characters). It is reported, not reposted.

## Discoverability signoff

- Share card: tx-2026-0441 opened. The title wraps cleanly and ends on a whole word.
- /questions/: read. 409 answered, 6 with an open comment window.
- llms.txt: the open right now list holds 9 items, tx-2026-0443 and tx-2026-0444 among them.
- /sources/: 2730 of 3041 claims sit on a primary document (731 documents, 271 publishers). The top publisher is pol.tasb.org.
- /topic/: 8 beats. The power and grid card says 26 and its page lists 26.
- /place/: 246 of 254 counties have a page. Search console: NOT LOOKED AT. Scanner D1 counts: unknown.

## Timing

- Minutes from wake: record 26, audition 71, art 75, review 159, panel 184, package 208.

## Did anything prompt

- INTERIM reading, taken in Phase 17. The audit counted 129 of 2,347 tool calls as waiting on a human, the longest 31.1 s and most of them Agent spawns. Nobody was here to answer, so this most likely measures the automatic permission step rather than a dialog. The no-stall hook was armed at 05:03 UTC and refused nothing. Phase 19 takes the reading that counts.

## Machine

- The weekly machine pass is due and belongs to the Texas Machine Fix routine at 9 AM Central. This run raised four queued items and added nine.

## Gate status

<!-- gate-status:begin -->
| gate | status | detail |
|---|---|---|
| claims         | PASS   | 72 verified claim(s) |
| render         | PASS   | 9 slide(s) |
| qa             | WARN   | 0 fail(s), 8 warn(s) |
| aggregates     | PASS   | 9 declaration(s), 13 numeric phrase(s) in the render, all re-derived |
| assembly       | PASS   | 9 slide(s), 9.31 MB, vector |
| score          | WARN   | 7.71 at the round cap after 2 round(s), the finished deck ships; 8.0 top rung, shortfall named |
| labels         | PASS   | 25 claim id(s) checked, every label beside one traces to the shape its claim proves |
| quantifiers    | PASS   | 82 published string(s) read from one list, every universal names its set |
| verbatim       | WARN   | no dossier declares a `verbatim:` block, so no on-frame string was held to a quote |
| dossiers       | PASS   | 29,279 chars planned |
| caption        | PASS   | 132 words |
| craft floor    | PASS   | 9 frame(s), median 2123, floor 382 |
| plan vs render | WARN   | 8 of 45 acceptance item(s) checkable |
| texan          | WARN   | places Cameron County / body yes / deadline yes / next step NO |
| absences       | WARN   | 0 of 3 scoped to a named document, 3 unscoped |
| numerals       | PASS   | 31 numeral(s) over 9 frame(s), every one reachable |
| completion     | PASS   | the deck shipped |
<!-- gate-status:end -->

## After the merge, deck delivery (Phase 19b)

- The deck Reel's judge scored the cut 57 of 85 in round two and it went out released at the cut cap. One hard fail is left on it, T4, picture tags below the y 1248 safe line.
- Scheduled on Telegram, LinkedIn, Instagram, Facebook, TikTok, YouTube, X (three posts) and Pinterest.
- **Bluesky never went out.** The post was claimed at 17:39 UTC, and the publish command was stopped by its two hour limit before anything was sent. The claim reads UNKNOWN. The rules allow no second attempt on a claim, so it was not sent again. The provider's history and schedule show no such post.
- The cause was the upload check transcribing the same Reel about nineteen times. The check now keeps a transcript by the sound's own hash.

## After the merge, velocity posts for December 27th

All three are voiced animated videos and all three are scheduled on LinkedIn, Facebook, Instagram, TikTok, YouTube, X, Bluesky, Telegram and Pinterest.

| Post | Story | Track | Plan score | Cut score |
|---|---|---|---|---|
| 1 | Permian drillers pitch cleaned brine to data centers | Friend to friend (CC0) | 93, released at the round cap with its two hard fails fixed | 92, ship |
| 2 | Flock AI plate cameras in Dallas and Temple | Day Bird (CC BY 3.0) | 90, pass | 88, ship |
| 3 | ERCOT's survey of 429 data centers, answers the developers gave and nobody checked | Summer Pride (CC0) | 93, pass | 88, ship |

- The review held post 3 for a false half built label and a doubled hand, and post 1 for a glove floating off its arm. Both were redrawn before anything was sent.
- Post 2 went out before the caption timing fix below. Some of its words are up to 0.46 s off the voice.
- Post 1's first track faded for 14 s in its own file, so the next track in the lane's order replaced it.
- Reported and left: the music credit uses curly quotes, and scene 5 of posts 1 and 3 has no character.

## After the merge, script changes made by this run

These files belong to the `human` lane. They were changed because tonight's own Reel and posts could not ship without them, and each has a self-test.

- `scripts/video_gate.py`: the upload check listens to a Reel in short pieces cut at pauses, and keeps the transcript by the sound's hash.
- `scripts/deck_reel.py`: the music opens on an audible hit. In velocity posts it comes back promptly after the last word, a quiet song ending is lifted to 18 LU under the voice, and a song that drops out inside a long pause no longer leaves dead air.
- `scripts/deck_reel.py`: caption times come from short stretches of speech. Timed over a whole read, the last line of one post sat almost a second late.

## Nightly check (Phase 20)

- No caption broke a rule. The Instagram BILLS reply is active. No copyright notice was found in the mail.
- Queued for the 9 AM fix, all in `knowledge/carousel/MACHINE_QUEUE.md`: the film's closing question, back to back Lyria turns, two Telegram film posts with no story link, the story rule check that crashes, the check that calls a scheduled post missing, and the roundup's TikTok title.
