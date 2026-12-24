  /* THE STUDY'S BOX, close to the lens on the counter: exactly FIG.aspirates_lymphoma slides, one per slot */
  const full = K.make('slide_box', { slots: FIG.aspirates_lymphoma, filled: FIG.aspirates_lymphoma, color: 0x2457e6, seed: 41 });
  if (full.userData.count !== FIG.aspirates_lymphoma) throw new Error('the full box holds ' + full.userData.count + ' slides, FIG says ' + FIG.aspirates_lymphoma);
  if (full.userData.slots !== FIG.aspirates_lymphoma) throw new Error('the full box has ' + full.userData.slots + ' slots, FIG says ' + FIG.aspirates_lymphoma);
  let bodies = 0, tabs = 0, smears = 0;
  full.children.forEach((c) => { if (c.isGroup && c.getObjectByName('bs-slide')) { standUp(c); const n = dressSlide(c); bodies += n[0]; tabs += n[1]; smears += n[2]; } });
  if (bodies !== FIG.aspirates_lymphoma || tabs !== FIG.aspirates_lymphoma || smears !== FIG.aspirates_lymphoma)
    throw new Error('drew ' + bodies + ' slides, ' + tabs + ' frosted tabs, ' + smears + ' smears for ' + FIG.aspirates_lymphoma);
  const fullLid = remould(full, 0x2f62f2, { name: 'cobalt', rib: 0x1d3aa8, rim: 0x7c9cff, transmission: 0.1, rough: 0.38, lean: 0.9 });
  onBench(full, BOX_AT[0], BOX_AT[1], BOX_RY);

  /* every pocket in the courier foam is empty at rest */
  let inCut = 0; courier.traverse((m) => { if (m.name === 'bs-slide') inCut++; });
  if (inCut !== 0) throw new Error('the courier foam holds ' + inCut + ' slides at rest');

  TXT.deckRig(R, CH.rigSpec(W, 1.2, 4096), Object.assign(CH.rigOpts([0.05, BENCH_Y, -0.1], { distance: 5, shadowFar: 12, normalBias: 0.0015 }), { light: KEY }));
  R.scene.traverse((l) => { if (l.isDirectionalLight && l.castShadow) { l.color.setHex(0xffcfa2); l.shadow.bias = -0.0002; } });
  { const fill = new THREE.DirectionalLight(0xc0c8ff, 0.9); fill.position.set(-1.4, 2.0, 1.6); fill.castShadow = false; R.scene.add(fill); fill.target.position.set(0, BENCH_Y, 0); R.scene.add(fill.target); }
  /* the doorway's spill: warm light from the yard across the counter's right end and the case, casting nothing */
  { const sp = new THREE.SpotLight(0xffc49a, 2.0, 3.4, 0.55, 0.85, 1.0);
    sp.position.set((DOOR.x0 + DOOR.x1) / 2, 1.6, WALL_Z - 0.3); sp.target.position.set(0.1, BENCH_Y, -0.1); sp.castShadow = false;
    R.scene.add(sp); R.scene.add(sp.target); }

  /* THE FILM. A slide from elsewhere comes down into one empty pocket (hidden at rest), the tag swings, the latches rock, the
     lid settles, the door moves on the air, the study's box lid breathes. */
  const next = K.make('glass_slide', { seed: 303, stain: 0.6 });
  next.traverse((m) => { if (m.name === 'bs-smear') { m.material = smearMats[2]; m.renderOrder = 2; } });
  const slot = cut[1 * ROWS + 3];
  const carrier = new THREE.Group(); carrier.add(next); carrier.position.set(slot[0], C.H - 0.006 - FT + 0.002, slot[1]); courier.add(carrier); carrier.visible = false;
  TXT.act(R, carrier, 'fn', { name: 'next-slide', fn: (t, obj, rest) => {
    const P = 3.2, u = (t % P) / P;
    obj.visible = t > 0.3 && u > 0.04 && u < 0.94;
    const d = u < 0.04 ? 1 : u < 0.6 ? 1 - (u - 0.04) / 0.56 : 0, e = d * d * (3 - 2 * d);
    obj.position.y = rest.position.y + 0.12 * e; obj.rotation.z = rest.rotation.z + 0.35 * e;
  } });
  TXT.act(R, tagPivot, 'swing', { name: 'tag', axis: 'x', amp: 0.28, period: 2.1 });
  TXT.act(R, tagPivot, 'fn', { name: 'tag-turn', fn: (t, obj, rest) => { obj.rotation.y = rest.rotation.y + 0.5 * Math.sin(2 * Math.PI * t / 2.9); } });
  latches.forEach((p, i) => TXT.act(R, p, 'swing', { name: 'latch-' + i, axis: 'x', amp: 0.22, period: 1.6 + 0.3 * i }));
  TXT.act(R, lidPivot, 'swing', { name: 'case-lid', axis: 'x', amp: 0.05, period: 3.2 });
  TXT.act(R, doorPivot, 'swing', { name: 'door-leaf', axis: 'y', amp: 0.1, period: 4.75 });
  TXT.act(R, fullLid, 'swing', { name: 'box-lid', axis: 'x', amp: 0.08, period: 3.6 });

  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.scale(2, 2);
    cx.drawImage(gl, 0, 0, CH.W, CH.H);
    [".kick", ".src"].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.28, fade: 60 }); });
    CH.seat(cx, { sel: '.count', a: 0.34, fade: 80 });
    CH.seat(cx, { sel: '.tx-site', a: 0.42, fade: 100 });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.38, fade: 170 });
  }
  const cx = document.getElementById('art').getContext('2d');
  await develop(cx, 0);
  TXT.film(R, { develop: async (c, t) => { await develop(c, t); TXDECK.finish(c); }, seconds: 9.5 });
  TXDECK.finish(cx);
  return true;
})();
</script>
</body>
</html>
