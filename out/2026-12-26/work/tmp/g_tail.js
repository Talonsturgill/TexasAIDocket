
  /* ---- THE LIGHT: last light low and warm, and a rim from behind the pile down its far arris ---- */
  const spec = CH.rigSpec(W2, 80, 4096); spec.key = Object.assign({}, spec.key, { color: 0xffbf80 });
  TXT.deckRig(R, spec, Object.assign(CH.rigOpts(wp(16, -2, 3), { distance: 150, shadowFar: 340, normalBias: 0.03 }), { light: { az: -50, el: 11 } }));
  CH.unacne(R, 0.03);
  { const rim = new THREE.DirectionalLight(0xffb070, 2.6); rim.position.set(...wp(PILE_D + 40, PILE_R + 34, 10)); rim.target.position.set(...wp(PILE_D, PILE_R, 4)); R.scene.add(rim, rim.target); }
  { const kick = new THREE.SpotLight(0xffc890, 60, 30, 0.35, 0.6, 1.6); kick.position.set(...wp(PILE_D + 8, PILE_R + 5, 1.2)); kick.target.position.set(...wp(PILE_D, PILE_R, FOOT + 0.8)); R.scene.add(kick, kick.target); }

  /* ---- THE FILM: the pile sways and turns on the hook, drips fall, rings spread, the barge's lamp blinks, pelicans glide ---- */
  const sway = (t, o, rest, sgn) => { o.rotation.z = rest.rotation.z + sgn * 0.006 * Math.sin(2 * Math.PI * t / 6.4); o.rotation.x = rest.rotation.x + sgn * 0.004 * Math.sin(2 * Math.PI * t / 8.1); o.rotation.y = rest.rotation.y + 0.07 * Math.sin(2 * Math.PI * t / 9.5); };
  TXT.act(R, piles[0], 'fn', { name: 'pile-on-the-hook', fn: (t, o, rest) => sway(t, o, rest, 1) });
  TXT.act(R, pileMirror, 'fn', { name: 'pile-reflection', fn: (t, o, rest) => sway(t, o, rest, -1) });
  TXT.act(R, barge.userData.lamp, 'blink', { name: 'barge-nav-lamp', period: 1.6, duty: 0.5, low: 0.1 });

  /* ---- the type stays on the water, clear of the pile and the barge ---- */
  { const hz = CH.project(THREE, R, wp(3000, 0, 0))[1]; if (TYPE_TOP < hz + 50) throw new Error('the headline starts above the waterline: ' + TYPE_TOP + ' vs ' + hz);
    const pr = Math.max(CH.project(THREE, R, wp(PILE_D, PILE_R + PILE_W * 0.71, FOOT))[0], CH.project(THREE, R, wp(PILE_D - PILE_W * 0.71, PILE_R, FOOT))[0]);
    if (pr > TYPE_LEFT - 16) throw new Error('the pile runs into the type column: ' + pr + ' vs ' + TYPE_LEFT);
    const far = new THREE.Vector3(0, BH - DRAFT, -BB).applyMatrix4(barge.matrixWorld).toArray(), fx0 = CH.project(THREE, R, far)[0];
    const pl = CH.project(THREE, R, wp(PILE_D, PILE_R - PILE_W * 0.71, FOOT))[0];
    console.log('LAYOUT barge far end x ' + fx0.toFixed(0) + ', pile left x ' + pl.toFixed(0) + ', pile right x ' + pr.toFixed(0) + ', type left ' + TYPE_LEFT + ', horizon ' + hz.toFixed(0));
    if (fx0 > pl - 12) throw new Error('the barge end runs behind the pile foot: ' + fx0 + ' vs ' + pl); }
  const shot = await TXT.snapshot(R, { stage: false });
  if (!shot || !shot.ok) throw new Error('the GPU frame came back black: ' + JSON.stringify(shot));

  async function develop(cx, t) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.drawImage(gl, 0, 0, CH.W * 2, CH.H * 2);
    cx.scale(2, 2);
    ['.kick', '.count', '.tx-site', '.src'].forEach((s) => { if (document.querySelector(s)) CH.seat(cx, { sel: s, a: 0.55, fade: 90 }); });
    CH.seat(cx, { sel: '.hook, .dek', a: 0.42, fade: 200 });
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
