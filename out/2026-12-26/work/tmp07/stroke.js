  /* THE PENCIL STROKE on the city row: one loose wide graphite pass laid over the printed row, which stays printed beneath */
  const CITY = rows[ROWS - 1];
  const STROKE = [0.445, 0.95];   /* from just right of the City label slot (SLOT ends 0.43) out past the amount */
  if (STROKE[0] <= SLOT[1]) throw new Error('the pencil stroke must start clear of the label slot');
  const stroke = (g, w, h, mode) => {
    const r = CH.rng(404), y = (CITY.top + CITY.h * 0.5) * h, x0 = STROKE[0] * w, x1 = STROKE[1] * w, rh = CITY.h * h;
    const at = (t, dy) => [x0 + t * (x1 - x0), y + rh * 0.10 - t * rh * 0.22 + rh * 0.05 * Math.sin(t * 5.1 + 0.4) + dy];   /* a slight rise and a hand's wobble */
    const col = (a) => mode === 'map' ? 'rgba(52,56,70,' + a + ')' : mode === 'rough' ? 'rgba(70,70,70,' + Math.min(1, a * 1.6) + ')' : mode === 'metal' ? 'rgba(175,175,175,' + Math.min(1, a * 1.6) + ')' : 'rgba(255,255,255,' + a * 0.6 + ')';
    /* the pass is built from many parallel graphite threads, so the paper tooth breaks it and the print reads through */
    const THR = 34, WID = rh * 0.42;
    for (let k = 0; k < THR; k++) {
      const off = (k / (THR - 1) - 0.5) * WID, edge = 1 - Math.pow(Math.abs(off) / (WID / 2), 2.2), a0 = (0.16 + 0.22 * edge) * (0.75 + 0.5 * r());
      const ts = 0.0 + r() * 0.03 + Math.abs(off) / WID * 0.05, te = 1 - r() * 0.03 - Math.abs(off) / WID * 0.08;
      g.lineCap = 'round'; g.lineWidth = 2.2 + r() * 2.5;
      let prev = at(ts, off);
      for (let s = 1; s <= 60; s++) { const t = ts + (te - ts) * s / 60, p = at(t, off + (r() - 0.5) * 2.2), u = s / 60;
        const press = Math.pow(Math.sin(Math.PI * Math.min(1, u * 1.08)), 0.35);
        if (r() > 0.08) { g.strokeStyle = col((a0 * press).toFixed(3)); g.beginPath(); g.moveTo(prev[0], prev[1]); g.lineTo(p[0], p[1]); g.stroke(); }
        prev = p; } }
    if (mode === 'map') {   /* the tooth: fibre flecks left bare along the run */
      for (let i = 0; i < 2600; i++) { const t = r(), p = at(t, (r() - 0.5) * WID); g.fillStyle = 'rgba(250,245,234,' + (0.15 + r() * 0.3) + ')'; g.fillRect(p[0], p[1], 2 + r() * 6, 1); }
    }
  };
