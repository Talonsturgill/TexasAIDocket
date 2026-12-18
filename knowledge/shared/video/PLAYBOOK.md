# The video playbook (the room's rubric)

Sections 3 to 8 of the video study, written December 9th, 2026: the ten laws, the room, the scene
plan template, the rules by craft area, the slideshow detector and the scoring rubric. Every Texas
film is planned, argued and judged against this file. scripts/director_room.py holds each plan to
section 5 and records the room of section 4. scripts/video_gate.py measures the finished cut
against sections 6 to 8. The room cites this file's SHA-256, so a plan argued against an older copy
is refused.

`[S]` marks a published source and `[R]` our own reasoning.

## 3. The ten laws

These are the short form. Section 6 has the measurable rules behind each.

1. **Voice first, picture second.** No asset is chosen until the script and the voice track are locked. The library is searched only to fill a visual idea already written against a line. `[S Kurzgesagt, TED-Ed, UEN Pressbooks]`
2. **Every shot acts out the words under it, at the moment they are spoken.** A picture shown while its words are spoken improves learning with an effect size of d 1.31, the largest in Mayer's table. `[S Mayer]`
3. **Nothing on screen without a job.** Each character, prop and label names the words it carries. If it cannot, it is cut. Removing irrelevant material improves learning, d 0.86. `[S Mayer, Seductive details]`
4. **Characters act, never appear.** A character must do something, toward a goal, against something in its way. Characters that gesture and react help (d 0.58). Characters that just sit there add almost nothing (d 0.19). `[S Hooks, Mayer]`
5. **Picture adds what the words leave out.** It shares the sentence's subject and adds who, where, how big or what it looks like. Never "say robot, show robot", and never wallpaper. `[S Tompkins at Poynter, Hicks's third effect]`
6. **Beats link with "but" and "therefore", never "and then".** An "and then" script is what produces slideshow cards. `[S Parker and Stone]`
7. **The stake lands in three seconds.** Frame 0 is already meaningful, music is already playing, and the specific who or number is in words and picture by 3.0 seconds. `[S TikTok creative guidance, Instagram skip rate, Nielsen for Facebook]`
8. **Motion inside the frame, not drift over it.** Subjects act in the shot. Camera moves are motivated by a reveal. Ken Burns himself calls constant drift "mindless, anxious movement". `[S Poynter on Ken Burns, Cutting]`
9. **Sound is half the picture.** Music from frame 0, the voice 12 to 15 LU above the music, sound hits only on meaning, and the track's real ending on the last frame. `[S Torcoli et al., Sound On Sound, Chion, PremiumBeat]`
10. **Nothing renders until the room passes the plan.** A cheap animatic is critiqued by two critics with different goals, the director decides, and a separate judge scores the result against the rubric in section 8. `[S Pixar Braintrust, Du et al., Zheng et al.]`

---

## 4. The room. Who plans, who critiques, who decides

The room runs once per film, before the final render. Every film in a batch gets its own full room, the same as a single film.

### Roles

| Role | Owns | Never does | Basis |
| --- | --- | --- | --- |
| Producer | The brief. One proposition in one sentence, who the viewer is and what they already believe, the payoff frame, mandatories, target runtime. Owns facts and the source sheet | Plans shots | Creative brief practice, TV news producer `[S]` |
| Director | The beat list, the scene plan and the cut. Answers every note. Final decider | Accepts a note only because it was given | Pixar Braintrust, the director decides `[S Catmull]` |
| Timing editor | The voice track, word timestamps, shot lengths, cut points, J and L cuts, music edits. Runs the measured checks | Picks the story | Pixar puts the editor in every pitch `[S frame.io]` |
| Naive viewer | Watches with no context. Marks by timestamp every moment it got confused and every moment it stopped caring | Suggests fixes | Vox script editor notes, test screenings `[S Open Notebook]` |
| Critic A, the swipe-away viewer | Attacks the hook, dead frames, slow beats, anything that gives a reason to leave | Rewrites the plan | Nemeth on real dissent `[S]` |
| Critic B, the craft critic | Attacks every shot against the slideshow detector, the picture-to-words rules and the character rules | Rewrites the plan | Nemeth, Mayer `[S]` |
| Fact checker | Checks every claim, number and name against the source sheet with quotes | Gives style notes | Kurzgesagt source sheets `[S]` |
| Moderator | Runs the rounds, merges duplicate notes, drops notes with no evidence, ends the room on pass or at the cap. No creative vote | Decides creative questions | Catmull protects the room, adaptive stopping `[S Liang et al.]` |
| Judge | Scores the final plan and the final cut against section 8, item by item | Takes part in the debate | Checklist rubrics `[S Zheng et al., Lin et al.]` |

`[R]` The moderator and the director must be different agents. The director needs authority, and the moderator needs to be neutral enough to drop weak notes.

`[S Zheng et al., Panickssery et al.]` AI judges favor whichever version they read first, longer answers, and their own writing. So the judge runs on a different model family from the director where one is available, and any A-or-B comparison is judged in both orders.

### Rounds

| Round | Output | Gate |
| --- | --- | --- |
| 0. Brief | `brief.json` and the source sheet | Fact checker signs every claim |
| 1. Break the story | Five to eight beats, worked backward from the payoff frame, each linked by "but" or "therefore" | Moderator checks every beat traces to the proposition. Two "and then" links in a row fail |
| 2. Script and voice | Script written for the ear, three hook options, TTS voice rendered, word timestamps | Hook test in section 6.1 picks the hook. Runtime within target |
| 3. Scene plan | `scene_plan.json` in the template of section 5, every shot tied to its words and timestamps | Critic B runs the hard fails of section 7 on the plan |
| 4. Animatic | A cheap render with the real voice, real timing, real music, placeholder or low-detail art, and `metrics.json` | Timing editor runs the measured checks |
| 5. Director's cut room | Notes, debate, decision log, rubric score | See below |
| 6. Final render and dailies check | Final cut, rerun of every measured check and the existing sound and picture check, compared shot by shot with the animatic | Any shot that regressed goes back to round 3 |

Round 5 runs in four steps.

1. **Independent notes.** The naive viewer, both critics and the fact checker each watch the animatic alone and write notes framed as a premortem ("this film flopped, why?"). They do not see the director's reasoning. Every note cites a timestamp or a plan field and a rubric item, and is about the work. A premortem improved finding the causes of failure by 30% in the study Klein cites `[S Behavioral Scientist]`.
2. **Debate.** The moderator merges the notes. The director answers each one with accept, reject with a reason, or a counter-proposal. Each critic gets one rebuttal. Moderate disagreement works better than forced disagreement `[S Liang et al.]`.
3. **Decision.** The director decides and logs it. Shots and whole beats may be killed, not only fixed. Pixar sends most of each reel back `[S BU Today]`.
4. **Scoring.** The judge scores the revised plan with section 8.

### Stop conditions

- **Pass.** Every hard fail is clear, the rubric score meets the bar in section 8, and no fact flag is open. The moderator ends the room.
- **Cap.** Three debate rounds at most. Gains flatten by about four rounds `[S Du et al.]`.
- **Escalate, don't polish.** If the cap is hit with hard fails left, go back to round 1 or round 3 and rebreak or replan. Another polish pass on a broken plan is not allowed.
- **Suspicious agreement.** If every reviewer passes the plan in the first round with zero notes, rerun the critics with stricter instructions. Debating agents tend to be too agreeable `[S Du et al.]`.

### What the room costs

`[R]` The room is text plus one cheap animatic render. It spends no image or video generation. The owner's top metric is cost per task with quality held high, so the expensive steps (painting a missing library piece, the final render) happen only after the plan has passed.

---

## 5. The scene plan template

The director fills this in round 3. Critic B and the judge score against it. Every field is required unless marked optional. A shot with an empty required field fails.

```json
{
  "film_id": "texas-2026-12-07",
  "proposition": "One sentence. What the viewer should know or feel at the end.",
  "payoff_frame": "The single image the film builds toward.",
  "hook_question": "The question the hook opens, in one sentence.",
  "hook_answered_at_s": 41.2,
  "protagonist": {
    "cast_id": "robot-tallscan",
    "named_in_line": "s1-l1",
    "objective": "Count every slot before the shift starts.",
    "obstacle": "Racks 38 feet high and a crew moving under it."
  },
  "beats": [
    {
      "beat_id": "b1",
      "summary": "One sentence of cause.",
      "link_to_next": "BUT",
      "lines": [
        {
          "line_id": "s1-l1",
          "text": "Exact voice words, as sent to TTS.",
          "start_s": 0.0,
          "end_s": 2.9,
          "accent_word": "thirty-eight",
          "accent_word_s": 1.6,
          "claim_ids": ["c1"],
          "shots": [
            {
              "shot_id": "s1-a",
              "start_s": 0.0,
              "duration_s": 1.6,
              "framing": "close",
              "what_the_viewer_sees": "The robot's mast already rising past rack labels, tag numbers flicking by.",
              "what_it_adds_beyond_the_words": "How high 38 feet is, against a person-sized door at the bottom.",
              "action": {
                "who": "robot-tallscan",
                "verb": "rises",
                "peak_s": 1.6,
                "peak_word": "thirty-eight"
              },
              "characters": [
                {
                  "cast_id": "robot-tallscan",
                  "acts_on_words": "thirty-eight feet",
                  "verb": "rises and scans",
                  "pose_card_meaning": "working, focused",
                  "entrance": "E1",
                  "objective": "Read the top tag.",
                  "obstacle": "Height."
                }
              ],
              "props_and_labels": [
                {"id": "label-38ft", "carries_words": "thirty-eight feet", "text_on_screen": "38 FT"}
              ],
              "camera": {"move": "crane up", "motivated_by": "Following the mast to the top tag."},
              "carry_into_next_cut": "Mast motion continues upward into the next shot.",
              "transition": "cut on action",
              "sound": [
                {"type": "sfx", "what": "servo whir", "at_s": 0.2, "why": "The machine is the subject."}
              ],
              "caption_chunk": "38 feet up",
              "removed_and_why": "Optional. What the director cut from this shot and why."
            }
          ]
        }
      ]
    }
  ],
  "music": {
    "track_id": "from the rotation log",
    "bpm": 124,
    "in_at_frame": 0,
    "ending": "Real ending lands on the last frame.",
    "edits_on_downbeats": true
  },
  "ending": {
    "last_line_id": "s8-l1",
    "loops_to_frame_0": "How the last frame leads back into the first."
  },
  "length_s": 33.0
}
```

Rules on the template.

- Every voice word belongs to exactly one line, in order. No line has zero shots. No shot has zero lines.
- `action.verb` and every character `verb` come from things a body, face, machine or object does. Banned verbs are "appears", "is shown", "stands", "slides in", "is present", "idles" `[S Hooks]`.
- `what_it_adds_beyond_the_words` cannot restate the line's noun. "A robot" under "the robot" fails `[S Tompkins]`.
- `carry_into_next_cut` names a matched shape, continued motion, held anchor, eyeline or sound bridge, or says "hard cut, topic turn" on purpose `[S School of Motion, continuity editing]`.
- Every sound effect has a `why`. No `why`, no effect `[R from Chion]`.
- A character listed in a shot must name the words it acts on. A character that cannot is removed from the shot, not given a better excuse.

---

## 6. Rules by craft area

Each rule is checkable on the plan, the animatic or the final render. "Hard" means a fail blocks render or post.

### 6.1 The hook (frames 0 to 90 at 30 fps)

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| H1 | Frame 0 is a finished, meaningful image. No black frame, fade-in, logo, title card, or empty backdrop waiting for a character | Grab frame 0. Does it read in a quarter second? **Hard** | Recall starts after 0.25s in feed `[S Facebook IQ via Business Insider]` |
| H2 | Music is playing at frame 0. The first spoken word starts by 0.3s | Stem loudness, word timestamps. **Hard** | Owner rule. TikTok sound-on guidance `[S]` |
| H3 | The specific stake (who, a number, a consequence) is in words and picture by 3.0s | Mute at 3s. Can a cold viewer say what this is about? **Hard** | TikTok 3s proposition and 6s hook. Nielsen for Facebook found 47% of a campaign's value in the first 3s `[S]` |
| H4 | The hook line holds a concrete noun from the story. "Big news in Texas AI" fails | Read the line | MrBeast's guide "Stop telling people what they will be watching and start showing them" `[S]` |
| H5 | The hook opens a question the film answers, and the plan names the second it is answered | `hook_question`, `hook_answered_at_s` | Lumen for TikTok found early suspense raised watch time 16% `[S TikTok Creative Codes]` |
| H6 | No brand or logo before the payoff unless the brand is the story | Frames 0 to 90 | Recall is spent on the brand otherwise `[S]` |
| H7 | Nothing in the first 3s is off the hook. No seductive detail | Critic B names each element's job | Harp and Mayer, harm worst at the start `[S]` |
| H8 | The first visual change comes by 1.5s | Shot list | TikTok says fast early scene changes pull viewers in `[S]`. The 1.5s figure is `[R]` |

**The hook test.** The director writes three hooks. The judge reads only the first 3 seconds of script and looks at frames 0, 15, 45 and 90, then answers four yes/no questions. Any no sends the hook back.

1. What is this about, in one specific sentence?
2. Why would a Texan care, in one sentence that names a stake?
3. What question am I now waiting to have answered?
4. Would frame 0 stop a thumb with the sound off? It must show a face, a big object, a number or motion.

### 6.2 Story spine

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| S1 | Five to eight beats, each one sentence of cause | Beat list | TV writers' room beat boards `[S Script Mag]` |
| S2 | Beats link with BUT or THEREFORE. Two AND THEN links in a row fail | `link_to_next`. **Hard** | Parker and Stone `[S]` |
| S3 | The script says who gains or loses | One line names the stake | Pixar rule 16 `[S]` |
| S4 | Each sentence carries one new fact. No preview lines ("we'll explain why") | Read the script | MrBeast's guide `[S]` |
| S5 | Reveal after setup when the payoff needs context. Show the problem, then the answer | Beat order | Joss Fong at Vox `[S Open Notebook]` |
| S6 | Plain, concrete words. Abstract nouns get a concrete image | Every abstract noun has a picture in its shot | Dual coding, Harris "visual, plain, clear, and concrete" `[S]` |
| S7 | Speak to "you" where the story allows | Script | Mayer personalization, d 1.00 `[S]` |
| S8 | The key idea gets three visual metaphor candidates and a written reason for the pick. Never ship the first idea | Plan notes | Kurzgesagt, TED-Ed, Pixar rule 12 `[S]` |

### 6.3 Picture and words

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| P1 | Every voice phrase has a shot, and every shot has a phrase | Plan coverage. **Hard** | Harris two-column script, A/V script format `[S]` |
| P2 | The shot's key action peaks within 0.3s of its line's accent word | `peak_s` minus `accent_word_s`. **Hard** over 0.5s | Mayer temporal contiguity, d 1.31 `[S]`. Tolerance `[R]` |
| P3 | No line longer than about 3s goes without a visual change | Timeline | Harris "every word must pair with a motion" `[S, moderate]`. 3s is `[R]` |
| P4 | Every on-screen element names the words it carries. Unnamed elements are removed | Plan fields. **Hard** | Mayer coherence, d 0.86. Seductive details `[S]` |
| P5 | The picture shares the sentence's subject and adds one thing the words don't | `what_it_adds_beyond_the_words` | Tompkins at Poynter, the third effect `[S]` |
| P6 | One signal per key word (a push, a colour pop, a pointer or a hit), never several at once | Timeline | Mayer signaling, d 0.70, "sparing use" `[S]` |
| P7 | The sound-off test. Muted, a viewer can tell what changed and who it affects | Watch the animatic muted. **Hard** | Videomaker on narration `[S]` |
| P8 | Adjacent shots mean something together (contrast, cause or scale) that neither says alone | Critic B writes the meaning of each pair | Kuleshov, montage theory `[S]` |

### 6.4 Characters

**Pick the cast from the words, not the library.** A character is cast only when the voice names the role it plays, in the same line or an earlier one. Harris calls this "loading up the icon with motives" `[S, moderate]`. Mayer's pre-training principle (d 0.78) backs naming before acting `[S]`.

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| C1 | Every appearance lists the line it acts on, the accent word, a physical verb, an objective and an obstacle. Any empty field cuts the character from the shot | Plan fields. **Hard** | Hooks's three questions. What is it doing, what does it want, what is in its way `[S]` |
| C2 | A character appears only if it is the subject of the line or visibly reacting to the subject | Plan. **Hard** | Mayer embodiment vs image principle `[S]` |
| C3 | Scenes begin in the middle. The character is already doing something when the shot starts | Entrance is E1 unless the plan says why | Hooks "scenes begin in the middle" `[S]` |
| C4 | A pose holds until the voice gives new information about that character. No timed swaps | Pose swaps line up with accent words. **Hard** | Hooks, play an action until something changes it `[S]` |
| C5 | Each pose swap peaks on an accent word's first frame (within 2 frames at 30 fps), with 2 to 4 frames of anticipation before it | Word timestamps against swap frames | Skwigly on gesture timing. Exposure sheet practice `[S]` |
| C6 | At most one pose swap per sentence, two if the sentence turns on "but" or "instead" | Count | Hooks `[S]`. The count is `[R]` |
| C7 | Each brand has one recurring character with one fixed job, used on the beat that fits that job and nowhere else | Character card | Recurring characters scored 3.8 vs 2.7 stars for celebrity ads in System1's Super Bowl testing `[S Advertising Week]`. Dream Chase's fixed pair `[S own read]` |
| C8 | Every recurring character has a card. Its role, three words of personality, what each pose means, banned uses. Pose choices cite the card | Card exists and is cited | Model sheets `[S]` |
| C9 | A held character is never frozen. Breath 0.5 to 1.5% scale on a 2 to 4s period, a blink every 3 to 5s, no perpetual bobbing | Render | Moving holds `[S]` |
| C10 | The silhouette reads at phone size. The character fills at least 35% of frame height in its key shot | Render | `[R]` from staging principles |
| C11 | One focal motion at a time. A pose swap, a camera push peak and a text entrance never peak within 6 frames of each other | Timeline | Material choreography, "Too much animation ... is distracting" `[S]` |

**The six allowed entrances** `[S comedyforanimators.com, School of Motion, R]`

| Code | Entrance | When |
| --- | --- | --- |
| E1 | Already there, mid-action, moving hold | Default. Most shots |
| E2 | Camera reveal. The camera moves from the scene's subject to the character on the word that names it | Introducing a role ("ER doctors") |
| E3 | Cut on action. Hard cut into a close framing mid-gesture on the stressed word | Punchlines, sudden turns |
| E4 | In-world walk or lean-in from behind a foreground layer (a door, a desk, a crowd), with anticipation and an eased settle | Only when the line is literally about arriving ("regulators stepped in") |
| E5 | Pop with squash from the feet pivot, scale 0.85 to 1.04 to 1.0 | The recurring character's reaction beat |
| E6 | Mask or wipe reveal through a shape or doorway | Moving between places |

A linear slide in from off screen is not on the list. Re-entering a character who was already in the previous shot of the same scene is not allowed. The character carries across the cut.

**How cutouts act.** Our cast are painted cutouts with a handful of poses, not generated performers. Five tools give them acting.

1. **Pose swaps on stressed words** (C4, C5), with squash on the anticipation and a 2 to 6% overshoot settle.
2. **Eyeline.** A character looking at the subject tells the viewer where to look and what the character thinks of it.
3. **Hands and props as inserts.** A close coded insert of the object the character acts on (a tablet, a clipboard, a rack tag), the way Dream Chase uses the treadle and the needle.
4. **The camera reveals the reaction.** Push in to the face on the turn of the sentence, rather than moving the character.
5. **Reaction shots.** On a surprising fact, cut to the person it affects. The reaction often says more than the fact.

### 6.5 Motion and camera

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| M1 | No linear easing on any position, scale or rotation of a character, camera or text. Linear only for opacity under 6 frames and constant background drift | Code lint. **Hard** | Willenskomer "You want all motion to always ease". IBM Carbon `[S]` |
| M2 | Entrances decelerate. `cubic-bezier(0.05, 0.7, 0.1, 1)` or a spring with slight overshoot. Exits accelerate, `cubic-bezier(0.3, 0, 0.8, 0.15)`. On-screen moves use `cubic-bezier(0.2, 0, 0, 1)` | Code | Material 3 motion tokens `[S]` |
| M3 | Two-axis moves travel on an arc | Code | Material 1 "natural, concave arc" `[S]` |
| M4 | Every camera move is motivated by a reveal or by following an action. Moves start on sentence boundaries and travel toward what the voice names | Plan `motivated_by` | Motivated camera movement `[S No Film School]` |
| M5 | At most one shot in four is ambient-only motion (drift or slow zoom with nothing happening) | Classify each shot | Ken Burns on "mindless, anxious movement" `[S Poynter]`. The ratio is `[R]` |
| M6 | Every backdrop has at least three parallax layers. The camera is never fully still for more than 2s | Render | Look v2 blueprint, aerial perspective `[S]` |
| M7 | If moving something communicates nothing, fade it instead | Plan | Apple HIG motion `[S]` |

### 6.6 Cuts and rhythm

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| R1 | No static hold over 3.0s in the first 10s, and none over 4.0s after, unless the director names it as the emotional hold | Timeline | Modern film average shot length under 4s `[S Cutting]`. Thresholds `[R]` |
| R2 | Shot lengths vary. In any 10s window the longest shot is at least twice the shortest. A cut every N seconds fails | Shot list | Cutting's 1/f finding on shot sequences `[S]` |
| R3 | One planned long hold on the payoff | Plan | Dream Chase's 5s mended-robe hold `[S own read]` |
| R4 | Prefer new angles inside a scene (push, insert, reaction) over jumps to a new scene. At most one unrelated scene change per 5s, fewer than 10 per 30s | Count | Lang's lab, more camera changes within one scene raised arousal and memory, unrelated jumps hurt memory `[S]` |
| R5 | Every cut is justified by emotion first, then story, then rhythm. "Keep it moving" alone is rejected | `carry_into_next_cut` and shot reason | Murch's Rule of Six `[S]` |
| R6 | At least half of cuts carry something across (matched shape, motion, anchor, eyeline, sound) unless they are named topic turns | Plan | Match cuts, cut on action `[S School of Motion]`. The half is `[R]` |
| R7 | No single transition type over 60% of cuts. Hard cut for impact or topic turn, dissolve for time, match for equivalence | Count | School of Motion transitions `[S]`. 60% is `[R]` |
| R8 | Scene changes use J or L cuts. The next scene's sound starts a few frames early, or the last scene's carries over | Audio and picture cut frames | Split edits `[S]` |
| R9 | One re-engagement beat between 4 and 8s and one near the middle. A reversal, a number, a consequence or a reaction, landed with a structural change (a close-up, a sound drop, a scale change) | Plan | Retention curves decay first there `[S B research]`. Timing `[R]` |

### 6.7 Sound

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| A1 | Final mix at -14 LUFS integrated, plus or minus 1 LU, for films. Narrated Reels (deck, velocity, roundup, every deck_reel.py render) master to -16 LUFS, plus or minus 1 LU, measured on the finished file after encoding. True peak at or below -1 dBTP on every file | ffmpeg ebur128 on the posted file, the manifest's lufs_target. **Hard** | Instagram normalizes near -14, TikTok and Shorts play what you send `[S shortformkit, Spotify]`. AES TD1008 recommends -16 LUFS for mixed music and speech on mobile and -18 for speech `[S]`. Owner, December 17th, 2026, a velocity Reel at -14 played louder than the feed around it |
| A1b | Narrated Reels keep the music 16 to 20 LU under the voice while it speaks and at least 8 LU under the voice between lines and on the tail, read from the finished file against its stems | scripts/mix_check.py. **Hard** | Owner, December 17th, 2026, "the music is so loud... it's like over the voice" |
| A1c | Velocity Reels keep the music 22 to 26 LU under the voice while it speaks and at least 18 dB under it between lines and on the tail (scripts/deck_reel.py VELOCITY_DUCK_DB, VELOCITY_BETWEEN_DB, VELOCITY_A3_LU). The finished file is refused under 21 LU at the median, 19 LU in the worst tenth or 15 LU in the pauses | scripts/mix_check.py with the manifest's mix_style. **Hard** | Owner, December 18th, 2026, "it feels like the music is just as loud as the voice" |
| A2 | Music in from frame 0, any fade-in 6 frames at most | Stem. **Hard** | Owner rule |
| A3 | Voice sits 12 to 15 LU above the music while speaking, measured in 3s windows. Under 9 LU in any window fails | Separate stems. **Hard** under 9 | AES, Torcoli et al. 2019, 10 LU minimum and 15 LU upper limit `[S]` |
| A4 | Ducking starts 60 to 120 ms before each phrase. No release inside a gap under 700 ms | Gain curve from word timestamps | Sound On Sound, 15 to 20 ms attack and 600 to 700 ms release `[S]`, adapted |
| A5 | While the voice speaks, at most three sources play (voice, music, one effect) | Mix. **Hard** | Murch "Law of Two-and-a-Half" `[S]` |
| A6 | 4 to 8 designed effects per 45s, 3 big hits at most, never more than one effect per 2s over 10s | Effect list | Chion, Mickey-Mousing reads cheap when overused `[S]` |
| A7 | Every effect lands within 1 frame of its visual event and has a written reason tied to meaning | Effect list. **Hard** outside 2 frames | Chion "synchresis" `[S]`. Tolerance `[R]` |
| A8 | Music edits land on downbeats. At 30 fps and 120 BPM a beat is 15 frames and a bar 60 | Edit list | PremiumBeat `[S]` |
| A9 | The last 2s hold the track's real ending, never a fade of a sustained section | Envelope. **Hard** | PremiumBeat on capping tracks `[S]` |
| A10 | Scene changes and big reveals fall on beats, at least 70% of them | Timeline | `[R]` from PremiumBeat |
| A11 | Voice pace 160 to 185 words a minute. A long pause before the payoff line | Word timestamps | BBC R&D, 175 wpm rated about right `[S]` |
| A12 | One capitalized emphasis word per sentence in the TTS script at most. Style prompts stay short | Script | Google Gemini TTS docs, extra prompt text makes the voice drift `[S]` |
| A13 | Fresh track every film, no two films back to back on one track | Rotation log | Owner rule |

### 6.8 Captions and on-screen text

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| T1 | Captions match the voice word for word, run from the first word to the last, and appear within 2 frames of the first word | Alignment. **Hard** | Netflix timed text guide, FCC caption quality `[S]` |
| T2 | At most 20 characters a second, 2 lines, about 20 characters a line at 64 px, at least 0.5s per chunk | Caption file. **Hard** | Netflix `[S]`, adapted `[R]` |
| T3 | No line break splits a name, a number and its unit, or an article and its noun | Caption file | Netflix English guide `[S]` |
| T4 | All text inside x 120 to 900, y 240 to 1248 on a 1080x1920 frame. Captions bottom edge at or above y 1240 | Render. **Hard** | Meta Reels safe zone, bottom 35% `[S]`. TikTok margins third-party `[S, moderate]`. Composite `[R]` |
| T5 | Text at least 48 px. Captions 60 to 72 px. Key numbers 90 px or more. Contrast at least 4.5 to 1 | Render. **Hard** | WCAG G18 `[S]`. Sizes `[R]` |
| T6 | Captions stay quiet. On-screen labels are 1 to 4 words placed next to the thing they name. No text graphic over 6 words that repeats the voice | Render | Mayer redundancy. Yue, Bjork and Bjork 2013 `[S]` |
| T7 | A character holds still while new text appears | Timeline | Motion hierarchy `[S]` |

Why captions at all. Captions raised average view time 12% in Facebook's tests `[S Business Insider]`. Discovery Digital Networks saw 7.32% more views `[S nexttv]`. The often quoted "69% watch muted in public" figure could not be verified from its original survey, so it is not used as a reason here.

### 6.9 Ending and length

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| L1 | The last line is the payoff. Cut on it. No outro card, no "follow for more", no fade to black | Last 2s. **Hard** | MrBeast "Don't ever signal the end" `[S]`. Owner rule against "follow for" lines |
| L2 | The last frame connects to frame 0 (same object, same character, same framing, or a line that leads into the first) | Frames | Loop replays `[S B research, moderate]` |
| L3 | Default length 20 to 35s while the 3s hold is under 70%. 45 to 60s only for stories with a new fact every 4 to 5s, and only once the 3s hold reaches 70% | Runtime | Buffer, Kuaishou and WeChat data, LinkedIn 7 to 15s completion `[S]`. Thresholds `[R]` |
| L4 | LinkedIn and X cuts state the main point inside 5s | Platform cuts | LinkedIn video guidance `[S]` |

---

## 7. The slideshow detector

Critic B runs this on the plan in round 3, the animatic in round 5 and the final render in round 6. Items 1, 2, 4 and 9 are hard fails `[R]`.

| # | Sign of a slideshow | How to measure | Fix | Basis |
| --- | --- | --- | --- | --- |
| 1 | Visuals picked for the topic, not for the words over them | Does each shot name its words, and land within 0.5s of them? | Show what the sentence says, at that moment | Mayer, write to video `[S]` |
| 2 | A character on screen doing nothing the words describe | Any character whose only action is entering, sliding or idling | Give it the sentence's action, have it look at the subject, or cut it | Seductive details, Hooks `[S]` |
| 3 | Ambient motion only | More than 1 shot in 4 has only drift or zoom | Make the subject act inside the frame | Ken Burns `[S]` |
| 4 | Frozen shots | Cutting's motion index (1 minus the median correlation of frames two apart) near zero for over 1s | Rebuild with live motion, or name the hold | Cutting `[S]` |
| 5 | Every cut is a reset | Over half of cuts carry nothing and are not named topic turns | Match cut, cut on action, held anchor | School of Motion `[S]` |
| 6 | One transition everywhere | One type over 60% of cuts | Choose the transition by the relationship between shots | School of Motion `[S]` |
| 7 | Sound restarts with every scene | No J or L cuts at scene changes | Lead or carry the sound | Split edits `[S]` |
| 8 | No geography | No defined space, screen direction flips | Establish the space once, keep direction | Continuity editing, 180-degree rule `[S]` |
| 9 | Scenes are cards, not causes | Most beat links read "and then" | Rebreak the story | Tufte, Parker and Stone `[S]` |
| 10 | Text is the only thing changing | Caption words vs everything else that moves | Let pictures carry meaning, labels short | Mayer redundancy `[S]` |
| 11 | Uniform shot length | Low spread of shot lengths | Cut to the voice and the music | Murch, Eisenstein `[S]` |
| 12 | Neighbouring shots mean nothing together | The critic cannot state what a pair implies | Pair for contrast, cause or scale | Kuleshov `[S]` |
| 13 | Decoration competes with reading | Things move while text must be read | Fewer simultaneous changes | Motion design practice `[S]` |

---

## 8. The scoring rubric

The judge scores twice. Once on the scene plan and animatic (gate to final render), once on the final cut (gate to posting). Every item is yes or no, and every no cites a timestamp or plan field. Breaking a rubric into yes/no checklist items raised agreement between AI and human raters from 46.4% to 52.2% `[S Lin et al.]`. Notes backed by quoted evidence made judges more accurate (76% vs 54%) `[S Khan et al.]`.

### Hard fails

Any one blocks. H1, H2, H3, S2, P1, P2, P4, P7, C1, C2, C4, M1, A1, A2, A3, A5, A7, A9, T1, T2, T4, T5, L1, detector items 1, 2, 4 and 9, and any open fact flag.

### Scored items (100 points)

| Area | Points | Items, each yes or no |
| --- | --- | --- |
| Hook | 20 | Passes all four hook-test questions (8). Concrete noun in the hook line (3). Question answered at the named second (3). First visual change by 1.5s (3). Nothing off-hook in the first 3s (3) |
| Story | 15 | Every link BUT or THEREFORE (5). Stake line present (3). One new fact per sentence (3). Key idea chose among three metaphors (4) |
| Picture and words | 20 | Every shot adds something beyond its words (6). No line over 3s without a change (4). One signal per key word (3). Adjacent pairs carry meaning (4). Sound-off test passes with ease, not barely (3) |
| Characters | 15 | Every appearance has verb, objective and obstacle that make sense together (5). Entrances from E1 to E6 and fit their use (3). Recurring character used only for its job (3). Moving holds, one focal motion at a time (4) |
| Cuts and motion | 15 | Shot lengths vary, with one named payoff hold (4). At least half of cuts carry something (4). At most 1 in 4 shots ambient-only (4). J or L cuts at scene changes (3) |
| Sound | 10 | Effects 4 to 8 per 45s, each with a reason (4). Music edits on downbeats and a real ending (3). Voice pace 160 to 185 wpm with a pause before the payoff (3) |
| Ending | 5 | Loops to frame 0 (3). Length within L3 (2) |

**Bar to render and to post.** Zero hard fails and 85 points or more. `[R]` Start at 85 and raise it once the owner's ratings of past films show where good begins.


---
