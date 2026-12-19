### Shipping media and copy

Publish only this routine's final released edition, after all existing release gates and merge
requirements pass. A failed or cancelled edition is never made publishable by this section.
Do not revive older backlog editions as part of a daily run. Re-firing an already-produced
edition means reconcile its social status, not render or publish another copy. **One exception
(owner, December 16th, 2026):** the deck released the day before tonight's edition, when it has no
delivery claim at all, is delivered by tonight's run in PHASE 19b, Reel included, because its own
run skipped it. `scripts/deck_delivery.py owed` names it. Two days back is never revived.

Use REST `POST /api/upload_document` for the released LinkedIn PDF with its document title and post copy.
Use REST `POST /api/upload_photos` for the same ordered final slides on TikTok, where the connected
account supports that format.

THE DECK REEL (owner, November 30th, 2026; rebuilt December 2nd, 2026). Instagram, Facebook and
YouTube receive the deck as a vertical video, not as photos. Thirty days of analytics read on
November 30th: image decks reached 0 to 10 people each on Instagram and Facebook, while Reels from
the same accounts reached about 1,200. On December 2nd the owner called the first version bad: no
music anyone could hear, and text going by too fast to read. So the Reel now sets each slide's own
kicker and headline in large type over that slide's art, holds each long enough to read, and runs a
licensed music track under it. After the release gates pass, render clean art from the released
slide sources, then the Reel from the exact released slides, in order:

```
python3 scripts/carousel/reel_plates.py --slides-dir <run>/slides --out-dir <edition-scratch>/plates
python3 scripts/deck_reel.py --out <edition-scratch>/deck_reel.mp4 --pinterest-out <edition-scratch>/deck_reel_pinterest.mp4 --copy <run>/copy.json --plates-dir <edition-scratch>/plates --date <edition date> <slide-01> <slide-02> ...
```

