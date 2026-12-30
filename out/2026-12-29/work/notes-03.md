# notes-03, frame 3 "The wrong paper came up first"

Concept (1 in runs/carousel/2026-12-29/briefs/slide-03.concepts.md): macro on a monitor raked from the upper right; results stand off the glass as thick rounded acrylic slabs (TXT.roundedBox body + a face plane sampling one painted page canvas); the top slab coral with a dense square block rhythm (the wrong paper), the rest cream with long word bars; a brass magnifier on an arm whose disc shows the page magnified with a barrel swell (UVs from the camera ray through the lens centre onto the wrong slab face, recomputed per frame).
Camera: perspective fov 50 from [0.335,0.405,0.255]. Key: TXT.deckRig light az -70 el 28, shadowSize 1.6 m, normalBias 0.0012; a warm point light as the screen's own glow. Studio sweep (CH.studioOpts, y -0.78, plum wall) behind; pecan desk (CH.woodMat).
Acts: magnifier drift (fn, its view follows), search caret blink, wrong slab face glow (fn).
Develop: drawImage, a macro blur laid over the far left by gradient mask, furniture seats, footWash, CH.seat on hook+dek.
Type: bottom left, full width, 2 line hook + dek over the empty lower glass / chin.

## Renders
r1: qa FAIL contrast 2.9 on dek (type over a blown out cream screen); screen overexposed, wall blue. Lens view reads strongly.
r2 changes: page background now plum (dark mode database), only three results so the lower glass is an empty plum margin for the type; emissive down; arm routed up right; studio wall/top plum.
r3 changes: ultrawide screen (SX0 -0.46) so the far edge leaves the type, eye at the bottom result's height so row3 runs level at y~745 and everything below is empty plum glass, rows moved up, exposure 0.62 (whites were clipping), page darkens toward the bottom.
r4 changes: lens placed on the camera ray to the wrong slab's middle (computed), taller screen (SY0 0.065) so the chin drops under the dek, monitor sits low on its foot, a plum wall with a coral lamp pool beyond the screen (the blue was the clear colour), scene background plum.
r5 changes: screen runs down to y 0.022 on a slim chin sitting on the desk (no neck/foot) so no bezel edge crosses the dek or site line; counter seat 0.68.
r6 changes: chin matte rubber, thinner, no lit lip (it struck the last dek line); hook+dek seat 0.58; backlight bleed glows (coral near, violet far) in the empty lower glass so the type field is light, not flat.
r6 result: qa WARN (0 fails, 2 warns: "top-loaded composition, bottom third 61% of average craft density" and the ROOM IN FRAME verdict), value_register ok (median L* 38.3, grey mid 0.001, vivid 0.774, near black 0.041). Motion probe ok, changed_share 0.0801, nothing unrigged or weak.
Final camera: perspective fov 46 from [0.42,0.242,0.42] looking at [-0.10,0.265,-0.01]. The eye sits at the bottom result's height, so that row runs level at about y 745 and everything below it is empty plum glass. Screen: ultrawide, x -0.46 to 0.296, y 0.022 to 0.455. Lens: the centre is computed on the camera ray to [0, 0.389] on the wrong slab, mag 1.85, barrel swell k = 0.72 + 0.34 rho^2.
Checks in code: FIG must be empty; exactly one wrong result and it comes first; slab count = rows + field; the lens has to meet the page inside the wrong slab's band.
Self score 7.5. Still weak:
- The lower 40% is a plain plum glass field holding the type (backlight glows only). A critic may call it the flat empty field.
- The near right ends of the cream slabs clip to white.
- The slabs are physical UI cards on purpose, and a critic may still say "UI card".
- The far left bezel edge and the desk are soft but present under the hook's first letters.
Next fix if reworked: put faint dim ghost rows (further results) far down the glass, kept under the qa strike threshold, or move a lit object into the bottom third. Pull the cream slab emissive and the key down a touch on the near ends.

## Rework round 1 (fresh artist, 2026-12-30)
Findings: r1 critic 7.2 (lens read as an opaque coral coin; rake harder so the coral slab stands proud and the rows fall away), flow must_fix (end 3 on the wrong result; copy changed), gates-r1 (dek and src as the brief now prints them).
Copy: dek now the brief's two sentences, src `c6 c7` (CH.boot and the header comment).
Camera: perspective fov 48 from [0.30,0.47,0.19] looking at [-0.10,0.27,0.0] (a hand's width off the glass, just above the wrong row, raking left along it). Six result slabs now (wrong first, t 0.030; the rest t 0.016), rows 3 to 6 cool toward lavender and lose glow and clearcoat (grazing angle falloff), page darkens toward its far low corner. Exposure 0.57; the screen point light moved back (0.12,0.52,0.34) at 0.18, it was blowing out the near cream ends.
Magnifier rebuilt: lathe-turned stepped brass bezel plus knurl ring, clevis (boss, two cheeks, axle, thumb screw) at the upper right, arm with an elbow knuckle; lens lookAt the camera. Glass: view disc with milder barrel (k = 0.85 + 0.3 rho^2, mag 1.5) aimed at [0.03,0.372] so the wrong slab's lower edge and the plum gap show bending inside the rim; a refracting dark rim texture; an additive curved window streak and fresnel crescents; an additive caustic spot on the wrong slab that follows the lens.
Develop: left defocus, plus a macro depth of field blur (38 px) over everything below 0.47 to 0.60 of the height; a local defocus behind the counter (the field slab edge struck "03 / 09"); seats: hook+dek a 0.76 fade 170 plus a right-half box seat a 0.36.
QA lesson (costly): the strike detector reads the PNG with type; the type's dark text-shadow halo merges across words, so any paper under the type lighter than about 45 luma (or a left/right ramp) gets read as a rule through every line. Paper must be an even dark plum (about 40 luma) under the whole block. Levelling with a measured tint looked like a plate, dropped.
Renders this round: 11 (r1 terrain, r2 lens smaller/streak, r3 rows dimmed, r4 DOF + lens aim, r5 to r11 qa strike fight). Final: qa WARN 0 fails 2 warns (top-loaded composition 61%, ROOM IN FRAME verdict), value_register ok (median L* 36.2, grey mid 0.007, vivid 0.812, near black 0.095). Motion probe ok, changed_share 0.1681.
Self score 7.8. Still weak: the lower 40% is a soft plum defocus field holding the type (a critic may call it the flat field); the lens shows coral and the plum gap but not the cream row below; the clevis reads chunky at 432.
