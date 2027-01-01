# Slide 05, round 3 rework (r2 critique 6.8). Render dir work/render-05c. Backup of the r2 slide: work/render-05c/slide-05.r2.html.bak

Findings fixed in out/2026-12-31/slides/slide-05.html
1. Flat royal blue wall behind the type -> THE BAY. The station's roll up door stands half raised: a cobalt slatted
   steel curtain (painted-steel-door-slats, 0.16 m slats, soft low contrast bump so no rule crosses the dek glyphs)
   is the quiet the type sits on. Its bottom bar (brushed aluminium, navy rubber seal, lift handle) is found by
   bisection on CH.project so it sits 44 px under the dek bottom (CB clamped 1.45 to 2.6 m). Under it the morning comes
   in: peach sunlit apron, sky, and K.make('ambulance') side on at x -2.7, z WZ-4.2, nose right behind the packet, so
   its white box, cobalt stripe, compartments and rear wheel fill the opening. Its amber corner lamps are swapped for a
   clear white lens so the orange tab stays the only orange. Steel guide rail and butter jamb guard at the door's right
   jamb (x 0.55), the wall beyond. Old yellow rail and pale blue panel removed with the old door.
   A warm SpotLight (0xffa85c, 1.7, decay 0) low from behind left at the curtain's bottom height rakes across the desk,
   warms the tab tops and throws the packet's long shade forward.
2. Front cover slab -> NP=5 loose front leaves hinged at the binding strip's inner edge (SPX 0.027), opened 2.2 to 20.5
   degrees, each bowed (fore edge sags back, head to tail wave, tail corner curl), worn: rounded alpha cut corners,
   edge nicks, hand soiling along the long edges; alphaTest 0.5. Binding strip and chrome posts sit over the hinge line.
   The outermost leaf's hinge carries the last-page-lift actor.
Kept: tabs 31 from FIG with every r2 check (count, one orange and it is k == NT, stair order, nearest, size, clearance),
const TXT = init(THREE), TXT.frame, TXT.add, TXT.snapshot, hook at left 72 width 364, words untouched, chassis untouched.
Tried and reverted: desk map repeat x2.5 (grain smeared to a soft field at the grazing angle).

Renders: 1 baseline of r2 (flat wall). 2 bay door + fanned leaves: ambulance showed only its pickup cab, fine slats
crossed the dek (qa warns). 3 ambulance flipped nose right, slats softened and wider: box and stripe read; desk smeared
by the repeat change. 4 repeat reverted, ambulance 0.8 m left, rake softened.
Final gates: qa WARN 0 fails 1 warn (SKY IN FRAME verdict); value_register ok (grey mid 0.190, vivid 0.393, near black 0.008).
Motion probe ok, changed share 0.0405, no unrigged or weak actors.

Self score 7.8. Still weak: the desk foreground below the packet is a soft warm field with a blurred cast (no grain at
the grazing angle); the ambulance is crisp rather than soft; the leaf stack's fore edge reads lavender grey.
