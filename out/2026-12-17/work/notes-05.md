# Frame 5 notes, THE LAST TWO WEEKS (artist, first draft)

## Concept (concepts file: out/2026-12-17/briefs/slide-05.concepts.md, pick 1)
The striping frontier from a low drone. The newest block of the lot: FIG.total_add_2wk stalls (fleet_lot `fresh`) in dusk gold,
holding FIG.tesla_add_2wk cobalt and FIG.waymo_add_2wk limestone crossovers in a seeded shuffle, and FIG.others_add_2wk mesquite
car in the very last stall. A worker walks a teal line striper up the last stall line next to it. Worn older rows (illustrative,
OLDER = 660, never a figure) fall away into the haze. A live oak line closes the far edge and the right side. Why: the net
rise is the newest striping, and "the other lines together rose by a net 1" is the single mesquite car at the frontier.

## Camera, light, type
- Perspective, fov 56 vertical, drone at 9.4 m, 5.2 m left of the last line and 14.7 m back from its aisle end, aimed with
  CH.aim so the worker sits at (640, 1035). Worker 121 px tall (throws under 110), horizon y 435 (throws over 520).
- Deck key unchanged (az -60, el 24) via CH.rigSpec/CH.rigOpts, shadow frustum 110 at 4096; CH.pool warm spot on the
  worker for crisp contact. Sky TXT.sky 'v2wonder', fog x0.7.
- Type: top left in the cobalt sky, hook 3 lines (fit 58 to 74, lands ~74 px), dek data-follow 22 at 27 px. Seat
  CH.seat on hook+dek a 0.42 plus dek a 0.38, footWash 0.4.

## Build
- fleet_lot blocks are runs of a colour list: OLDER illustrative mix + the fresh shuffle + the others' car(s) last.
  Checks throw if fresh colours differ from FIG, if fresh stripes drawn != 2 x FIG.total_add_2wk, if the sum of the three
  rises != the total, or if the last stall is not mesquite.
- Cars: within 24 m a K.make('crossover') clone per stall (with TXT.contact on the nearest 14); 24 to 125 m the same crossover
  instanced part by part (538 cars); past 125 m the lot's own low detail cars in the haze. Every car stays present: each
  swapped stall's body, cab and wheels instance is zeroed.
- Fresh lines within 34 m: K.make('pavement_bar') in the accent, deduped per position; head lines of the fresh rows added
  (pavement_bar near, instanced-material box far). Accent stripes carry emissive 0.34 of their own colour.
- Sealcoat plane (deep navy violet canvas texture, 'asphalt-seal') under the fresh rows and their aisle; old asphalt ground
  lighter violet 0x7a6aa0. Wheel stops moved to the nose end of each stall and toned to 0xa596b8.
- Line striper built in the slide: rounded teal chassis, lathed steel kettle and lid, engine block, steel handlebar with
  rubber grips, gun arm and bead shroud over the line, hose, two pneumatic rears and a caster, cool white strobe.
  No accent on the cart. Worker: K.make('person', worker, walk, hands on the bar), turned away, vest forced to lime.

## Motion (TXT.act): striper-walk drive -z, rear wheels and caster spin, last line grows (fn on its scale.z from 0.42 to 0.84),
strobe blink. develop() = CH.develop + seats + footWash + TXDECK.finish; TXT.film 9.5 s.

## Renders
1. First look: violet carpet ground, box cars mid-frame (toy), stripes invisible.
2. Instanced kit crossovers out to 125 m, sealcoat, stops moved: no boxes, stripes still hidden (seal polygonOffset over them).
3. Removed polygonOffset, near 1.0, head lines, emissive: stripes show near.
4. Camera 12.5 m / fov 50: horizon rose to y 85, qa refused text struck by a rule. Not viewed.
5. Camera 9.4 m / fov 56: horizon 435, stripes read in mid rows; headline widowed "454.".
6. Fit back to max 74: clean 3 line break. qa WARN 0 fails (1 warn: SKY IN FRAME verdict), value_register ok.

## Still weak
- The gold stripes are 0.1 m lines and read thin and pale peach at 432 px; the fresh block does not announce itself as gold.
  Next: a lower, more raking key or a camera that sees stall lines broadside (looking along the rows) so lines read as gold rungs.
