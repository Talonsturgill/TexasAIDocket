Moved verbatim from CLAUDE.md on 2026-12-11; CLAUDE.md keeps the binding rules and points here.

## Physical render routes, effective October 17th, 2026

Read `prompts/carousel_studio.md`. It replaces the single hero object and GPU-only quotas in
older instructions. A coherent deck can carry a measured scale or a changing motif through
bespoke material reliefs (`txbench.js`), spatial scenes (`txthree.js`) or a deliberate mix.
Judge what the image explains at feed size. A physical relief needs measured height, distinct
materials and cast shadows; a flat drawing or a fallback never qualifies. Retain the existing
fact, numeral, source, layout, contrast and final-panel gates. The hardest planned frame is in
the audition, and a changed frame receives a new visual review. Unchanged reviews retain their
exact source, image and shared-asset hashes.


Source repo for the Texas AI Docket: a public, fact-checked record of AI decisions in Texas,
the website that publishes it, the daily routine that maintains both, the Texas Grid Watch, and
the in-browser ask engine.

## BESPOKE: ONE ARTIST PER SLIDE (AUTHORITATIVE from `config/carousel/bespoke.json` `bespoke_from`, owner, 2026-11-14)

**The owner, verbatim:** *"I want every single slide to really be like custom. I don't want this in just
some kind of template. I want like bespoke artwork on every single slide ... We can have an agent, you
know, create masterful artwork on every single slide separately, so that sure, they say they follow the
same flow like for a post, but you can tell that it's custom artwork."*

