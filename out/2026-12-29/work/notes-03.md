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