- The fresh/old seam is under the cars and not readable; worn rows are only haze.
- Kit crossovers read a little toy (big red tail bars, flat glass). The cart is small and half behind the worker.
- Bottom right is an empty navy aisle (the unstriped frontier), quiet but plain.

## Motion plate
- Plate run 1 (timeout 900 s, killed mid encode): 0.5 s clip, unmeasurable. Run 2 (background 1 h limit, killed with other
  artists' plates rendering at once; about 12 s a frame): 3.1 s clip measured acting_share 0.0, "held still". The striper's
  drive is about 0.6 px a frame (a rigid slide the check explains), the wheels too small, the strobe blink changes only on
  its edges, and the check masks rows 0.58 to 0.76 and 0.13 to 0.21 of the height (783 to 1026 px), which hides the upper
  half of the worker and cart.
- Fix (no change to the t = 0 picture): a rotating cool white work beacon on the cart (SpotLight on a spinning head, 3.9 rad/s,
  intensity 0 at t = 0 and 160 after), sweeping its pool over the wet line, the mesquite car and the aisle below the mask.
  Run 3 started in the background with the 2 h limit.
- Run 3 failed at once (a `head` const declared twice); renamed to `bhead`. Run 4 (strict, 95 min wall with other plates
  rendering): ok, 285 frames, 9.5 s, acting_share 0.681, acting_shot_share 1.0. Actors: striper-walk drive, two rear wheels
  and the caster spin, line-laid fn, strobe blink, beacon-sweep spin, beacon-lamp fn.
- The plate's still png in render-05/plate dates from run 1 (written only when missing); the beacon is dark at t = 0, so the
  t = 0 picture matches the scored still render 6.

## Self score 7.0. Weakest: the 0.1 m gold stall lines read thin and pale at 432 px, so the fresh block does not announce
itself as the accent; the old/new seam is hidden under the cars.

# Round 2 rework (fresh artist, 2026-12-18)
Findings fixed (r1-slide-05.json 6.4, gates-r1 type cell, repair_05.txt):
- TYPE moved to the TOP RIGHT: hook left 444 width 556 (centre x 722, right edge 1000 inside the 80 px safe zone), 3 lines,
  fit min 50 max 66; dek 25 px under it (data-follow 22, left 446 width 552). Far oaks only where they project left of x 400,
  so the right column of sky over the peach horizon is quiet. Worker aimed at (600, 1050); horizon now about y 520.
- SEAM out from under the cars: COLS 60 -> 140 and OLDER = 2*COLS*5 = 1400 (illustrative, whole double rows; a check throws
  otherwise), so the fresh block is 3 full rows + 112 and starts at an AISLE. Sealcoat starts mid-aisle: old rows sit on the
  lighter violet asphalt, the fresh block on deep navy seal. Old mix loosened (more limestone and mesquite, illustrative) so
  the near-all-cobalt fresh block separates.
- WORN LINES aged: fl-lines-worn colour 0x8a7f9e rough 0.95, every instance shortened (30 to 90 percent), offset, 12 percent
  gone. FRESH LINES: LINE_W 0.17 m on the pavement bars and the instanced lines (scaled), emissive 0.9 of the accent.
- Glass: v-coat set to 0x5d6c98 metal 0.9 rough 0.06 envMapIntensity 1.4 (reflects the sky). Tail bars toned to 0x4a1830.
  Mesquite car v-paint cloned to 0x3f5634 metal 0.25. Wheel stops 0x5f5680. FAR_KIT 125 -> 95 m (more stalls per area).
- FILM 9.5 -> 8 s (fleet_lot frames cap). Chalk tick marks tried in render 1, removed (read as lane dashes).
Renders (this round): r1 type at right but outside safe zone, ticks; r2 seam reads, lines brighter; r3 glass too electric
blue; r4 glass toned, final. qa WARN 0 fails 1 warn (SKY IN FRAME verdict), value_register ok (vivid 0.772, near black 0.193).
Still weak: the gold lines still read as thin peach at 432 px (better than r1); the mesquite car still reads a little lime
under the honey key; the far haze rows past 95 m are the lot's low detail boxes; the top left sky is plain.
Self score 7.5.
