# Notes, slide 02 (2026-12-30), "When steam dips, this can light up"

## Concept (concepts file: runs/carousel/2026-12-30/briefs/slide-02.concepts.md, pick 1)
A tall guyed refinery flare on the far bank of a Sabine tidal channel at early morning. Its big leaning orange flame and the stack are doubled in the still water, the far refinery sits low on the horizon, and cordgrass rises at the right edge. The flare is the part of a refinery that neighbours see, so the flame is the subject. Type sits low left over the mirrored sky in the channel. Frames 1 and 3 both put their type at the top, so this one stays off the top.

## Camera and light
- Eye at [0, 0.6, 0] looking down -z. Vertical fov 46, pitched up 0.6 degrees. The horizon lands at about y 690.
- Stack: kit `flare_stack` (h 38, r 0.62, guys false) at x 23.5, z -160, base at about x 775 px. Guys are built in the slide, turned (a = b + 0.5) so no reflected guy crosses the type.
- Flame: built in the slide from 4 layers of noise-displaced ellipsoid lobes along a wind-bent spine (FL 26 m, LEAN 0.6 rad, RM 6.2), shader fresnel alpha, renderOrder edge 20 / body 21 / heart 22 / additive core 23. Colours are passed as raw sRGB vec3 (a THREE.Color made them linear and turned the flame pure red, render 2). Three detached tongues sit at the top. A PointLight sits on the flame.
- Water: there is no ground under the channel. A mirrored sky (the dome's own shader on a lower hemisphere, vDir y flipped) shows through. A teal physical skin (opacity 0.48) is laid over clones of the stack, pad, guys, anchors and skyline, each flipped about y 0. The flame reflection is a clone with scale.y -1.25. An orange glitter path shader under the flame fades out within 7 m of the lens.
- Far bank: a marsh plane, a mud lip, and a TXT.scatter of grass along it. The right bank is a ShapeGeometry marsh edge at x/z 0.272 plus filtered scatter grass.
- Skyline: `refinery_skyline` w 640 at (330, -1250) and w 260 at (-330, -1700), fog 0.0007.
- Key: TXT.deckRig with light az -62, el 17 (low, from behind the left shoulder). The world is a copy of v2win: zenith 0x1546b8, horizon 0x6fb0ff, haze 0xffb07a, clouds 0.45, span 0.34.
- Seats: kick/count a 0.34, footWash 0.42 h160, hook+dek a 0.27 fade 180, tx-site a 0.36 fade 130.
- Acts: flame fn (uT drives the noise in the flame, its reflection and the glitter, plus a scale flicker), flame-light fn, 7 cordgrass clumps on swing z. Probe: ok, changed_share 0.0522.
- Checks (throw): FIG empty, flame top y in 84..260, stack foot right of the type box by 30 px or more, flare at least H/3 tall.

## Renders
1. (failed) the flame top check at y 89. FL cut.
2. The flame was flat red (linear colour). Skyline too big, a toy row. Blades off frame. Dek hit the src. qa fails.
3. sRGB fix and layer order: the flame reads well. Bigger flame, shorter stack, horizon at 690. The right bank was a flat green sawtooth. The seed heads were huge blobs. The site line was struck.
4. Smooth right bank, more saturated sky, darker water. Site line struck again (a glitter or grass edge in the glyph band).
5. Skyline clustered behind the stack, seats tuned. Site line still struck.
6. Right clumps pushed past x 1000 and low tufts at the bottom. qa WARN 0 fails, value_register ok. The foreground grass is now thin (only the right edge strip).
7. Tried tall clumps arching left and taller bottom tufts. The blades crossed the dek's right side and the src, and a seed stalk read as a toy pole. REVERTED to the render 6 source. A sync render after the revert gave qa WARN 0 fails, value_register ok. The motion probe ran on the reverted source.

## Still weak
- The near cordgrass is thin: only a strip at the right edge, and the bottom tufts barely show. The brief's "blades close enough to touch" is under-delivered. Next fix: blades rising at the right edge whose tips stay right of x 700 and above y 1200, or a clump in the lower-right that stays clear of the site line (qa strikes the site line when blades cross its band).
- The flame is soft and airbrushed at full size. It needs crisper ragged edges and maybe heat shimmer.
- The hook seat shows as a faint greyer patch over the water. Worst-point contrast on the hook is 3.7 (warn).
- The skyline reads small and pale. The kit `refinery_skyline` is low detail by design.

# ROUND 1 REWORK (fresh artist, 2026-12-31)
Findings: r1 critic 5.9 (stack a thin stick in 80 percent sky and water, toy skyline band, soft blob flame with loose dots, reflection gap, no cloud); gates-r1 (contrast 3.6, detail 9 percent, flame reflection detached).
Round 1 source kept at out/2026-12-30/work/slide-02.r1.html.

## What changed (one pass, same concept 1, the brief's planned camera)
- Camera: eye 0.5 m, fov 60, pitched up 15.5 deg. Horizon at CSS y ~1000. Stack moved to 70 m (SX 11.5, h 38, r 0.78, guys off, rotated -0.15), foot ~x 740. Stack plus flame span y ~30 to 1000, the upper three quarters. Check throws if (foot - flame top) < 0.6 H.
- Flame: group sits AT the tip (the old group at origin made the flicker scale drift it off the tip). Four opaque layers (skirt, body, heart, pale yellow core) with a hard smoothstep threshold of fresnel x flow-stretched fbm, colour by world noise (no per-lobe rim colour, which drew fish scales in render 1). Five joined crown tongues replace the loose dots.
- Reflection: flame clone at scale.y -1 about the waterline (was -1.25, which caused the gap); check throws otherwise. At this camera the flame's mirror falls below the frame; the stack, knockout drum, header and drums mirror in the channel, glitter path under the flame.
- Water: new ripple shader plane (light and navy streaks from noise, fading by distance). Clouds 0.95 seed 23.
- Refinery: two kit coke_drum at (118, -470) and skyline at 1100 m and 1600 m, fog 0.0009. Knockout drum (kit coke_drum h 9) plus a tube header beside the stack. Round 2 render had an oxide scaffold of rb bars that read as a toy shelf; removed.
- Near cordgrass: 33 clumps across the bottom edge, every blade projected and dropped if it touches the type box, kicker, counter, src, site line (padded, to 400 px below) or the flare box. Throws under 180 kept blades.
- Type: hook middle left (top 430, width 540), dek width 520, seat a 0.42. Lip is a thin wet-mud strip now.
- Acts: flame fn (uT and scale flicker about the tip, also drives ripple and glitter), flame-light fn, cordgrass swings amp 0.018 to 0.034. Probe ok, changed_share 0.1887.

## Renders (this round)
1. New camera and flame: big win; flame read as stacked scales, scaffold toy-like, dek contrast 4.3.
2. Colour by world noise, opaque layers: flame reads as a volume. Contrast cleared. Grey lip band still visible.
3. Lip darker and thinner, denser far-bank grass, wider near blades. qa WARN 0 fails (only SKY IN FRAME verdict), value_register ok (grey mid 0.034, vivid 0.713).

## Still weak
- The knockout drum is a plain silver can; the far skyline is pale low-detail primitives (kit by design).
- Crown tongues read a little like fingers at full size. Clouds are soft streaks rather than shaped cumulus.
