# notes-05, frame 5 "10 years abated, 15 years paid back"

Concept (1 of runs/carousel/2026-12-26/briefs/slide-05.concepts.md): THE TILE CALENDAR, RAKED. 25 hand made Saltillo
tiles in sanded grout, rows of five from the far row, the first FIG.abate_years cobalt, the next FIG.grant_only_years
turquoise, inside a patch of late sun through a window off the top of frame; the far floor is in the window wall's navy
violet shade and holds the type. A notched trowel rests on a strip of combed fresh mortar along the right edge.

Camera: CH.ortho span 3.25 m, az 24, el 41, D 9, field centre pinned at (604, 905). Light: TXT.deckRig with
light {az 200, el 24} (sun from beyond the field, almost opposite the camera), shadow size 6.5, map 4096, normalBias .004.
World: TXT.sky(R, W) for IBL plus TXT.interior (18 x 18, no window pane); my floor, tiles, grout, mortar, trowel and the
window wall are added to the room group so roomShare passes (verdict "shows its room").
Window wall: 14 m wide, sill 2.0, head 3.25, opening 2.7, 5.8 m from the field toward the sun. Sill sets the shade on
the far floor, head sets the near edge of the sun patch just past the field.
Built in the slide: pillowed glaze sheets (vertex colour pooling, edges thin to brown, shared crackle bump at per tile UV
offsets), roundedBox clay bodies with per tile tint, a feathered grout pad with a ragged edge (no tray lip), combed
mortar with wavy notch ridges, notched trowel (deduped extrude shape, aluminium mount, lathe handle).
Checks: FIG keys exact, abate + grant = deal, counted cobalt and turquoise tiles equal FIG, else throw.
Labels: .lab.plain pills, pinned left of each glaze group's left edge line, seated with CH.seat (a .42) because the
sun patch's left edge ran through "2037 to 2051" (qa text struck refusal, render 4, fixed render 5).
Hook: "15 years" wrapped in a nowrap span so the line breaks after "abated," (text unchanged).
Motion: 25 TXT.act fn "tile-tamp-N", a tamp wave running through the years in order; trowel swing about x.
Probe: ok, changed_share 0.0136, weak [].

Renders: 1 wall visible at top, floor blotchy (castConcrete), field small. 2 wall moved off frame, own screed texture,
label anchoring by edge line. 3 hook break fixed, sun patch hugs field, ragged grout pad (too scalloped). 4 NaN from
glaze corners (negative e into pow) fixed; qa refusal on label. 5 label seat, safe margin. 6 surface pass off on the bed,
crackle softer, darker blade.

Gates last render: qa pass (fails 0, warns 1: the TXT SKY IN FRAME room verdict line), value_register ok (mid .602,
grey .007, vivid .549, near black 0).

Still weak: faint soft-edged polygonal light and dark facets across the shaded floor (top band and bottom corners). Not
the rim light's cast (only the key casts now) and not the surface pass on the bed (turned off render 6). Remaining
suspects: the blurred CH.seat blocks (kicker, counter, hook, labels, footer) overlapping, or TXT.interior's TXT.ground
concrete under the bed plane. Next: render once with the seats off to see, then try removing the interior ground
(hide R.scene ground mesh) or raising the bed. The trowel is small and reads as a white card at 432 px. The glaze shows
sky sheen on the far rolled edges but no sun glint.
