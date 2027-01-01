import re
G='out/2026-12-31/reel/rigs/slide-%s.html'
def R(n): return open(G%n).read()
def W(n,s): open(G%n,'w').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
def drop(s,name):
    L=s.splitlines(True); k=[l for l in L if f"name: '{name}'" in l]; assert len(k)==1,(name,len(k))
    return ''.join(l for l in L if l is not k[0])
SITE='<div class="tx-site" id="site">texasaidocket.com</div>'
def pill(s,t):
    return rep(s,SITE,SITE+f'\n<div id="reelpill" style="position:absolute; z-index:60; left:510px; top:176px; transform:translate(-50%,0); padding:12px 32px 14px; border-radius:40px; background:#38b6ee; color:#0c1440; font-family:\'Manrope\',sans-serif; font-weight:700; font-size:50px; line-height:1.1; white-space:nowrap">{t}</div>')
def hide(s): return rep(s,'</head>','<style>.lab { visibility:hidden !important; }</style>\n</head>') if '</head>' in s else s.replace('</style>','  .lab { visibility:hidden !important; }\n</style>',1)
s=R('01'); s=rep(s,'t * 1.15 + 0.55','t * 1.15 + 0.034')
s=rep(s,"{ name: 'monitor-spill', fn: (t, o, rest) => { o.intensity = rest.intensity * (0.5 + 1.7 * beat(t))","{ name: 'monitor-spill', fn: (t, o, rest) => { o.intensity = rest.intensity * (0.3 + 3.2 * beat(t))")
s=drop(drop(s,'spill-light'),'spill-pool'); W('01',pill(s,'Drawn to illustrate'))
s=R('02'); s=rep(s,'Math.cos(2 * Math.PI * t / 2.4)','Math.cos(2 * Math.PI * (t - 1.04) / 2.94)'); W('02',drop(s,'curtain-breeze'))
s=R('03'); s=drop(drop(s,'panel-lamp'),'car-falling-behind'); s=rep(s,'p = ((t / per + k * 0.5) % 1)','p = (((t + 0.17) / per + k * 0.5) % 1)'); W('03',s)
s=R('04'); s=hide(s)
s=rep(s,"const d = 0.35 + i * 0.22 + si * 0.11, P = 3.6;","const TG = si ? 6.18 : 5.86, last = S.rowsOf.length - 1, d = TG - 0.35 - (last - i) * 0.22;   /* the count runs once and lands on its number as it is said */")
s=rep(s,"const u = s % P; if (u < 0.7) v = Math.sin(Math.PI * u / 0.7);","if (s < 0.7) v = Math.sin(Math.PI * s / 0.7);")
s=rep(s,"TXT.act(R, S.last.group, 'pulse', { name: S.grp.name + '-last-clip-beat', amp: 0.2, period: 1.1 });","{ const TG = si ? 6.18 : 5.86; TXT.act(R, S.last.group, 'fn', { name: S.grp.name + '-last-clip-beat', fn: (t, o, rest) => { const k = Math.min(1, t / 0.3); o.scale.copy(rest.scale).multiplyScalar(1 + k * 0.2 * Math.sin(2 * Math.PI * (t - TG + 0.275) / 1.1)); } }); }")
W('04',s)
s=R('05'); s=rep(s,'Math.cos(2 * Math.PI * t / 1.9)','Math.cos(2 * Math.PI * (t + 0.569) / 2.038)')
s=rep(s,'0.34 * Math.sin(w / 1.15)','0.2 * (1 + 1.5 * Math.exp(-Math.pow((t - 5.48) / 0.35, 2))) * Math.sin(w / 1.15)'); W('05',s)
s=hide(R('07')); s=pill(s,"State law doesn't change")
s=rep(s,"TXT.act(R, tags[0].tp, 'swing', { name: 'tag', axis: 'z', amp: 0.16, period: 2.1 });","TXT.act(R, tags[0].tp, 'fn', { name: 'tag', fn: (t, o, rest) => { const x = Math.max(0, Math.min(1, (t - 4.5) / 0.7)), a = (0.16 - 0.11 * x * x * (3 - 2 * x)) * Math.min(1, t / 0.5); o.rotation.z = rest.rotation.z + a * Math.sin(2 * Math.PI * (t - 1.457) / 2.1); } });")
s=rep(s,"name: 'tag-turn', axis: 'y', amp: 0.22","name: 'tag-turn', axis: 'y', amp: 0.1"); W('07',s)
s=R('08')
for n in ('pen-roll','spinning-top','top-precess'): s=drop(s,n)
W('08',pill(s,'Takes effect January 15th'))
s=R('09'); s=drop(drop(s,'door'),'ambulance'); s=rep(s,'Math.sin(2 * Math.PI * t / 0.78)','Math.sin(2 * Math.PI * (t - 0.195) / 0.78)')
s=rep(s,"TXT.act(R, g, 'blink', { name: 'lamp-' + i, period: 0.8, duty: 0.55, low: 0, })","TXT.act(R, g, 'fn', { name: 'lamp-' + i, fn: (t, o) => { o.visible = t >= 5 && (t - 5) % 0.5 < 0.275; } })")
s=rep(s,"TXT.act(R, lamp, 'blink', { name: 'lamp-lens', period: 0.8, duty: 0.55, low: 0.2 })","{ const E0 = lamp.material.emissiveIntensity; TXT.act(R, lamp, 'fn', { name: 'lamp-lens', fn: (t, o) => { o.material.emissiveIntensity = E0 * (t >= 5 && (t - 5) % 0.5 < 0.275 ? 1 : 0.2); } }); }"); W('09',s)
