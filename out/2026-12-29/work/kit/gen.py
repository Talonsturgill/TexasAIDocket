T='''<!doctype html>
<html><head><meta charset="utf-8"><link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css"></head><body>
<canvas id="art" width="2160" height="2700"></canvas>
<div class="tx-site" id="site">texasaidocket.com</div>
<h1 class="hook" id="hook" style="top:130px">Kit test %s</h1>
<p class="dek" id="dek" data-follow="16">A test of the shared model.</p>
<script src="@@ASSETS@@/js/noise.js"></script><script src="@@ASSETS@@/js/txtype.js"></script><script src="@@ASSETS@@/js/txcolor.js"></script><script src="@@ASSETS@@/js/txpost.js"></script><script src="@@ASSETS@@/js/txdeck.js"></script><script src="@@ASSETS@@/js/txlook.js"></script>
<script src="@@ASSETS@@/js/deck/2026-12-29-readingroom-bespoke.js"></script><script src="@@ASSETS@@/js/txlayout.js"></script>
<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';
window.renderReady = (async () => {
  const { TXT, K, gl, W } = await CH.boot(THREE, init, initKit, { kicker: 'Kit', counter: '0%s / 09', src: 'c1' });
  const R = CH.stage(TXT, gl, W, { fov: 32 });
  %s
  const cx = CH.develop(await TXT.snapshot(R, { stage: false }), gl);
  CH.dress(cx); CH.seat(cx, { sel: '.hook, .dek' });
  TXDECK.finish(cx);
})();
</script></body></html>'''
B={
1:"TXT.studio(R, CH.studioOpts({w:6,d:6})); CH.put(K.make('oversized_desk'), true); CH.put(K.make('enlarged_sheet')); const s=K.make('student_desk',{seed:4}); s.position.set(1.5,0,0.1); CH.put(s,true); CH.rig(TXT,R,W,5,[0,0.4,0]); TXT.frame(R,{fov:38,from:[-1.7,1.25,3.6],look:[0.25,0.55,0]});",
2:"TXT.studio(R, CH.studioOpts({w:1.6,d:1.4})); const l=K.make('brick_laptop'); l.rotation.y=0.5; CH.put(l,true); const h=K.make('headphones'); h.position.set(0.3,0,0.1); h.rotation.y=-0.4; CH.put(h,true); CH.rig(TXT,R,W,1.4,[0,0.1,0]); TXT.frame(R,{fov:30,from:[0.25,0.32,1.25],look:[0.1,0.13,0]});",
3:"TXT.studio(R, CH.studioOpts({w:1.6,d:1.4})); ['two','scramble','half','html','easy','keep'].forEach((n,i)=>{const p=K.make('research_page',{layout:n,seed:i+2,curl:i<3?0.03:0,edge:i>2,glow:i>2?0.25:0}); p.position.set((i%3-1)*0.25,0.02+(1-Math.floor(i/3))*0.31,0); CH.put(p);}); CH.rig(TXT,R,W,1.4,[0,0.3,0]); TXT.frame(R,{fov:30,from:[0.15,0.4,1.7],look:[0,0.38,0]});",
4:"TXT.studio(R, CH.studioOpts({w:1.6,d:1.4})); const l=K.make('bankers_lamp'); CH.put(l,true); const l2=K.make('bankers_lamp',{lod:'low'}); l2.position.set(0.35,0,-0.3); CH.put(l2,true); const s=K.make('rubber_stamp'); s.position.set(-0.2,0,0.2); CH.put(s,true); const p=K.make('smartphone',{screen:CH.pageTex(THREE,{layout:'two'})}); p.position.set(0.2,0,0.2); p.rotation.y=-0.3; CH.put(p,true); CH.rig(TXT,R,W,1.4,[0,0.1,0]); TXT.frame(R,{fov:32,from:[0.15,0.35,1.25],look:[0,0.17,0]});"}
for i,b in B.items(): open(f'out/2026-12-29/work/kit/slides/slide-0{i}.html','w').write(T%(i,i,b))
