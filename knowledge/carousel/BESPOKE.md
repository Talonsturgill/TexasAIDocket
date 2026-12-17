# BESPOKE, one artist per slide (owner, 2026-11-14)

**The owner, verbatim:** *"I want every single slide to really be like custom. I don't want this in just
some kind of template. I want like bespoke artwork on every single slide, because that's where we can
separate ourselves from everyone else. Everyone else is just going to use some stupid template. We can
have an agent, you know, create masterful artwork on every single slide separately, so that sure, they
say they follow the same flow like for a post, but you can tell that it's custom artwork."*

This page is the whole art doctrine for a run dated on or after `config/carousel/bespoke.json`
`bespoke_from`. Where an older rule in `daily_routine.md`, `ILLUSTRATION_SYSTEM.md`, CLAUDE.md or an
agent file asks for one world, one light, one rig, one layout menu or one fixed type position on every
frame, this page wins for that run. LOOK V2 (CLAUDE.md) still sets the colour, and every integrity rule
still stands.

## What went wrong (measured 2026-11-14, runs Oct 23 to Nov 14)

- **Twenty of twenty decks** ran to the round cap and shipped under the 8.0 bar (6.83 to 7.46).
  `artwork_craft` sat at 6.2 to 6.8 against a floor of 8.5, which stood down every day.
- **Every slide was the same slide.** Kicker top left, a Fraunces headline pinned at y 150, a 35 word
  dek, the art in the bottom half under a dark band, the footer. The type owned the top 40 to 50
  percent of every frame, so the art could only vary underneath it.
- **One author.** The main session wrote all nine slides in one context from one chassis, through the
  same twelve call recipe (`CH.boot`, `CH.stage`, sky, ground, rig, weather, stage, snapshot, develop,
  dress, finish). Nobody conceived a slide on its own.
- **Coherence was enforced at the pixel, not the story.** One world (`TXT.sky` threw on any other), one
  light, one grade, a value track capped at 14.9 L* per step, and a rubric whose 10 was "any frame is
  unmistakably from this deck". The cheapest way to pass was to make nine near copies.
- **One motif per deck.** The data-in-art floor turned into rows of the deck's hero object at nine
  counts.

The September 16 owner note that started the chassis asked for the same thing as today: *"I want each
page to really seem like custom artwork, not just like somebody went and like threw some text boxes on
a page."* The chassis answered "flow together" and lost "custom". This page restores the balance.

## The split: what the deck shares, what each slide owns

**The deck shares its SPINE, and only its spine:**

- the tone, its palette and its grade (`TXDECK.declare({ look: "v2", tone, bespoke: true, grade })`,
  `TXDECK.finish` last on every canvas)
- the type faces (Fraunces for the hook, Manrope for the dek, JetBrains Mono for furniture), the
  counter, the site line and the claim ids, at their furniture sizes
- the accent's one meaning, written to `out/<date>/accent.json` as `meaning` and copied WORD FOR WORD into
  every brief. One meaning: never two joined by "or" (no. 90 declared "a figure measured or printed for
  Horizon itself, or the route of the work it is named for", the artists drew both, and every judge in
  rounds 2 and 3 charged lime with two meanings). Check it when you write it with
  `python3 scripts/carousel/accent_spine.py --run out/<date>`. `panel_ready` refuses a round on it for
  runs after 2026-11-29 (weekly pass of that date)
- the story's order and the visual argument's through line, written in `storyboard.md`
- any models the chassis builds for the story, which a slide may use or leave

**Each slide owns everything else:**

- **its world.** Studio sweep, a lit interior, an outdoor world at any hour, a material relief, a map
  relief, a cutaway, a macro, an exploded diagram, a type built as an object. `TXT.sky(R, world)` takes
  the frame's own world on a bespoke deck.
- **its light.** `TXT.deckRig(R, spec, { light: { az, el } })` turns the key for this picture.
- **its camera.** Lens, height, distance, crop. A worm's eye, an aerial, a 30 cm macro, an orthographic
  plan.
