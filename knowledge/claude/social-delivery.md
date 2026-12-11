Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

# Texas AI Docket

## Daily social delivery update (owner, November 10th, 2026)

For the daily routine, read the DAILY SOCIAL DELIVERY section in `prompts/daily_routine.md`.
It authorizes direct Upload-Post publishing of the finished edition to the bound brand accounts,
without an editorial approval link. It supersedes older social-posting bans and statements that
the email gates posting, including older phase documents. Preserve all existing release, rights,
quality, merge, archive and Gmail draft checks. Never send email. No credentials or permissions
are created by this update; missing authorized secure REST access is a reported social blocker.
Only the three daily media-upload endpoints are writable. Do not use comment, DM, account
management, feedback, edit or deletion endpoints, except the caption read-back's edit of an
already published Texas post and the one sources comment it adds (`scripts/caption_gate.py audit --fix`,
owner, December 6th, 2026). Other routines and unrelated external
communications retain their existing restrictions.



## Every Texas post passes the caption gate, one-offs included (owner, December 7th, 2026)

Any session in this repository that posts for Texas AI Docket, a one-off or a hand-built post
included, sends through `scripts/upload_post_rest.py`, which runs `scripts/caption_gate.py` on every
field before anything leaves. A post that cannot go through the helper is checked first with
`python3 scripts/caption_gate.py args <upload-arguments.json> --write` and sent only on exit 0,
with the fields that command wrote. Never call Upload-Post's upload tools directly with copy the
gate has not seen. The nightly `caption_gate.py audit --hours 30 --fix` reads every published Texas
post back and fixes what slipped, but that is the net, not the gate. The owner, the same day:
"every single post that you do, I don't care if it's big or small... it has to be just brilliantly
polished". A one-off is held to the velocity lane's hero depth in `prompts/daily_routine.md`
(LinkedIn 900 characters or more in three paragraphs, story illustration reviewed before it posts).

**A post the owner asks for directly is never blocked or held** (owner, December 8th, 2026: "my
rules should never block... what I'm doing... if I tell a post to go out, it shouldn't say, 'Oh, it
can't go out till a week from now'... I'm the person operating this"). The story rule, the caption
style rules, lane formats, hot windows and X slotting are for the automated runs. For his post, use
an `edition_id` that starts `operator-`, put his ask in the manifest as `operator_request`, and run
`upload_post_rest.py upload --operator "<what he asked>"` (or `caption_gate.py args ... --operator`).
It goes now; rules it breaks come back as `operator_notes` on the receipt, still repaired where the
gate can. Only a platform's own limits and the account binding still stop it.

**The seven day story rule is per platform** (owner, December 8th, 2026: "It should be per platform
on the deduplication checks"). A story told on X never blocks it on LinkedIn, Instagram, Facebook or
anywhere else; `story_guard.py check --platform <name>` judges one platform.

## One music rotation for every Texas post (AUTHORITATIVE, owner, December 5th, 2026)

*"I do want you to start rotating fresh tracks and no two posts ever should use like the same track
back to back."* Every Texas post that carries music takes its track from `scripts/music_rotation.py`,
which TexasAIDispatch carries byte for byte. The deck Reel and the roundup Reel get theirs inside
`deck_reel.py`. The daily film is checked in TexasAIDispatch. A one-off post (an announcement, a
special Reel) runs `python3 scripts/music_rotation.py --date <posting date> --films-from <Dispatch
checkout>`, uses a track from `oneoff_may_use`, and adds that date and track to `OTHER_USES` in both
copies in the same change. Never pass `--music` to `deck_reel.py` to pick a favourite. Pinterest
still gets no music (December 3rd rule).

## Every Texas video is voiced (AUTHORITATIVE, owner, December 6th, 2026)

*"idk why ur not using gemini tts and giving voice to the videos"*. The daily film in TexasAIDispatch
is narrated through its own `lean.py voice`. The deck Reel and the roundup Reel are narrated inside
`deck_reel.py` through `scripts/reel_voice.py`: Gemini TTS, the film's voice (Charon), headlines and
body first sentences read word for word from `copy.json`, music ducked under the voice, Pinterest
copy voice only with no music, and the Facebook copy is the Reel itself, voice and music. A
one-off Reel (an announcement, a special) is built with
`deck_reel.py` too, so it is narrated the same way. Narration text obeys the outgoing-writing rules
(no dashes, colons or semicolons, never "pattern", never "it's not X, it's Y", no follow lines).
The key is `GEMINI_API_KEY` in the routine's environment and is never printed or committed. Never
time-stretch a voice: a read that will not fit is cut to headlines. A voice failure ships the Reel
with music and names the reason in the run record.

## Lyria beats in the rotation, and Facebook gets music (AUTHORITATIVE, owner, December 6th, 2026)

*"I just listened to the beat. Yeah, it's approved. I don't want to use it for every single post
because, as you're aware, we don't do that."* Lyria is one source in the Texas music rotation beside
the rotating Kevin MacLeod tracks. `scripts/music_rotation.py` `lyria_turn` gives it about a third
of deck Reels and a third of films (never two in a row, never the deck and the film the same day),
the roundup every other week, and one velocity post a day, from December 7th, 2026. On that turn the
video plays a fresh beat `scripts/facebook_music.py` generated for it alone with Google's Lyria (the
`GEMINI_API_KEY` the voice uses, never printed or committed), so no beat is ever reused and none can
sit next to itself, and it carries no credit. Six lanes, as the owner set the taste ("not super
hood", music a room can move to, five to seven types): pop dance (default, most posts), melodic hip
hop, warm house, cinematic electronic (serious stories), disco pop (light stories), trapsoul (smooth
R&B in the Bryson Tiller sense, never hard trap, a rare test judged by views). Prompts never name an
artist and never ask for a real song. A video that also goes to LinkedIn gets only pop dance, warm
house or cinematic electronic. When no beat can be made the video plays its rotation track with its
credit. Every other post plays its rotation track with its CC BY credit, as before.

*Facebook gets music again.* That morning's copyright claims on Facebook were occasional, and voice
only was an overreaction. Every Texas Facebook video is the Facebook copy, which is the finished
video itself, music included, with a sidecar `.music.json` recording its SHA-256 and what it plays
(`library`, `lyria` or `none`). Both repositories' Upload-Post helpers refuse a Texas Facebook video
without a matching sidecar and refuse a library credit in the caption of a video that plays no
library track. Pinterest stays silent (December 3rd rule). TexasAIDispatch carries
`music_rotation.py` and `facebook_music.py` byte for byte.

## Gmail

The connector authenticates as `docket@alaskaaihq.com`. Scripts set it as a module constant
`DRAFT_TO`, never the account-relative `me` — the connector rejects `me` outright with
"Invalid email address", so every run that tries it burns a step rediscovering the address.
If the mailbox moves, change `DRAFT_TO` and this paragraph, and nothing else.

These routines DRAFT ONLY and never send.

**Pass the payload's body as `htmlBody`, never as `body`.** `body` is plain text. On 2026-09-23 a
run passed a hand-written plain text summary as `body`, no slide thumbnail rendered, and the owner
opened a draft with no deck in it. Read the draft back with `get_draft` before reporting it.
