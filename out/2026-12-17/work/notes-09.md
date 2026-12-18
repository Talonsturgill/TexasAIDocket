# notes, frame 09 (2026-12-17), DECEMBER 14TH

Concept (1 of 3 in out/2026-12-17/briefs/slide-09.concepts.md): the whole lot from its far kerb at 3 m, camera turned back down the
rows toward stall 0 (lot group rotated pi in the world, so local -z = world +z), filled rows receding into haze, the near ground the
freshly striped empty stalls past the last car, the woman (CH.WOMAN, pose walk) small on the left kerb walking away.
Why: only this beat has a list that stopped at a count but not at an end; neighbour 8 is a studio macro of a plate.

Camera: perspective, fov 50 then 44, from lot (1.8, 3, kerb+1.4), yaw 2.5 deg right, pitch about 4.4 to 6 deg down; horizon near y 530.
Light: deck key az -60, turned el 13 for long casts (bespoke deckRig light). In lot frame the key comes from the right and ahead,
so the woman's camera side (her right) is lit.
Type: hook centred high in the sky (2 lines), dek centred under it (data-follow 26), seated with CH.seat.

Kit and helpers: chassis fleet_lot (COLS 55 so the last row holds the remainder: 3 cars), tail = rest of last row + 1 double row
(illustrative). Near cars (last 4 pairs, cols 0..9) are K.make('crossover') in their stalls, instances zeroed; far instances get
rounded bodies and cabins. Check throws unless instances shown + crossovers = FIG.dec14_total, blocks sum to the total, lot count
equals the total. Kerb, walk, turf verge as TXT.roundedBox; mesquite and live_oak on the verge; TXT.scatter grass; bollards
(bronze post, emissive lens, glow sprite). Motion: bollards fn chase, woman drive + bob + swing.

## renders
1. fov 50. Reads well: 3 last cars right of centre, woman small with blue shirt on the walk, verge and trees, sky quiet for type.
   Weak: near half is flat plain violet asphalt with thin lines (template look), type contrast warns 4.2/4.3.
   Fix for 2: fov 44, el 13 longer casts, fresh sealcoat plane on the empty block, near tail lines as raised pavement_bar, stronger seats.
2. fov 44, sealcoat and raised bars in. Cars larger, woman clear, type contrast warns gone. Weak: sealcoat rendered electric
   ultramarine (reads as a blue floor), the hook seat shows as a darker panel in the sky, near ground still plain.
   Fix for 3: sealcoat albedo toward plum and rougher, seat softer with a wider fade, key el 9 so the last cars cast long into the empty stalls.
3. el 9 plus a plum sealcoat went too dark: value_register REFUSED near black 0.276; qa warns a dead lower zone.
   Fix for 4: el back to 14, sealcoat lighter and smoother (roughness 0.42) so the low key ahead right lays a warm sheen on the fresh seal.
4. Passes both gates (qa WARN 0 fails, only the sky-in-frame verdict; value_register ok, near black 0.055, vivid 0.725).
   Sealcoat now takes a warm sheen from the low key and reads lit. Still weak: the near empty block is large and quiet
   (that is the beat, but a critic may call it a blue sheet); wheel stops read as plain slabs; far instanced cars are simple.
   Motion plate run after render 4.
Motion plate: rigged bollard-0..21 (fn chase on lens emissive and glow opacity), woman-walks (drive +world z 0.32 m/s),
woman-stride (bob 0.018 m), woman-sway (swing z 0.025 rad). Plate renders are very slow under nine artists' load on 4 cores
(about 10 s a frame, 285 frames): two runs were stopped by time limits (my own 1200 s timeout, then the 1 h background cap)
before the verdict printed. Third run started with a 2 h cap.
Plate cost found: the GPU process (software GL) was the bottleneck; the far bodies and cabins used TXT.roundedBox at 4 segments
(about 970 triangles each, about 9 million triangles for 9,356 instances, twice with the shadow pass). Now 2 segments, and the
plate frames render the GL at 1080 x 1350 (the still keeps 2160 x 2700). Render 5 re-renders the still with the lighter bodies.
5. Lighter far bodies (2 segment rounding): picture unchanged, gates unchanged. Plate measured (strict): WEAK, 30% of frames act
   (50% needed). The chase toggled lamps only at its edges and the woman's walk is rigid. Fix for 6: a fast rabbit run down the
   kerb (wave every 6 bollards at 12 bollards a second, so about 3 lamps change state each frame), lenses and glows brighter and
   larger (glow 1.3 m). At rest (t = 0) every lamp is on.
6. Brighter, larger bollard glows (still otherwise unchanged; qa WARN 0 fails, value_register ok near black 0.056 vivid 0.724).
   A 2 s test plate measured acting_share 1.0 with the rabbit run. Full strict plate run after render 6.
Self score about 8: one idea (count stops, paint does not), type in the quiet sky, lit LOOK V2 colour.
Weakest: the near empty block is a large quiet blue sealcoat field with only stall bars and wheel stops for detail; the far
instanced cars are simple shapes (small, in haze). Next: stronger tooth in the sealcoat, a stall head line, or a lower key
to drag the last cars' casts into the empty stalls without dropping the ground under value_register's near black cap.
Plate (strict, after render 6): ok, 285 frames, acting_share 1.0, acting_shot_share 1.0 (out/2026-12-17/work/render-09/plate/slide-09-plate.mp4).
The plate's first-frame png in that dir was stale (written by the first, killed run on the render 4 HTML) and was removed; the plate
writes it only when absent, so the next plate run makes a fresh one.
Render cost: about 5 s a plate frame on the software rasteriser when the box is quiet, 30 min a plate under load.
