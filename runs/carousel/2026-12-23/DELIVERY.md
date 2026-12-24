# Delivery, December 23rd edition (written December 24th, 2026)

## Deck Reel (Phase 19b)

- Shipped cut: `out/2026-12-23/reel/build6/deck_reel.mp4`, sha256 `1ee0df3d946d8c3a1a39f125ebb7cbc111fca70e2a5a3445320c9e183d162766`, 70.5 s.
- Room: plan sealed at round 2, plan sha `3a4208c5fe5ff9d54081b046c0f4e80cc8b7eb7a2b6dab0d54791cb6f82fec85` (round 1 scored 40, round 2 scored 71, released at the cap).
- Film judge: round 2, released at the cut cap, score 71 (section 8 alone would say hold). Round 1 was build2 at 71.
  - No fact, likeness, brand mark or face hard fail.
  - Two hard fails were released with the cut:
    - T2 pace: "Veterinary Pathobiology / says the study doesn't" reads at 22.7 characters a second. The voice reads that stretch faster than 20, and no split brought it under. Released at the cut cap on the owner's instruction: "It's really stupid to stop the whole run on a caption".
    - P4: a dog bone in slide 1 and gloved fingers in slide 2 are on screen but not named in the plan.
- Video gate on build6: ok. Sound and motion check passed. video_fix check passed.
- The Reel went to every platform that takes a video. The owner said: "we always want reels, not photos".
  - Instagram (Fri Dec 25, 7:30 AM Central)
  - Facebook (8:30 AM)
  - YouTube (7:45 AM)
  - TikTok (Thu Dec 24, 6:15 PM)
  - X main post (Fri 10:15 AM), with two extras at 8:00 AM and 11:30 AM
  - Bluesky (7:30 PM)
- The other two platforms got their usual formats:
  - LinkedIn got the released PDF (Fri 7:30 AM).
  - Pinterest got its pin (Fri 2:00 PM).
- Telegram: there is a durable claim with outcome UNKNOWN. It came from a held (photo) publish that was stopped before any receipt. Upload-Post history read at 22:20Z shows no deck post on Telegram. It is never resent, per the claim rule.
- `deck_delivery.py owed 2026-12-23`: exit 0.

## Velocity lane (December 24th posts)

- All three posts are scheduled on all nine platforms. `velocity.py owed --date 2026-12-24` exits 0.
- Post 1's Instagram opening was shortened to 119 characters.
- Post 2's words.json had four false pauses where the voice was still speaking. They were closed, and the voice re-measured at 32.4 dB over the bed.

## Machine fixes made in this run (human lane, each merged on green CI)

- PR 721: the music credit stays on screen past the last caption. Also video_fix stem ratio, and the Phase 16 and 18 rules (shipped_check before the PR, merge method `merge`).
- PR 722:
  - video_gate finds a byte-identical sibling's review for the Facebook copy.
  - velocity build closes words.json pauses where the voice is still speaking.
- PR 724:
  - Captions: a title such as "Dr." never ends a caption page. A sentence whose cue is still fast is re-split. A sentence's last word never stands alone on a page (the alone "form." came up a quarter second late).
  - A caption pace fault never holds a cut released at the cut cap.
  - With a Reel, TikTok, Telegram and the main X post take the Reel, never photos. The uploader now allows a deck Reel on TikTok and X. LinkedIn keeps the PDF.
  - The Bluesky alt text credit drops domains.

## Disclosed

- PR 720 (this edition) was squash merged by mistake. The Phase 18 rule now names merge method `merge`.
- The pinned `sound_motion_check.py` caches its verdict on the video hash alone, so a words.json fix needs its sidecar moved before re-measuring. The file is a copy pinned to TexasAIDispatch and was not edited. It is queued for the machine pass.
- Auto mode refused the first held deck publish. On the owner's word the Reel path was finished instead, and the held publish was stopped.
- Prompt audit: 5626 tool calls measured, 174 waited on a human. The longest wait was 41.9 s, on Agent calls. The no-stall hook was armed at 05:08:53Z, judged the session unattended and refused nothing.
