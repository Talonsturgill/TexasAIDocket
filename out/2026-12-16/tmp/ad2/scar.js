  /* WHAT REMOVAL LEAVES: a grinder scar the full bar size, abraded asphalt a little lighter and duller than the road,
     ragged where the drum ran out, drum cuts across it and swirl where the operator turned, bead white flecks and
     shreds of thermoplastic the drum missed along the edges. Painted with alpha so the edge itself is ragged. */
  const scarTex = (seed) => CH.canvasTex(THREE, 160, 744, (g, w, h) => {
    const r = CH.rng(seed), mx = 9, my = 16, pts = [];
    for (let y = my; y <= h - my; y += 9) pts.push([mx + (r() - 0.5) * 7 + (r() < 0.1 ? r() * 9 : 0), y]);
    for (let x = mx; x <= w - mx; x += 7) pts.push([x, h - my + (r() - 0.35) * 26]);
    for (let y = h - my; y >= my; y -= 9) pts.push([w - mx + (r() - 0.5) * 7 - (r() < 0.1 ? r() * 9 : 0), y]);
    for (let x = w - mx; x >= mx; x -= 7) pts.push([x, my - (r() - 0.35) * 26]);
    const outline = () => { g.beginPath(); pts.forEach((q, k) => (k ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]))); g.closePath(); };
    g.clearRect(0, 0, w, h); g.save(); outline(); g.fillStyle = '#a0939f'; g.fill(); g.clip();
    for (let i = 0; i < 260; i++) { g.fillStyle = (r() < 0.5 ? 'rgba(78,64,90,' : 'rgba(206,198,204,') + (0.05 + r() * 0.12).toFixed(2) + ')';
      g.beginPath(); g.ellipse(r() * w, r() * h, 6 + r() * 30, 3 + r() * 12, r() * 3.14, 0, 6.28); g.fill(); }
    for (let y = 0; y < h; y += 2 + (r() * 2 | 0)) { g.strokeStyle = (r() < 0.55 ? 'rgba(70,56,84,' : 'rgba(222,214,220,') + (0.05 + r() * 0.1).toFixed(2) + ')';
      g.lineWidth = 0.7 + r() * 0.8; g.beginPath(); g.moveTo(0, y); g.lineTo(w, y + (r() - 0.5) * 3); g.stroke(); }
    for (let i = 0; i < 520; i++) { const cx0 = r() * w, cy0 = r() * h, rad = 12 + r() * 40, a0 = r() * 6.28;
      g.strokeStyle = (r() < 0.5 ? 'rgba(66,52,80,' : 'rgba(226,218,226,') + (0.1 + r() * 0.22).toFixed(2) + ')'; g.lineWidth = 0.6 + r() * 1.2;
      g.beginPath(); g.arc(cx0, cy0, rad, a0, a0 + 0.4 + r() * 1.1); g.stroke(); }
    const edgePt = () => { const k = r(); if (k < 0.38) return [mx + r() * 16, r() * h]; if (k < 0.76) return [w - mx - r() * 16, r() * h];
      if (k < 0.88) return [r() * w, my + r() * 22]; return [r() * w, h - my - r() * 22]; };
    for (let i = 0; i < 26; i++) { const q = edgePt(), n = 5 + (r() * 4 | 0), s0 = 2 + r() * 7; g.fillStyle = 'rgba(240,234,238,' + (0.6 + r() * 0.35).toFixed(2) + ')';
      g.beginPath(); for (let k = 0; k < n; k++) { const an = k / n * 6.28, rr = s0 * (0.5 + r()); k ? g.lineTo(q[0] + Math.cos(an) * rr, q[1] + Math.sin(an) * rr * 1.6) : g.moveTo(q[0] + rr, q[1]); } g.closePath(); g.fill(); }
    for (let i = 0; i < 900; i++) { const q = r() < 0.62 ? edgePt() : [r() * w, r() * h]; g.fillStyle = 'rgba(255,252,255,' + (0.55 + r() * 0.45).toFixed(2) + ')';
      g.beginPath(); g.arc(q[0], q[1], 0.6 + r() * 1.1, 0, 6.28); g.fill(); }
    g.restore(); outline(); g.strokeStyle = 'rgba(58,42,72,0.45)'; g.lineWidth = 2.2; g.stroke();
  });

