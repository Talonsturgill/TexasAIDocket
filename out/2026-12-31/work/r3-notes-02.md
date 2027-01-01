# r3-notes-02, round 3 repair of slide 02 (concept 1 kept: THE BAND AS A RULER)

Findings (critiques/r2-slide-02.json, 7.0) plus the showrunner's list, fixed in one pass. Backup of r2: out/2026-12-31/backup_r2/slides.
- headline: width 540 -> 720, top 808 -> 790. Breaks "State law already / says you must be told" at 83.5 px, lower left, right edge
  about x 788, clear of the band lead (x about 890).
- dek: width 500 -> 640 (3 lines, was 4), follows the hook. Type seat a 0.26 -> 0.34 (fade 150, no plate). qa no longer reports
  the dek worst-point warning (was 4.4).
- ticks: InstancedMesh count = FIG.law_days; throws if count or tickAt length differ, if pitch is out of 2.8 to 4.5 mm, and (new)
  if LINE0 + DAYS * STEP does not land on LINE1.
- strap: thickness 1.3 -> 1.8 mm; vertex colours give a glossy cerulean face (0x2f8fe0) and a paler sea glass cut edge (0x9fe2ff);
  roughness 0.2, clearcoat 1 / 0.07. Vinyl memory: archAt(u) lifts the coil off the sheet up to 3.8 mm in sin^3 arches (period
  0.205 m along the strap, from u 0.36 to L - 0.04; the lead over the blanket stays flat), and bankAt(u) rolls the section up to
  0.32 rad on the arch (smooth sine, so no kink), lifted by |sin b| * BW/2 so no edge sinks. Ticks and line ride the rolled frame.
- linen: fold heights x1.35 with a sharper crest (0.5 gauss + 0.5 exp(-4.5|d|)); 46 small crisp creases (sigma 2.2 to 4.7 mm) in and
  around the coil, pressed flat under the band; weave bumpScale 0.9 -> 1.3; fog 0.22 -> 0.12.
- camera: CAM [0.03, 0.2, 0.15] -> [0.03, 0.18, 0.16], a little lower along the near loop.
- speed: linen grid 760x720 -> 640x600, blanket 760x460 -> 600x360. Render 67 to 75 s (was about 90).
- kept: const TXT = init(THREE), TXT.frame, TXT.add, TXT.snapshot, the three acts and TXT.film.

## Renders (render-02c)
1. 2-line headline; loops arch and roll. Bank sign flipped mid-arch -> kinks that read as tears. Dek sat low, 4 lines, touching src.
2. smooth bank, hook top 790, dek 640 wide. Clean arches with indigo shadows. Linen round the coil still smooth.
3. 46 small creases: the sheet now reads as slept-in cloth. FINAL.
   qa WARN 0 fail 1 warn (console "ROOM IN FRAME" verdict only). value_register ok (median L* 58.8, grey mid 0.002, vivid 0.645,
   near black 0). Motion probe: ok, changed_share 0.0547, unrigged none, weak none.

## Still weak
- a few far creases at the top read as sharp slashes rather than soft cloth; the inner coil's linen is still fairly smooth.
- the gap between hook and dek is loose (about 90 px) because of the fit box; the ember line stays flat unlit ink (by design, for the accent gate).
- self score 8.2.