`reel_plates.py` renders each slide again with its words hidden, nothing else changed. `deck_reel.py`
sets the kicker and headline word for word from `copy.json` (figures in the deck's accent colour)
inside the part of the frame the apps leave clear, holds each slide for its headline at a relaxed
reading pace (never under 4.2 s), pushes slowly into the art, and ends on a card with the brand,
the site and the music credit. The track comes from `scripts/music_rotation.py`, the one rotation
every Texas post with music shares (owner, December 5th, 2026: "no two posts ever should use like
the same track back to back"), out of `assets/reel/music.json` (Kevin MacLeod, CC BY 4.0). Always
pass `--date <edition date>`, so the deck lane lands on its own day's track, and never `--music`,
which leaves the rotation. The licence requires the credit, and since December 9th, 2026 the Reel has
no outro card (playbook L1), so every caption of a Reel that plays a library track carries the credit
line `credit_lines` gives. Never post such a Reel without it or swap in unlicensed or unlisted music. The Reel stays under 88 seconds, inside Facebook's 90.
**Pinterest gets its own copy (owner, December 3rd, 2026).** The Lubbock deck Reel pinned that day
was muted for copyright: Pinterest's audio matcher ties the MacLeod library tracks to third-party
claims and does not read the end card. The owner limited the fix to Pinterest and chose no music
there. `--pinterest-out` writes the same frames a second time with no music (only the voice, when the
Reel is narrated), plus `deck_reel_pinterest.mp4.music.json` recording its SHA-256. Pinterest
gets that copy only when its 2:3 pin cannot be built (the Pinterest media step below). Every other platform gets `deck_reel.mp4` with the MacLeod track and its credit, as before.
The helper refuses a Pinterest video without a matching `.music.json`, so never write one by hand.
**Every Reel is narrated (owner, December 6th, 2026: "idk why ur not using gemini tts and giving
voice to the videos").** `deck_reel.py` voices each slide with Gemini TTS through
`scripts/reel_voice.py`, in the daily film's voice, reading each headline and, while the Reel stays
near 70 seconds, the first sentence of its body, word for word from `copy.json`. The music dips under
the voice and returns between lines and on the end card. The Pinterest copy keeps the voice and has
no music. The key is `GEMINI_API_KEY` in this routine's environment: never print it, pass it on a
command line or write it anywhere. Read the JSON line's `voice` block. `used: true` with an
`accuracy` at or above 0.85 is a clean read. `used: false` means the Reel shipped with music only;
that never stops the edition, but put its `reason` word for word in the run record and the delivery
draft so the owner sees it the next morning. Every paid take is written to `out/paid/voice/` and
kept on the `paid-assets` branch before the next paid call, and so is every Lyria beat; a reason that
starts `spending stopped` means one could not be kept, so nothing more was paid for this run. Listen to the first five seconds of the file before
upload as part of the probe below: a voice that is missing, clipped or buried under the music is a
Reel defect to fix and re-render, not to post.
**Lyria beats and Facebook music (owner, December 6th, 2026, on the first Lyria beat: "it's approved.
I don't want to use it for every single post").** `scripts/music_rotation.py` gives Lyria about one
deck Reel in three (`lyria_turn`, never two in a row, never the same day as the film's turn), and
on that turn `deck_reel.py` plays a fresh beat Google's Lyria made for this Reel alone (the
`GEMINI_API_KEY` the voice uses), in one of six lanes picked by the story's mood (pop dance by
default, then melodic hip hop, warm house, cinematic electronic for serious stories, disco pop for
light ones, trapsoul as a rare test). A beat is never played twice. Its end card credits nothing,
and its JSON line's `music` reads `source` `lyria` with `style`, `model` and `credit` `[]`. When no
beat can be made the Reel plays the rotation track with its credit and `music.lyria_reason` says why;
put that reason in the run record. Every other day is a library day, as above. **Credit the music in
a caption only when the JSON line's `music.credit` is non-empty**, with exactly those words, and
never credit a Lyria beat. **Facebook gets music again** (the morning's claims were occasional, and
voice only was an overreaction): `deck_reel.py` also writes `deck_reel_facebook.mp4`, the Reel itself
byte for byte with its music and end card, plus a sidecar naming what it plays (`library`, `lyria` or
`none`). Facebook gets only that copy, as a Reel. The helper refuses a Facebook video without a
matching `.music.json` and a Facebook caption naming Kevin MacLeod on a video that plays no library
track, so never write a sidecar by hand. Report each post's music source (track or Lyria lane).
Pinterest stays silent.
**EVERY TEXAS VIDEO PASSES THE SOUND AND MOTION CHECK BEFORE IT POSTS (owner, December 9th, 2026:
"the Texas one needs that also"; "If something fails, it just needs to get improved until it
passes"; December 7th: "We don't skip days... ever."; December 8th: "it's not about blocking bad,
it's about creating good").** `scripts/sound_motion_check.py` is the Dispatch repo's check, carried
byte for byte (pinned in `config/sound_motion_check.json`; never edit the copy, never lower a bar).
The upload helper runs it on every video it posts, in every lane, and refuses one that fails or that
it cannot read. It wants the voice at least 10 dB over the music, the bed playing from the first
frame and never dropping out under the read, and real motion inside the picture: half the frames
acting and 70% of the shot time in acting shots. A picture pushed, panned or zoomed is a slideshow
and fails. So every Texas video (the deck Reel, each velocity post, the weekly roundup, a one-off)
is built to pass from the start, and a refusal is fixed the same day, never posted and never
skipped:
1. **Draw every scene rigged.** Each slide, scene or card source defines
   `window.txMotion = {seconds, frame: async (t) => {...}}`, which sets the picture at time `t`:
   the parts this beat is about move on their own (a person's arm, mouth on the words and blinking
   eyes, the machine's working part, a counter ticking to its sourced figure, a stamp landing, a
   light switching, a map route drawing), several at once, through the whole hold. Then
   `python3 scripts/carousel/motion_plates.py <sources...> --out-dir <plates dir>` renders each as
   `<stem>-plate.mp4` with its words hidden (and `<stem>-plate.png` when missing), and `deck_reel.py`
   plays those clips under the typeset words. A source with no `txMotion` is reported `unrigged`. A deck
   slide rigs its parts with `TXT.act` and `TXT.film` (`assets/js/txthree.js`), and `--strict` measures every plate with this check's picture
   test, naming a plate that is `weak`.
2. **Check the build.** Save the JSON line the builder printed (`> reel.json`), then
   `python3 scripts/video_fix.py check <video> --facts reel.json --out <folder>/fix.json`. Exit 0 is a
   pass. Exit 1 writes the orders: `scene_orders` names each scene that held a dead shot and what to
   rig or move more; `mix` is the next build's sound (the bed ducked deeper, no fade in, or the bed
   kept audible), and it carries the Lyria beat already made. Exit 2 is an unreadable file: build
   again.
3. **Carry out the orders and build again**, passing `--fix <folder>/fix.json` to the builder
   (`deck_reel.py`, `velocity.py reel` or `roundup.py render --reel --plates-dir`), then check again.
   Loop, the same day, until it passes; there is no round cap. A remake never pays twice: the voice
   is read from the takes in `out/paid/voice/` and the beat from the kept file, so a remake makes no
   paid call unless a line's words changed.
4. **Only when a lane truly cannot reach the bar** does the day post another format of the same
   story, and `video_fix.py` refuses that unless the record shows it: at least two failed checks on
   two different builds, and either the lane's last posting slot of the day has come
   (`--deadline <ISO time with zone>`) or the motion engine cannot render here (`--engine-broken
   "<motion_plates.py's error>"`). For a velocity post,
   `python3 scripts/video_fix.py fallback --fix <folder>/fix.json --lane velocity --edition <id> --photos <folder>/hero.png <folder>/scene-01.png ...`
   writes `fallback.json`, and the helper then takes those reviewed pictures (each named in
   `approved.json`) as a photo post on Instagram, Facebook, TikTok and LinkedIn. YouTube takes no
   photo post, so it waits for the remade video. The roundup already posts its slides as photos or a
   document under its own rules, so its Reel simply waits for the fix. The deck Reel never waits on its
   quality: its last cut round ships the best cut (PHASE 19b). Report
   every refusal, the rounds it took and any fallback, with its reason, in the run record.

The rest of the body copy stays in the carousel and in the caption. If the plates fail,
`deck_reel.py` falls back on its own to the whole released slides with the same pacing and music;
record which mode its JSON line reports. Probe the file and look at one frame from each slide
before upload: every headline whole and inside the frame, no slide's words doubled.
**Every Reel clears the room and the gate (owner, December 8th to 9th, 2026: "refuse any video that is
essentially a still", a director's room "before any render", and the playbook as the rubric).** This holds
for the deck Reel, every velocity Reel and the roundup Reel. Before the render, write a scene plan for the
Reel against its voice lines and run it through the room in `knowledge/shared/video/ROOM.md` with the agents in
`.claude/agents/film-*.md` (producer, director, two critics, fact checker, timing editor, naive viewer,
moderator), then seal it with `python3 scripts/director_room.py approve <plan.json>`. Render with
`--plan <plan.json>` (`deck_reel.py`, `velocity.py reel` and `roundup.py render --reel` all take it).
`deck_reel.py` now masters to -16 LUFS measured on the finished file, keeps the music 16 to 20 LU under the voice (22 to 26 LU on velocity Reels, 18 dB under in their gaps) and checks it with
`scripts/mix_check.py`, has no outro card (the credit rides in the caption, and on velocity Reels also over the last 1.6 s), opens the
music at frame 0, starts the first line by 0.15 s, sets captions at 60 to 72 px inside x 120 to 900 and
y 240 to 1248, and writes `<file>.render.json` beside the main, Facebook and Pinterest files with the
script, voice spans, stems, caption boxes and plan. Then the `film-judge` agent watches the exact file
against `knowledge/shared/video/PLAYBOOK.md` and writes `<file>.review.json` (verdict, score, hard fails, evidence per
rule, frames seen, the file's SHA-256 and the plan's). The publish helper runs `scripts/video_gate.py` on
every video and refuses one without an approved plan, a ship verdict at 85 or more, or that fails any
measured rule. The cut review has two rounds at most (owner, December 9th and 10th, 2026: review is a
backup, hard-capped, and by the last round the best cut ships, with no hold, skip or exit path). Round two
releases the best-scoring cut with `"released": "cut_cap"`, and the gate ships it with no score bar; only
a wrong fact, a real likeness or brand mark, or a deformed or blurred face still holds it, and that is
fixed the same night, never shipped. The deck Reel is never held for its quality (PHASE 19b). A day is
never skipped.
Publish it with REST `POST /api/upload` as `media_type` `video`: Instagram as a Reel,
Facebook as a Reel on the bound Page (the helper sets `facebook_media_type=REELS` for a deck), and
YouTube as a Short with a plain, searchable title of about 60 characters, no colon, and the caption
as `youtube_description`. LinkedIn keeps the PDF and TikTok keeps the photo carousel. If the Reel
fails to render, post the photo carousel to Instagram and Facebook as before and report the Reel
as blocked. No caption carries a follow line. Never close with "Follow for a new Texas AI story
every day" or any line like it (owner, December 3rd, 2026, said it makes the publication read as an
automation). The publish helper strips any such line. COMMENT BILLS (owner, December 2nd, 2026): on Tuesdays and Thursdays, Central time, the
helper itself adds one last line to the Instagram feed caption asking readers to comment BILLS for
the free daily email, and an Upload-Post account rule DMs each of them the newsletter signup.
Write the caption as on any other day and never add a BILLS line, a comment-for-a-link ask or a DM
promise yourself, on any platform or any other day. Convert WebP to supported JPEG/PNG if needed,
checking identical dimensions, full content and legibility; do not change the released artwork.
YouTube does not accept an image carousel through this flow, so YouTube gets only the deck Reel.
Never omit slides silently to fit a platform cap; report the unsupported format instead. Pass the LinkedIn document caption as `description`; any site CTA belongs only in
its optional `first_comment`. Do not invoke a separate comment-writing tool.

### LinkedIn organization tags (owner, November 30th, 2026)

Tag the organizations a LinkedIn post names on their own LinkedIn Pages. Texas page only, LinkedIn
only. No other platform and no other profile gets tags.

1. Write and check the LinkedIn caption first, exactly as today. Tags never change its words.
2. List the organizations the caption names by full proper name, at most five, such as agencies,
   cities, universities, hospitals, companies, ports and courts. Never people. LinkedIn lets an app
   tag a person only when that person has connected their own LinkedIn to Upload-Post, so
   officials and legislators are never tagged.
3. Find each one's official LinkedIn Page from a web search or the organization's own website,
   then confirm it with `python3 scripts/upload_post_rest.py read linkedin-org --query user=default --query url=<company Page URL or vanity name>`.
   It returns `urn` and `name`. The account allows 60 lookups an hour in total, so spend at most
   ten a run and never retry one in a loop.
4. Keep a tag only when the returned `name` appears in the caption word for word with the same
   capitals, and the Page is plainly that same body, not a namesake, fan page, local chapter or
   another state's office. Otherwise leave that organization untagged. You may change how the
   caption writes the name to the exact Page name only if the sentence still reads naturally and
   the caption passes its copy checks again.
5. Add `"mentions": [{"name": "<exact Page name>", "urn": "urn:li:organization:<id>"}]` to the
   LinkedIn manifest only. The helper tags the first exact use of each name in the post
   commentary (`description` for the PDF), re-checks every tag with Upload-Post before posting, keeps any tag it
   cannot confirm as the plain name and lists it under `untagged`.
6. Tags never delay or block a post. If a lookup fails, or the dry-run refuses the manifest over
   `mentions`, drop `mentions` and post untagged. Name the tagged and untagged organizations in
   the run report.

Use concise social copy. **No URLs in any public post text on any platform**, including
Facebook, LinkedIn, Instagram, TikTok, YouTube and Stories. This includes titles, captions,
descriptions, platform-specific overrides, bare domains, short links, and Markdown links. A short
brand CTA may use `https://texasaidocket.com/` only in Upload-Post's optional `first_comment`
on a feed placement that supports it. Omit the link if a first comment is unavailable, fails,
or is disabled, including on Stories and on TikTok without the verified comments capability.

**Every post sends readers back to the full story (owner, December 6th, 2026).** The helper does
this itself, so never hand-write the link. On LinkedIn, Facebook and YouTube feed posts it adds a
first comment linking the post's page on https://texasaidocket.com/ (or adds that line under a
first comment you wrote that has no site link). It sets Pinterest's pin link and Telegram's closing
link to the same page. Instagram, TikTok and X carry none, because a link there cannot be tapped
or is stripped. The page is the edition's own article, `articles/<date>/`, once this checkout has
built it, so the deck's manifests need nothing extra. Any other post (a velocity post, the
roundup) should name its best page as the manifest's top-level `site_page`, which must be a page
under `docs/` in this checkout (the helper refuses one the site does not build): the Docket record
`item/<id>/` the story is about, its bill `bills/<id>/`, its agency purchase `agency-ai/<id>/`, the
place or topic hub, or the article that covered it. With none, the helper uses the home page.
Never move a failed or unsupported comment link into the post and never republish to retry a comment.
Use the existing media or archive for source links and attribution; do not duplicate them in the
post. Do not change account settings, captions' core editorial content, or attached media
for this placement policy. If a license requires a link in the post body, use replacement media
with compatible attribution requirements instead.

Inspect the live upload schema for `first_comment` and placement options. Use supported fields
only; unknown platform options can be silently ignored. For TikTok, verify the account's publishing
settings with `read tiktok-settings --query profile=<bound-user>`, then use
`post_mode=DIRECT_POST` and `privacy_level=PUBLIC_TO_EVERYONE`, never an inbox draft. A TikTok photo post shows `title` as a short headline only, so always pass the full post caption as `description` (the helper refuses one without it and sends it to Upload-Post as `tiktok_description`, because Upload-Post ignores the generic `description` on TikTok whenever a title is present). Do not alter
account privacy or connection permissions. Set LinkedIn `visibility=PUBLIC` and YouTube
`privacyStatus=public`; use public visibility on the other authorized channels.
The owner's standing approval covers publishing the finished daily edition to these bound brand
accounts without another editorial review. It does not override a host/tool requirement for
action-time confirmation; if one is enforced, report that unattended delivery is blocked.

Upload the exact local released bytes directly as multipart data. The helper accepts local
files only and checks their SHA-256 before sending. If only a permanent verified HTTPS artifact
URL is available, download that released artifact into existing run scratch first, verify it
against the released SHA-256, and pass the local path. Never substitute a website player page.
Verify MIME type, dimensions, duration/page count and SHA-256 of the actual shipping bytes.

Prepare one JSON manifest per logical destination in the existing ignored run scratch directory:
`repository` (the full owner/repo above), `edition_id`, `user`, `platform`, `placement` (`feed` or
`story`), `segment_index` (zero-based; 0 for feed), `media_type` (`video`, `photos` or `document`),
`media` (ordered objects with local `path` and released `sha256`), `title`, and `options`
containing the official REST fields, and `story_major` only when the seven day story rule let a
repeat through as a major new development (the same reason given at the pick). Keep YouTube title/description separate. Never include keys,
headers, signed upload URLs or credentials in a manifest. Only use documented REST field names
(such as `target_linkedin_page_id` and YouTube `privacyStatus`), not MCP aliases such as platformOptions.

Run `python3 scripts/upload_post_rest.py upload --manifest <manifest.json> --receipt-dir <edition-scratch-directory> --dry-run`
to inspect the request, then omit `--dry-run` to publish AFTER the release gates, live account
verification, separate social ownership and history reconciliation below. The helper restricts writes
to the upload endpoints and one platform/placement at a time. It is a transport, not a substitute
for those production and duplicate checks. Use the same receipt directory on every resume.
Exit 0 is a dry-run/read success. Every real upload exits 3, including an accepted request:
this means reconciliation is required, not a failed command or permission to retry. Read its
receipt and poll the original request. Exit 2 is a blocker; preserve any existing receipt.
Exit 4 means the helper skipped one of the five December 1st platforms (not connected, or no
Pinterest board), or skipped a post under the seven day story rule (`skip_reason` starts `story rule:`,
a repeat of a story or beat told this week ON THAT SAME PLATFORM, or a late copy that would land on a
later Central day than the edition's first post on that same platform), and sent nothing. The rule is
per platform (owner, December 8th, 2026: "It should be per platform on the deduplication checks"):
a story told on X never blocks the same story on LinkedIn, Instagram, Facebook or anywhere else.
Record it as SKIPPED with its reason; never post it by hand.

**A POST THE OWNER ASKS FOR IS NEVER BLOCKED OR HELD (owner, December 8th, 2026: "my rules should
never block... what I'm doing... if I tell a post to go out, it shouldn't say, 'Oh, it can't go out
till a week from now'... I'm the person operating this").** Every rule in this prompt and in the
gates (the story rule, the caption style rules, lane formats, hot windows, X slotting) governs the
automated runs only. When the owner directly asks for a post, give its manifests an `edition_id` that
starts `operator-` and an `operator_request` naming what he asked, in his words, then run
`upload --operator "<what he asked>"`: it is sent now, unscheduled, with no story check, and any rule
it breaks comes back as `operator_notes` on the receipt instead of a refusal. Only a platform's own
limits (length, file format, the account a post goes to) still stop it. Never put `operator-` or
`operator_request` on a routine post.

### X (Twitter) — OWNER UPDATE, NOVEMBER 30TH, 2026

The owner connected this profile's X account in Upload-Post (@TexasAIDocket) and asked that every daily
post also go to X, written for X. X is one more authorized destination, one logical delivery
(`platform` `x`, `placement` `feed`, `segment_index` 0) through the same helper, the same durable
claim, history reconciliation and receipts as every other platform. Verify in `read users` that
the bound profile shows X connected and not needing reauthorization; if it does not, mark X
BLOCKED with the reason and carry on.

**Order and isolation.** Publish X LAST, after every other feed placement and Story of this
edition has been submitted. An X problem of any kind (copy refused by the helper, a provider
error, a rate or plan cap, a pending or unknown result) never delays, skips or retries another
platform, and never fails the edition. Report it on its own line as X FAILED, BLOCKED or UNKNOWN
with the exact helper or provider message, in the Gmail draft and the final report like any other
destination.

**Copy written for X, not a cut-down caption.** Write a fresh X post from this edition's facts
in this channel's own voice. The helper refuses anything that breaks these rules, so rewrite
and re-run the dry run rather than forcing it:
- At most 280 weighted characters (emoji and non-Latin characters count double). Aim for 180
  to 260.
- The first line is the hook and must stand alone in the feed. Lead with the most concrete
  fact of the edition (who, where, the number), in plain words. No question as a hook, no
  "thread" or "1/" markers, no "breaking", no emoji strings.
- One or two short lines after the hook carry the one detail a reader would repeat. A final
  short line may name the brand.
- No link, URL, bare domain or "link in bio" style pointer. Upload-Post strips URLs from X posts
  and replies on this plan, and the brand site lives in the X profile.
- Zero or one hashtag, and only if it is a real, specific tag people follow. Never a tag stack.
- The owner's rules for anything published under their name: no em dash or en dash, no
  semicolon, no colon (write a time as "8 a.m.", never "8:00"), never the word "pattern", and never the "it's not X, it's Y" construction.
- Every fact must already be in the released edition. Same sourcing bar as the caption.
- Send no `first_comment` on X. The helper drops it, because a link-only reply posts empty and
  a plain reply adds nothing.
- Pass the X post as the manifest `title`. Set `made_with_ai` to `true` only where the other
  platforms already disclose AI-generated media for this edition.

**Media.** Use the released, legibility-checked 4:5 feed images (JPEG or PNG, each under 5 MB,
converted the same way as for TikTok), in the released order, all of them. X gets the photos,
not the deck Reel. X shows at most 4
images per post, so the helper posts the deck as a short thread with
`x_thread_image_layout`. For a 9-slide deck use `1,4,4`: the cover slide alone on the first post,
where a single tall image fills the feed and its headline is not cropped by a grid, then the
remaining slides 4 and 4 in replies. For other counts keep the cover alone first and group the
rest by up to 4 (for example `1,4,3` for 8 slides). Never drop slides to fit X. The whole X post
fits in one post, so it stays on the first post with the cover; the replies carry slides only.

Manifest example (shape only): `"platform": "x", "placement": "feed", "segment_index": 0,
"media_type": "photos", "media": [all slides in order], "title": "<X post>",
"options": {"x_thread_image_layout": "1,4,4"}`.

**Evidence.** Poll the original request like any other platform and record the X post ID and
its `x.com` permalink when the provider returns them. Upload-Post's per-profile X cap on this
plan is 10 posts in a rolling 24 hours; a cap refusal is X BLOCKED, never a retry loop.

### X series, more X posts from each edition — OWNER UPDATE, DECEMBER 2ND, 2026

The owner asked this routine to use more of X's daily volume, because X is built for volume and the
goal is engagement: each edition now goes to X as a short series, not one post. After the main X
post above (`segment_index` 0), write and submit TWO extra X posts from this same edition, in this
same run, as X feed deliveries with `segment_index` 1 and 2. On a weekly roundup day (the run that builds the
roundup, below) submit extra 1 only and record extra 2 as NOT_APPLICABLE, "roundup day", because the
roundup's own X post takes that place in the budget. They are scheduled through Upload-Post
like every other post and go out on their own through the day. No new routine and no review step.

**What each extra is.** Each one is a native X post that stands alone, written from a different
angle of the same story, never the main post again in other words.
- **Extra 1, text only** (`media_type` `text`, `media` `[]`). Text posts draw the highest median
  engagement on X. Say what the decision means for Texans, a business or an agency, or what happens
  next and when (a vote, a deadline, a comment window), in two or three short lines.
- **Extra 2, one image** (`media_type` `photos`, exactly one image). Pick the single released slide
  that carries the edition's key number or its strongest visual (the same converted, legibility
  checked JPEG or PNG under 5 MB used for the main X post) and write a new hook built on that
  number or picture. Never the cover slide alone when another slide holds the number.
  Set `made_with_ai` to `true` only where the main X post does.

**Rules for both extras** (the helper refuses anything that breaks them, so rewrite and re-run the
dry run rather than forcing it):
- Every rule of the main X post above holds: at most 280 weighted characters (aim for 120 to 240),
  a first line that stands alone, no link, URL, bare domain or "link in bio" pointer, zero or one
  real hashtag, no em or en dash, semicolon or colon, never the word "pattern", never the
  "it's not X, it's Y" construction, every fact already in the released edition, no `first_comment`.
- Each extra opens with a different first line from the main X post and from the other extra, and
  shares few of their words. The helper compares the X posts of an edition and refuses a repeat.
- Lead with a fact. An extra may end on one short, specific question to Texans about the story,
  because replies are the strongest signal on X, but never open with a question, never ask
  "thoughts?", and never use "thread", "1/", "part 2", "ICYMI" or "in case you missed it".
- Write as a sharp Texas reporter talks on X, plain and concrete, with the number in the first line
  when the story has one.

**Order, time and the daily cap.** Submit the extras after the main X post of this edition, segment
1 then segment 2, through the same helper, claim, receipts and history reconciliation. Never pass
`scheduled_date`, `add_to_queue` or `async_upload`. The helper picks each extra's time from its own
Central slots (8 a.m., 11:30 a.m., 1:45 p.m., 4:30 p.m., at least an hour from any other X post)
and schedules it only where every rolling 24 hours keeps 8 or fewer X posts on this profile, counting
history (published, failed and refused alike) and pending scheduled posts. That keeps the profile
under Upload-Post's 10 a day cap with room for the agency-find stories. When no slot fits, or the
budget cannot be read, the helper sends nothing, prints state `SKIPPED` with the reason and exits
4. Record that extra as X SKIPPED with the reason, never retry it and never post it unscheduled. An
extra is not a required destination: SKIPPED, FAILED, BLOCKED or UNKNOWN on an extra never fails the
edition, never retries and never touches the main X post or any other platform. Report each extra on
its own line (X extra 1, X extra 2) with its state, scheduled Central time and, once published, its
permalink.

Manifest examples (shape only): `"platform": "x", "placement": "feed", "segment_index": 1,
"media_type": "text", "media": [], "title": "<X extra 1>", "options": {}` and `"platform": "x",
"placement": "feed", "segment_index": 2, "media_type": "photos", "media": [<one image>],
"title": "<X extra 2>", "options": {}`.

### Voice mode — OWNER APPROVAL, DECEMBER 6TH, 2026

The owner approved an occasional brand voice for Texas AI Docket. It is a mode, not the default:
most posts stay in the plain reporter voice above. Texas profile `default` only. Never Alaska.

**What it sounds like.** The Docket talks straight to the reader like it knows exactly what it is,
confident and a little amused. It may say out loud that the reader is scrolling or that Austin is
about to get loud. It never apologizes for existing and never makes itself sound small. The model
is a self-aware narrator who looks into the camera mid scene; borrow only that move, never any
character's name, image, quotes or look from any film or comic.

Three rules keep it from going left field:
1. Every joke sits on top of a real fact from the released edition. If the fact comes out the joke
   falls apart, which is how you know it belongs.
2. Plain words a 22 year old and a 52 year old read the same way. No slang, no meme formats, no
   forced lowercase. It leans toward younger readers through confidence and pace, never through
   vocabulary.
3. One wink per post. The rest is the news, clean.

Approved samples (shape, not templates; never reuse their wording):
- X: "Texas has 59 AI bills on file and the session hasn't even started. Lawmakers have read some of
  them. We have read all of them. The Legislature opens January 12 and the next 140 days are going
  to be long for a lot of people. We like this part."
- X reply when someone asks who covers AI in Texas: "Here. Every day."
- Reel first line: "You scrolled past three AI headlines today that had nothing to do with you.
  This one is about the power grid you're running your phone on right now."

**Where it runs.**
- X runs loosest: up to about one in four X posts of an edition (the main post or an extra) may
  carry the voice, and most replies.
- Instagram, TikTok, Bluesky and YouTube get a light touch: now and then a first caption line or a
  Reel's first spoken line, and comment replies.
- LinkedIn never. It stays professional. Telegram, Pinterest and Stories stay plain.

**Story types.** Good fits: the session countdown, absurd procurement and paperwork, stories the
Docket had first, big tech moving into a small Texas town, a government document funnier than any
joke. Never on deaths, injuries, layoffs, crime victims, health stories, anything about children,
disasters, or a lawsuit with a real person on the hurt side. Those get the plain voice every time.

**Guardrails (never break, in posts or replies).**
- Never say or hint that the Docket is small, new, one person, automated or run by AI agents, and
  never talk about how the work gets made. Answer the substance and move on. Self aware yes, self
  deprecating no.
- Wit aims at the take, the bill or the bureaucracy, never at a private person, their looks,
  identity, family or anything they can't change. No slurs, no threats, no doxxing, no profanity.
- No partisan side taking: laugh at a process, never at a party. No naming rival outlets to mock
  them.
- Stays factual: if a line needs a fact the edition does not carry, cut the line.
- Every copy rule above still holds: no em or en dash, semicolon or colon, never the word
  "pattern", never the "it's not X, it's Y" construction, no question hooks, no follow lines.

This applies to the deck's X posts, the velocity lane's posts and every other Texas caption this
routine writes. Comment replies run once a day from the film routine in the TexasAIDispatch repository, so this
routine sends none.

### Threads, Bluesky, Pinterest, Telegram and Discord — OWNER UPDATE, DECEMBER 1ST, 2026

**Threads dropped, owner, December 5th, 2026.** Texas does not post to Threads any more. Write no Threads copy and submit no Threads delivery, daily or weekly. The helper reports it `dropped by the owner` and, if a Threads delivery is ever submitted, skips it with state `SKIPPED`, `skip_reason` `dropped by the owner`, exit 4, before any claim or POST. Record Threads as SKIPPED (dropped by the owner) and never treat it as a missing or failed destination. The Threads rules below stay only as a record.

The owner asked that every daily post also go to Threads, Bluesky, Pinterest, Telegram and
Discord, each written for that platform, fully autonomously with no human review step. Each is one
more authorized destination, one logical delivery (`platform` `threads`, `bluesky`, `pinterest`,
`telegram` or `discord`, `placement` `feed`, `segment_index` 0) through the same helper, the same
durable claim, history reconciliation and receipts as every other platform. Texas profile
`default` only. Do not connect accounts during a run: the owner connects them in Upload-Post.

**Connected first.** At wake, after `read users`, run
`python3 scripts/upload_post_rest.py connected --repository Talonsturgill/TexasAIDocket`. It reports each of the
five as `connected` (present on the bound profile with `reauth_required` false) or
`not connected`, and for Pinterest the brand board it will use. Write copy only for the connected
ones. The helper checks again at upload: for a platform that is not connected it makes no claim
and no POST, prints state `SKIPPED` with `skip_reason` `not connected`, and exits 4. Exit 4 is not
an error and not a retry. Record that platform as SKIPPED (not connected) in `out/` run state, the
Gmail draft and the final report, and carry on. A SKIPPED platform is not a required destination
that day, so it never makes the run's social delivery incomplete.

**Pinterest boards (owner, December 6th, 2026: "why don't you make our Pinterest actually nice?").**
The helper pins each pin to the topic board in `config/pinterest_boards.json` whose keywords best
match its title and description (data centers, AI laws and bills, the grid and ERCOT, robotaxis,
schools, space, health and science, cities), and to the brand board "Texas AI Docket" when none
matches or the topic board is gone. It refuses any board outside that file. Do not pass
`pinterest_board_id` yourself. With no brand board, more than one, or a brand board that is not the
one in the file, the helper skips Pinterest (exit 4) with a `no board` or `more than one` reason:
report Pinterest as SKIPPED with that reason. Never create a board during a run. The pin links to
`pinterest_link` (below), which the helper accepts only as this story's own built page on
https://texasaidocket.com/ (an article, record item, bill or hub page), never the home page, an
index page or `/videos/`. With no such page the helper refuses the pin: report Pinterest BLOCKED.

**Order and isolation.** TELEGRAM FIRST (owner, December 6th, 2026: "Push it hard"). Submit the
Telegram delivery (and tonight's alerts, below) before any other platform of this edition; the
helper schedules Telegram at 6 AM Central, ahead of every other platform's first slot. Publish the
other four AFTER every existing feed placement, Story and X post of this edition has been submitted,
in this order: Threads, Bluesky, Pinterest, Discord.
A problem on one of them (copy refused by the helper, a media limit, a provider error, a rate cap, a
pending or unknown result) never delays, skips or retries another platform, and never fails the
edition. Report it on its own line as FAILED, BLOCKED or UNKNOWN with the exact helper or provider
message, like any other destination. Exit 2 from the helper on one of them blocks that platform
only.

**Copy written for each platform, not a cut-down caption.** Write fresh copy per platform from this
edition's facts, in this brand's voice (`config/brand.yaml` and the caption rules above: concrete,
declarative, Texas first, measurement over assertion). The helper refuses anything that breaks the
rules below, so rewrite and re-run the dry run rather than forcing it. Rules for all five:
- Lead with the most concrete fact of the edition (who, where, the number) in plain words. No
  question as a hook, no "breaking", no "thread" or "1/" markers, no emoji strings.
- No link, URL, bare domain or "link in bio" pointer in the copy or alt text. Pinterest and Telegram
  carry this edition's page in their own fields (`pinterest_link`, `telegram_link`), and the helper
  places it.
- Zero or one hashtag, and only a real, specific tag people follow. Never a tag stack.
- The owner's rules for anything published under their name: no em dash or en dash, no semicolon,
  no colon (write a time as "8 a.m.", never "8:00"), never the word "pattern", and never the "it's
  not X, it's Y" construction. They apply to alt text and the Pinterest description too.
- Every fact must already be in the released edition. Same sourcing bar as the caption.
- Send no `first_comment` on Bluesky, Pinterest, Telegram or Discord. The helper drops it there.
  Threads is the one exception, below.
- Pass each platform's post as the manifest `title`.

Per platform (limits are the helper's, counted in characters):
- **Threads** (tuned for Threads, December 1st, 2026), at most 500, aim for 150 to 350. Shorter
  posts draw the most engagement per view on Threads, and a post over 500 splits into a reply
  chain, so stay well under. Write it the way a sharp Texas reporter talks on Threads, plain and
  conversational, never a press release. The first line is the news itself (who, where, the
  number). The first line must make sense alone, because the carousel shows under it, and you may point
  to the slides ("swipe for the full record"). Then one or two short lines with the detail a reader would repeat to a friend.
  Lead with what the decision does for Texans, businesses or agencies, not with parties or
  politicians, because Threads holds back political content from people who do not follow the
  account. You may end on one short, specific question to Texans about the decision, because
  replies are the strongest ranking signal on Threads, but never open with a question and never
  ask "thoughts?". No hashtag in the text: the helper sends the topic tag `Texas` through the API
  (Meta's preferred way, one tag per post) and refuses a hashtag in the post. Do not send
  `threads_topic_tag` unless it is exactly `Texas`. No link in the post. Threads gets a reply under
  the post with the site link: send `first_comment` as one plain line with exactly one
  https://texasaidocket.com/ link (the page for this edition where one exists), under 400
  characters without the link. If you send none, the helper uses its default reply to the home
  page. Optional `threads_alt_text` (at most 1,000). Set `threads_is_made_with_ai` to `true` only
  where the other platforms already disclose AI-generated media for this edition.
Bluesky, Pinterest and Telegram were tuned for their platforms on December 2nd, 2026 (sources and
confidence are in `scripts/post_windows.py` and the helper). The helper schedules each into its own
best Central-time window, so write for the reader who sees it then.
- **Bluesky**, at most 300, aim for 150 to 260. Bluesky's audience is news heavy and its feeds run in
  time order or on keywords, so the first sentence is the news itself (who, where, the number) and the
  second is the one detail that makes it matter in Texas. Nothing else, no sign-off. Video draws the
  most interactions on Bluesky (Buffer, March 2026), so the media below is video. At most one
  hashtag, at the end, and only one a real Bluesky feed follows (#TxLege for a Legislature item,
  otherwise none). Set `bluesky_alt_text` (at most 2,000) describing what the media shows. Language
  defaults to English.
- **Pinterest**, the `title` 40 to 100 characters, aim for 40 to 90, with the search words (the
  agency, the place, the topic) in the first 40 characters, because Pinterest often shows only those.
  Pinterest is a search engine where a pin earns its reach over weeks, so write the pin as an
  explainer that is still true next month ("How ERCOT uses AI to forecast Texas power demand"), never
  as breaking news, a question or an exclamation. Required `pinterest_description` 150 to 500 (Upload-Post refuses more, and the helper shortens a longer one by whole sentences), aim
  for 200 to 350: two or three plain sentences that say Texas and carry three to five phrases a Texan
  would type into search (places and topics), what the pin explains and why it counts. No hashtags,
  emoji or pipes. The helper's Pinterest search check refuses a title with no Texas place or no topic,
  or a description short of those keywords. Set `pinterest_alt_text` (at most 500). Set
  `pinterest_link` to this edition's own page (the same page as the Threads reply), or leave it out
  and the helper uses the edition's article.
- **Telegram**, at most 988 (the helper adds the link line to reach Telegram's 1,024), aim for 300
  to 700. A channel brief readers take in from the notification. The first line is the headline as
  one plain sentence (the helper sets it in bold), then two to four short lines of the key facts,
  each on its own line. Write plain text with no markup, no sign-off and no link: the helper escapes
  the text and ends every post with "Full record on the Texas AI Docket" linked to `telegram_link`.
  Set `telegram_link` to this edition's page on https://texasaidocket.com/ where one exists (the
  home page otherwise). Leave `telegram_disable_notification` unset so subscribers are notified.
- **Telegram alerts** (owner, December 6th, 2026: Telegram gets breaking alerts first). Every item
  this run admits to the record and every AI bill in `ledger/bills/moved.json` gets one short
  Telegram post. After the site is rebuilt and before any delivery, run
  `python3 scripts/telegram_alerts.py build --out-dir <edition-scratch>/alerts`. It reads the durable
  social state and drops every alert already claimed (so nothing alerts twice, across re-fired runs),
  writes the copy from the record's own words, and writes one manifest per alert (`alert-<id>`
  edition IDs, the item's record card or a rendered bill card, the item or bill page as `site_page`).
  Upload each `ready` manifest through the helper (dry run, then upload) first of everything. An
  alert under `held` broke a copy rule or lacks its page or card: rewrite its copy in a JSON
  `{edition_id: copy}` and run again with `--copy`, or report it. The helper sends an overnight alert
  at 5:30 AM Central. The helper also ends every Texas YouTube description with the channel's join
  line; never write a Telegram join line anywhere yourself.
  A record-item alert (`alert-tx-...`) is a story, not a status (owner, December 8th, 2026, after the
  alerts retold Galveston and Ector County on Telegram the day after they ran there): the seven day
  rule checks it on Telegram like any post, and the helper refuses it when Telegram already told that
  story this week. Only the weekly roundup and moved-bill alerts stay exempt. An alert puts a story on
  Telegram alone, so the story is still owed to every other Texas platform: the velocity lane counts
  it as a candidate there, and the coverage check below queues what is missing.
- **Discord** (dropped by the owner December 2nd, 2026, so it stays unconnected and SKIPPED), at most 2,000 (aim for 300 to 900). A community update: the hook line, a few short
  lines of the facts and what happens next, and a short brand sign-off. Optional
  `discord_alt_text` (at most 1,024, one per attachment, separated by `|`).

**Media.** Use the same released, legibility-checked 4:5 feed images already prepared for
Instagram (JPEG or PNG), all of them, in the released order, or the deck Reel where named below.
Never drop slides to fit a platform's image cap.
- **Threads**: every slide as one carousel (up to 20 images, each at most 8 MB).
- **Bluesky**: the deck Reel, its music credit in the post when it fits 300, else in the alt text.
  Bluesky shows at most 4 images, so photos would drop slides. When the Reel is held, Bluesky takes
  the cover alone (one image, the deck's own first frame, so no slide is cut from a set), never
  nothing (2026-12-18; on December 15th and 16th Bluesky got no deck at all).
- **Pinterest**: the tall 2:3 pin (1000x1500) built over this edition's own cover art,
  `python3 scripts/pinterest_pin.py pin --art <edition-scratch>/plates/slide-01-plate.png --title "<on-pin hook>" --subtitle "<one short dek>" --accent "<deck accent>" --out <edition-scratch>/pin.png`.
  The hook is a short explainer line set large (it refuses a hook that only fits under 64 px, and
  deepens the wash until the title measures 4.5 to 1), and the pin goes as one image. The helper
  refuses any other Pinterest image, a slide or a square included, because only the builder writes
  the `.pin.json` record it checks. If the plate or the pin fails, pin the silent
  `deck_reel_pinterest.mp4` instead. Never pin `deck_reel.mp4`, whose library track got a pin muted
  on December 3rd, 2026.
- **Telegram**: every slide as one album (up to 10 images, each at most 10 MB). A deck of more than
  10 slides sends the deck Reel instead (at most 50 MB).
- **Discord**: every slide as attachments on one message (up to 10, each at most 10 MB and 25 MB in
  all, an unboosted server's limits). If the slides do not fit, send the deck Reel when it is at
  most 10 MB, otherwise report Discord BLOCKED with the helper's message.

Manifest example (shape only): `"platform": "threads", "placement": "feed", "segment_index": 0,
"media_type": "photos", "media": [all slides in order], "title": "<Threads post>",
"options": {"first_comment": "<one line> https://texasaidocket.com/<page>"}`, or for Pinterest `"media_type": "photos",
"media": [pin.png], "title": "<pin title>", "options": {"pinterest_description": "<...>"}`.

**Evidence.** Poll the original request like any other platform and record each post ID and its
permalink when the provider returns one (threads.com, bsky.app, pinterest.com, t.me,
discord.com/channels). A Discord post may return no permalink: record the request ID and the
provider's per-platform success. Never record a Discord webhook address, which carries a secret
(the helper refuses one). A rate or plan cap is BLOCKED, never a retry loop.