- **Except on a material relief, which owns neither.** `TXBENCH.relief` draws plan view only and, on any
  deck, takes the chassis key and throws `TXBENCH light differs from the chassis` on any other
  (`assets/js/txbench.js`, at `TXDECK.deck()`). Choose a relief only for a thing that reads in plan
  under the chassis key. When the picture needs a raked three quarter view or a lower, warmer key, build
  it in `txthree` (an `OrthographicCamera` keeps a measured count parallel). Nos. 79 and 81 planned
  reliefs, the critics asked for a raked oblique or another key, and the frames couldn't move. No. 80's
  round 3 top ranked defect was a flat orthographic relief elevation whose fix was a three quarter
  camera. (queue `relief-bench-locks-camera-and-key`. A key override for a bespoke deck is a
  `txbench.js` proposal, UPGRADE_BACKLOG 2026-11-18.)
- **its composition and its type.** The slide decides where the headline sits, how big, in how many
  lines, and how the art makes quiet for it: top, bottom, a column beside the subject, inside the sky,
  across a wall. Seat it with `TXLOOK.typeSeat` (or `CH.seat`), which follows the type wherever it is.
  Never a plate. Every factual sentence of the copy stays word for word. A dek sentence that only
  describes the picture ("drawn to illustrate", "one wafer stands for $1 million") is the artist's to
  rewrite so it describes the picture actually drawn, with no new number, date, name or claim.
  **The generic "drawn to illustrate" is printed ONCE A DECK** (weekly pass 2026-11-26), on the frame
  whose picture most needs it or in the caption, never on every dek. A frame whose drawing encodes a
  figure (a share, a count, a scale) says what the drawing stands for in its own words instead ("each
  plate is one scan"). This sentence used to say the phrase was "kept" in every rewrite, so nine artists
  in parallel each kept one: it closed eight of nine deks on no. 85 and five on no. 87, and every judge
  who named it docked voice for "a machine covering itself". `panel_ready.py` refuses a round from
  2026-11-27 while copy.json prints the phrase on more than one frame. `copy.json` is updated from the slide's own HTML after the art, as it is
  today.
- **its medium.** Any bench in the ARSENAL. Two adjacent slides should rarely share one.

## How the work is done

1. **The showrunner plans, it does not draw.** After the copy chamber, it writes one SLIDE BRIEF per
   frame into `runs/carousel/<date>/briefs/slide-NN.md`: the beat (what this slide must make a reader
   feel and know), the exact copy from `copy.json`, the figures from `figures.json` the art must carry,
   the claim ids, the spine (chassis path, tone, accent meaning), the neighbours' beats, and what the
   last four decks already did. It writes the spine chassis with `bespoke: true` and the shared models.
2. **Nine slide artists, in parallel.** One `carousel-slide-artist` per frame, all spawned in one
   message. Each reads only its brief, this page, CLAUDE.md LOOK V2 and the ARSENAL's engine, kit and library
   sections, each once. Each pitches three
   different concepts to itself, picks the strongest, builds `slides/slide-NN.html`, renders and checks it
   with `python3 scripts/carousel/artist_look.py --slides-dir <slides> --render-dir <render> --nn NN`,
   which renders through `scripts/carousel/render_one.py`, never
   `render.py --only NN` straight into the shared render folder (weekly pass 2026-12-08: nos. 80, 82, 89
   and 98 lost or kept stale report entries when artists rendered at once; render_one renders privately
   and merges one entry under a lock), runs qa and value_register, and writes one image with the frame
   at 1080 px beside its 432 px copy. The artist reads that one image once per render (Dec 16 the
   cover's artist opened its own render 32 times), judges it against THE SLIDE BAR below, and
   reworks it. **A qa "text struck by a drawn rule" refusal costs one fix, never a render spent on the
   light:** seat the struck block (`CH.seat` on that element) or move the edge out of its glyph band, the
   two repairs that cleared no. 98's 20 such refusals after nos. 94 and 97 spent renders on them, before
   rendering again. It
   iterates until it scores itself 8.5 or better or it has spent its six renders, and hands back the
   slide, its concept in one sentence, its self score and its weakest point, in at most 700 characters
   (anything longer goes in `out/<date>/work/notes-NN.md`).
3. **One review round, one critic, one repair queue (2026-12-17, cost).** Render the deck into
   `out/<date>/render`, then spawn, in ONE message, ONE `carousel-slide-critic` for all nine frames
   (round 1) and the ONE `carousel-flow-critic`, both on the same renders. The critic scores every
   frame cold against THE SLIDE BAR and writes `out/<date>/critiques/r1-slide-NN.json` per frame; the
   flow critic writes `out/<date>/critiques/flow.json` with its `craft.weakest_frames`. Their findings
   make ONE repair queue: a frame is queued when its critique is under 8.0 OR the flow critic names it,
   and each queued frame gets ONE fresh artist that reads every finding about it (its critique file and
   the flow file) and fixes them in one pass. Spawn all the queued frames' artists in one message.
   Then ONE critic re-scores only the frames that changed (round 2), handed each frame's earlier
   critique path, and checks whether those fixes landed before it names anything new, so the bar holds
   still between rounds. A frame still under 8.0 is rebuilt from a different concept by one fresh
   artist, once, and one critic re-scores the rebuilt frames (round 3). After that the frame ships at
   its score and the panel decides. Never paste fixes into a message: each artist reads them from the
   files. A gate failure on a frame (qa, value_register, distinct_check) rides the same queue: the
   frame's artist for that round fixes it with the rest, and no artist is spawned for one gate alone
   while a round is open.
   **There is no other repair loop.** On December 17th the deck ran five: the critics', the flow
   critic's, an art director's three-frame review run four times on one frame, the panel's and a gate
   repair, each spawning its own artists and its own recheck critics, 44 artists and 48 critics in all
   (measured). Every finding now waits for its round and is fixed by that round's one artist per
   frame. A bespoke run spawns no `carousel-art-director` at all (NON-NEG 11), and
   `scripts/shared/spawn_budget.py` holds the run to the counts in NON-NEG 11.
   **Every rework and rebuild is a fresh `carousel-slide-artist`, never the first artist resumed by
   SendMessage (2026-12-17, cost).** On December 16th, 20 artist reworks and 5 art director reviews
   were resumes that came back 5.5 to 20 minutes after the agent's last turn. The prompt cache lasts 5
   minutes, so each resume wrote the agent's whole 90,000 to 340,000 token context again, 5.0 million
   tokens in all and about $25 of the night's $165 (measured). A fresh artist starts near 40,000 tokens.
   Its spawn prompt names, as paths and nothing pasted: the round (`rework` or `rebuild`), the brief
   `runs/carousel/<date>/briefs/slide-NN.md`, the concepts `runs/carousel/<date>/briefs/slide-NN.concepts.md`,
   the slide `out/<date>/slides/slide-NN.html`, the first artist's notes `out/<date>/work/notes-NN.md`,
   every finding file that names this frame (its critique, `flow.json`, the panel's work order), and the
   render dir `out/<date>/work/render-NN`. A rebuild also names which concept to
   build.
4. **The deck pass.** The flow critic ran with round 1 (step 3) and reads the contact sheet for the
   story's order and the spine, never for sameness. It runs once; never start a second whole-deck flow
   pass. `distinct_check.py` proves the frames differ. The panel scores as before, and after a panel
   round the frames its work order names go through the same queue: one fresh artist per named frame,
   spawned together, then ONE critic re-scores all of them.
5. **A repair rewrites the brief (weekly pass 2026-11-22).** A brief is the frame's plan of record for
   every critic after it. When a panel repair changes a frame's headline or dek, rewrite that brief's
   `headline (verbatim)` and `dek (verbatim)` lines from `copy.json`, and its planned picture and type
   seat from the repair note, before any critic reads it. `panel_ready.py` refuses a round while a brief's
   copy lines differ from `copy.json`, because no. 78's critics scored repaired frames down for copy a
   hard fail had removed on purpose, and nos. 83 and 84 shipped briefs describing pre-repair frames.

## THE SLIDE BAR, which the artist and the critic both apply

At 432 px with the type covered, and then at full size with it:

1. **Could only have been made for this sentence.** Swap in another slide's headline: does the picture
   stop making sense? If not, it is decoration.
2. **One idea a stranger gets in a second.** One subject, one figure, one turn of the story.
3. **Composed, not placed.** The type and the art were designed together. The art makes the quiet the
   type sits in, and the type's position is the one this picture wanted.
4. **Crafted to the edges.** Real materials, a light the shadows agree with, contact where things touch,
   detail where the eye lands, no primitive left as a primitive, no grey middle, LOOK V2's colour.
5. **Unlike its neighbours.** Different world, camera, scale or medium from the slide before and after,
   while the tone and the type say it is the same post.
6. **Honest.** Every count and length drawn is read from `figures.json` in the slide's own code, and
   anything illustrative is labelled so in the dek.

10 is the opening spread of a magazine feature commissioned for this exact story. 8 is strong with one
soft spot. 6 is competent and could have run on another story. 4 is a template.

## The gates on a bespoke run

- `distinct_check.py` replaces sameness gates with a difference gate: no two frames too alike as images,
  type placed in at least four distinct places across nine frames, no more than two frames with the type
  in the same spot in a row.
- `deck_chassis.py` keeps one chassis, one declare and `TXDECK.finish` on every frame. Those are the
  spine.
- `value_register.py --look v2`, `print_ban.py`, `figure_bearing.py`, every integrity gate: unchanged.
- **Stood down on a bespoke run:** the one world rule, the one light rule, `deck_coherence.py`'s value
  strobe cap (the turn between two worlds is the point), `layout_check.py`'s archetype rotation, the
  fixed `.hook` position, the twelve call recipe and the "unmistakably from this deck" reading of
  `deck_coherence` in the rubric, which on a bespoke deck asks whether the nine read as one post by the
  spine and the story.
- **The three-frame art review is bound from the slide critics, never assembled by hand** (runs dated
  after 2026-11-18, weekly machine pass of that date, queue `art-preflight-has-no-bespoke-route`, nos.
  78, 80 and 81). Phase 12 renders the deck into `out/<date>/render` and gives each critic its PNG.
  Each critic writes its critique to `out/<date>/critiques/r<round>-slide-NN.json` with
  `"render_sha256"` added: the digest of the exact PNG it read (2026-12-17, so the showrunner never
  pastes nine critiques into its own context and then again into a file). Build
  `out/<date>/slide_critics.json` (a list, rounds in order, so a frame's newest critique comes last)
  from those files, never by hand:
  `python3 -c "import json,glob,sys; d=sys.argv[1]; json.dump([json.load(open(p)) for p in sorted(glob.glob(d+'/critiques/r*-slide-*.json'))], open(d+'/slide_critics.json','w'), indent=1)" out/<date>`.
  Then run
  `python3 scripts/carousel/art_preflight.py --date <date> --write --critics out/<date>/slide_critics.json`.
  Frame 1, `art_plan.json`'s hardest frame and the close bind when their critic said `ship` at or above
  `bespoke.json` `critic_ship`, scored all six points and read this exact render. A repaired frame
  needs its re-scoring critic's hand-back for the new render, appended to the same file. A source
  edit that leaves the render byte-identical keeps the verdict. A frame shipped under the bar after its
  rebuild round doesn't bind, so it falls to `carousel-art-director` as before. `needs_review` in
  `art_preflight.json` names what is still unbound. After merging an art director's fresh entries from
  its return file, run `python3 scripts/carousel/art_preflight.py --date <date> --settle`, which recomputes the list
  from the record's own bindings and changes no review. From runs after 2026-11-29 the check fails a list
  that disagrees with them (no. 90 shipped `[1, 9]` beside a review bound to all three, and two scorers
  read it as frames left unreviewed).

## What the worked example measured (2026-11-14)

- Difference: round one adjacent mean 0.377 with the type in 4 places and runs of 3. After one rework,
  adjacent mean 0.302, max pair 0.643, the type in 6 places and a longest same-place run of 1. The last fourteen
  shipped decks measured 0.452 to 0.567 with the type in 1 or 2 places.
- Craft: artists scored themselves 7.3 to 8.3; cold critics scored the same frames 4.8 to 7.6 in round
  one and 5.8 to 7.2 after one rework. Self scores run about 1.5 points high, so the critic stage is
  load bearing. Two of nine frames changed critic score by more than a point in the wrong direction,
  because round two's critic did not see round one's critique, which is why later critics now do.
- What held the craft score down was the engine, not the process: capsule figures, flat discs, plain
  cylinders and pastel gradients where the critic asked for real silicon, glass and machined parts.
  More rounds of the same kit give little. The next lift is the model and material library.

## The worked example

`examples/bespoke-proof/2026-11-14/`: the Nov 14 story, copy and figures, built by nine slide artists
on the spine `assets/js/deck/2026-11-14-waferbench-bespoke.js`, beside the shipped deck and the look v2
proof. Copy the method, never the pictures.
