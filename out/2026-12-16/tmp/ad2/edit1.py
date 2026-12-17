p='out/2026-12-16/slides/slide-04.html'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a[:60]
    s=s.replace(a,b)
rep("CH.pool(THREE, TXT, R, P(3.0, 0, 0.6), { radius: 6, i: 3.2, color: 0xffd0a6 });",
    "CH.pool(THREE, TXT, R, P(3.0, 0, 0.6), { radius: 6, i: 3.2, color: 0xffc9c4 });   /* coral rose, never dusk gold */")
a=s.index("  /* the grinder's swirl cut into each scar")
b=s.index("  const cw = K.make('crosswalk'")
s=s[:a]+open('out/2026-12-16/tmp/ad2/scar.js').read()+s[b:]
a=s.index("  /* the removal reads in the tone, not in grey")
b=s.index("  place(cw, U0 + (N - 1) * PITCH / 2, 0, 0);")
s=s[:a]+open('out/2026-12-16/tmp/ad2/scarmesh.js').read()+s[b:]
rep("  if (BARE.length !== N - DAYS || BARE[0] !== DAYS) throw new Error('removed bars ' + BARE.join(',') + ' do not start after the week');",
    "  if (BARE.length !== N - DAYS || BARE[0] !== DAYS) throw new Error('removed bars ' + BARE.join(',') + ' do not start after the week');\n  if (scars.length !== BARE.length) throw new Error('drew ' + scars.length + ' grinder scars for ' + BARE.length + ' removed bars');")
rep("  /* each removed bar is a matte recessed cut with no raised outline; the leftover bead flecks are in the GHOST map */\n","")
rep("  const curb = TXT.roundedBox(0.3, 0.16, 90, 0.03, conc); place(curb, ROAD_U + 0.15, 0.08, 0); TXT.add(R, curb);\n  const wk = TXT.roundedBox(2.0, 0.15, 90, 0.02, walk); place(wk, ROAD_U + 1.3, 0.075, 0); TXT.add(R, wk);\n  const curb2 = TXT.roundedBox(0.3, 0.16, 90, 0.03, conc); place(curb2, ROAD_U + 2.45, 0.08, 0); TXT.add(R, curb2);\n","")
a=s.index("  [[ROAD_U + 34, -40, 8.5, 37, 13]")
b=s.index("  /* THE FALCON brought forward")
s=s[:a]+open('out/2026-12-16/tmp/ad2/far.js').read()+s[b:]
a=s.index("  /* THE FALCON brought forward")
b=s.index("  /* one way, four lanes")
s=s[:a]+open('out/2026-12-16/tmp/ad2/falcon.js').read()+s[b:]
rep("  TXT.add(R, car); TXT.contact(R, car);\n", "  TXT.add(R, car); TXT.contact(R, car);\n"+open('out/2026-12-16/tmp/ad2/tyre.js').read())
open(p,'w').write(s)
print('ok')