For a run dated on or after `bespoke_from` (null until the owner sets it), `knowledge/carousel/BESPOKE.md`
is the art doctrine and wins over THE ARTWORK IS RENDERED, THE STAGE, THE WORLD and every rule that asks
for one world, one light, one rig, an archetype rotation or a fixed headline position. The deck shares a
SPINE (LOOK V2 tone, palette and grade, the type faces, counter, site line, the accent's meaning). Each
slide is conceived, built, rendered and reworked by its own `carousel-slide-artist`, nine in parallel, and
scored by its own `carousel-slide-critic`. `scripts/carousel/distinct_check.py` proves the frames differ.
The daily routine's BESPOKE MODE section has the phase changes. The worked example is
`examples/bespoke-proof/2026-11-14/`.

## LOOK V2: VIVID, LIT, ROUND (AUTHORITATIVE, owner, 2026-11-14)

**The owner, verbatim:** *"make it 10x better, the artwork on the carousels is nowhere near the
quality it needs to be."* The same week, on the films: *"very 2D ... every corner is very sharp ...
faded colors. I want more pungent ... think about how Apple MacBook they do it."*

**What the dark stage did.** THE STAGE below cured "faded" by measuring lightness only, so every
deck went to a staged near black world. The shipped Nov 14 deck measured a median L* of 5.6, 0.62
of its pixels near black and a median chroma of 2.2: one small object in a black room under a black
type band. TikTok viewers gave Texas decks 2.85 to 3.03 seconds against 17.65 for the sibling's.
"Faded" was never mid tones. It was mid tones with no colour: the October 4th deck holds 0.62 of its
pixels at L* 30 to 70 with chroma under 18.

**For every run dated on or after `config/carousel/look.json` `v2_from`, this section wins over THE
STAGE and over any instruction to stage a deck dark:**

- **One tone per deck.** The chassis calls `TXDECK.declare({ ..., look: "v2", tone })`, with tone one
  of `wonder`, `explainer`, `win`, `watch`, `people`, and `grade: TXLOOK.grade(tone)`. The tone is how
  the story should leave a reader. Rotate it; at most two `watch` decks in any seven. Pick the
  matching world `TXT.V2_WORLD[tone]` (`v2wonder`, `v2explainer`, `v2win`, `v2watch`, `v2people`).
- **Colour, never black.** Shadows lean to the tone's violet or navy, never black. No `TXT.stage`, no
  dark room, no black type band. Seat type with `TXLOOK.typeWash` and the footer with
  `TXLOOK.footWash`, both in the tone's own deep hue.
- **The studio.** An object frame stands in `TXT.studio(R, { tone })`: a seamless sweep in the tone's
  colours under a big soft key, a cool rim behind and a coloured environment, so metal and glass
  reflect colour. It counts as the frame's room for `print_ban`. A relief frame starts from
  `TXLOOK.sky2d`, takes `TXLOOK.reliefLight()` and gives its materials saturated tone albedos, warm
  ground under the cool sky, the accent on the one thing that matters.
- **Round and lit.** `TXT.roundedBox` edges, soft contact shadows, the subject filling at least half
  the frame. Labels are accent pills (`TXLOOK.css`), never a mono caption on black.
- **Measured.** `value_register.py` judges a v2 run on colour: grey mid tones (L* 30 to 70, chroma
  under 18) at most 0.30 of a probe frame and 0.20 of the deck mean, vivid pixels (chroma 30 or more)
  at least 0.20 of a probe frame and 0.30 of the deck mean, near black at most 0.25 of any frame and
  0.12 of the deck mean. The light deck cap is unchanged.
- **The worked example** is `examples/look-v2-proof/2026-11-14/`: the shipped Nov 14 story and figures
  rebuilt on look v2, explainer tone, with its chassis `assets/js/deck/2026-11-14-waferbench-v2.js`.
  Deck median L* 49.7, median chroma 26.9, vivid 0.54, near black 0.04. Copy its approach, never its
  subject.

Everything else in THE ARTWORK IS RENDERED stands: rendered frames, no print screen, six of nine on
a physical bench, one light, one grade, computed figures.

## THE ARTWORK IS RENDERED. THE PRINT SCREEN IS DELETED. (AUTHORITATIVE, owner, 2026-09-23)

**The owner, verbatim:** *"delete that fallback bullshit look, make it impossible for me to have to
tell u this again."* And: *"a few days ago we made a bunch of updates to the automation so that it
would stop just trying to use like that faded look with the stupid shapes because it looked bad.
And so it would start actually creating like its own artwork for each run. But it's not doing
that. It's reverted back to the same old bullshit artwork on these last runs."* And: *"we have a
sister company called Alaska AI that does this right."*

**The faded look was `assets/js/txink.js`**, a print screen that pushed every frame through a
halftone, line, hatch or stipple texture. It printed 9 of 9 frames on September 14th to 16th, 0 of
9 on the 17th and 18th after the owner's fixes, and 9 of 9 again on the 19th, 20th, 21st and 23rd.
**It came back because the routine ORDERED it**: `prompts/daily_routine.md` said every frame is
"printed in paper and ink" and pointed every director at an example deck built on the print as
"what a 7 looks like", and the treatment director's own pitch schema had a `"screen"` field. The
September 20th fixes added two correct gates and neither asked whether a frame was printed.

**What is now true, and what enforces it:**

- `assets/js/txink.js` and `examples/editorial-deck/` are **deleted**.
- `scripts/carousel/print_ban.py` **fails the build** in CI on every push if the module, a file
  defining it, or its vocabulary returns to `assets/js/`, and fails a run whose slides or chassis
  print, or whose frames are not rendered. It is registered in `shipped_check`, run on the probe
  frame by the routine, and wired into `guards.yml`.
- **Every frame is rendered.** Choose spatial scenes through `assets/js/txthree.js` or material
  reliefs through `assets/js/txbench.js`, with one visual argument, material vocabulary and light.
  **At least six of nine frames use a physical bench.**
  Finish with the `txpost.js` grade, never a screen. Text stays DOM.
- The routine, `ILLUSTRATION_SYSTEM.md`, `TECHNIQUE_LIBRARY.md`, `SLIDE_DOSSIER_SPEC.md`, the
  scoring rubric and all three art agents say this, and none of them says print any more.

**AND EVERY RENDERED FRAME STANDS IN A WORLD (owner, 2026-09-24).** *"the artwork hasnt hit the
mark yet ever, and it needs to be a SHOWSTOPPER every single slide should literally look world
reknowned."* Carousel no. 32 was rendered as ordered and every frame was still an object in a void,
because the engine gave a frame a flat background colour, hard shadows (`PCFSoftShadowMap` ignores
`shadow.radius`) and a second filmic curve in the grade. `assets/js/txthree.js` now carries the
world: `TXT.sky` (a real sky, IBL rendered from it, haze in its horizon hue), `TXT.ground` surfaces,
`TXT.scatter`, `TXT.contact`, `TXT.weather`, `TXT.roundedBox`, contact-hardening sun shadows (PCSS, which
replaced VSM on 2026-10-03 because VSM bled light), a worn ground and one tone curve.
`examples/world-proof/compare.webp` is no. 32's own model and camera before and after.
`print_ban.py` counts frames with `TXT.sky`, a built interior or a measured material relief, five of nine. A spatial
render must stand in its world or a room built by `TXT.interior`. THE SHOWSTOPPER TEST in
`ILLUSTRATION_SYSTEM.md` is the artwork 10. It is a target the critics hold every frame to, not a
cap. The upgrade prepared on 2026-10-04 asks for a BOLD frame rather than a photograph of a place.

**AND EVERY DECK IS BOLD, THE WAY THE SIBLING'S IS (owner, 2026-10-04).** *"the alaska artwork, i
still like it way more than the texas one ... the Alaska one, when I look at it, it just kind of
like wows me ... It's more like bold. The Texas one, it's okay, but it's just more like faded
colors and stuff."* Measured over ten Texas decks against twelve of the sibling's: 0.418 of a
Texas frame sat in the mid tones (L* 30 to 70) against 0.131, and 0.188 was near black against
0.610. The colour was never the difference. The world above had ordered "a photograph of a place
at a time of day ... haze in the distance", every daylight world fogged the ground toward a bright
horizon, and chassis lifted the art with pale washes to seat dark type. brand.yaml has said since
August that the default register is dark. So:

- (Runs before look.json `v2_from` only; LOOK V2 above supersedes this list.) `TXT.worlds.lastLight`, the default, and `floodlit` are STAGED worlds. `TXT.stage(R, subject)`
  lights the subject in a pool on the ground and fogs the world behind it into the dark sky.
- One subject fills a third to two thirds of the frame. The type is light, on the dark field. A
  wash may only darken. A room is dark around one source.
- `scripts/carousel/value_register.py` measures it on the probe frame and on all nine, and
  `shipped_check` holds every deck after October 7th to it in CI. It also counts the light deck
  cap at the probe, which no. 42 found at ship and paid 44 minutes for.
- `examples/bold-proof/` is three shipped decks re-rendered through the staged engine beside what
  they shipped. `ILLUSTRATION_SYSTEM.md`, THE STAGE, is the account.

**The cure for a faded frame is the light, never the grade.** Do not answer this by darkening a
grade, adding a vignette or lowering exposure over a mid tone frame. That makes a muddier mid tone
frame, and no. 42 already tried it at ship.

**Three compositions are reviewed before the other six are built.** Starting with daily runs
after October 7th, `art_preflight.py` binds a visual review of the cover, a middle evidence frame
and the close to the current source, chassis and rendered images. `panel_ready` checks that
review before scoring. Its shipping export binds the compressed delivery to those reviewed PNGs
at the existing image quality floor, and `shipped_check` checks the delivered hashes. The reviewer
still judges the images; the tone check supplies no artwork score. Read the rendered study in
`examples/art-direction-proof/` before pitching a treatment.

**THE SCORE IS ON THE SIBLING'S SCALE (owner, 2026-09-24).** *"Alaska just passes the ship gate
every day. That's the difference."* Measured the same evening: the sibling's shipped 8.67 deck
scored 6.01 on this repo's old panel scale, and no Texas deck under that panel ever scored above
7.58 against an 8.0 bar. On the owner's instruction (*"Yes, recalibrate Texas scoring to
Alaska's, go ahead"*) `config/carousel/scoring_rubric.yaml` now carries the sibling's scale
sentence ("most good work is 7 to 8"), 10/7/4 descriptors per criterion and the sibling's gate: the
bar steps down by round and the finished deck ships at the round cap with the shortfall named.
There is no hold and no floor. The three judges, every hard fail and "do not round up" stay. The
rubric's header carries the cross-score. It is not a licence to ship weak work: on the sibling's
own scale the held deck of that day scored 6.70, and the gates and the kit carry that half.

**Never reintroduce a screen, at any path, under any name.** Not a halftone, not a line screen,
not a hatch or stipple over the frame, not "a print register", not "paper and ink". If a future
session thinks the look needs texture, the answer is the grade on a render. **A fix that does not
measure the defect does not hold**, and this is the second time that has been true here.
