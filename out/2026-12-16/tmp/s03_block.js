  /* THE HEAD, at true proportion: two 21.25 by 28 in panels side by side on a 3 in spine, S world px per inch, the top
   * faces foreshortened by cos 30 (the camera stands 30 degrees off plan, south of the tray). Below the panels hang the
   * bracket, the pole stub and the dark lens housing (never the accent). */
  const S = 1.5, PW = 21.25 * S, GAP = 3 * S, HW = (2 * PW + GAP) / 2, K30 = Math.cos(Math.PI / 6), PDV = 28 * S * K30;
  const PX = 88, PY = 118, GX0 = (1080 - COLS * PX) / 2, GY0 = 40;   /* the cell pitch and the first cell corner, world */
  const EDGE = 4.4, POLE_W = 3.4, POLE_L = 53;              /* illustrative: the frame's front face and the pole stub */
  const HOU_W = 13, HOU_T = 6, HOU_B = 24, LENS_R = 5.2;    /* the lens housing under the spine, illustrative size */
  const PL_W = 31, PL_T = 28, PL_B = 48;                    /* the brass grant plate on the pole stub, illustrative size */
  const TRAY_X0 = GX0 - 52, TRAY_X1 = GX0 + COLS * PX + 52, TRAY_Y0 = GY0 - 30, TRAY_Y1 = 3000, T = 8, FILLET = 24;
  const headC = (i, j) => [GX0 + PX / 2 + i * PX, GY0 + 10 + j * PY];   /* world x of the spine, y of the panels' top edge */
  const isGrant = (i, j) => ((ROWS - 1 - j) * COLS + i) < FIG.cameras_grant;
  let drawnGrant = 0, drawnHeads = 0;
  for (let j = 0; j < ROWS; j++) for (let i = 0; i < COLS; i++) { drawnHeads++; if (isGrant(i, j)) drawnGrant++; }
  if (drawnHeads !== FIG.cameras_total) throw new Error("drawn heads " + drawnHeads + " vs FIG " + FIG.cameras_total);
  if (drawnGrant !== FIG.cameras_grant) throw new Error("drawn brass plates " + drawnGrant + " vs FIG " + FIG.cameras_grant);
  if (drawnHeads - drawnGrant !== NOT_GRANT) throw new Error("heads without a plate disagree with the subtraction");

  /* THE CAMERA: a pinhole raised 30 degrees off plan, looking north up the tray. A world point at depth z = D - wy maps
   * to scale s = f / z, screen Y = yH + Hc * s, screen X = XC + (wx - XC) * s. Far rows shrink, near rows swell, and the
   * last row runs off the bottom edge. */
  const W_TOP = TRAY_Y0, W_LAST = headC(0, ROWS - 1)[1] + PDV + EDGE + PL_T, S_TOP = 0.76, S_LAST = 1.27, Y_TOP = 548, XC = 540;
  const D = (S_LAST * W_LAST - S_TOP * W_TOP) / (S_LAST - S_TOP), FOC = S_TOP * (D - W_TOP);
  const Hc = 1.0 * (D - (W_TOP + W_LAST) / 2), YH = Y_TOP - Hc * S_TOP;
  const sAt = wy => FOC / (D - wy);
  const toS = (wx, wy) => { const s = sAt(wy); return [XC + (wx - XC) * s, YH + Hc * s, s]; };
  const toW = (X, Y) => { const s = Math.max(0.05, (Y - YH) / Hc); return [XC + (X - XC) / s, D - FOC / s, s]; };
  const lastPanelBot = toS(0, headC(0, ROWS - 1)[1] + PDV)[1], lastFoot = toS(0, headC(0, ROWS - 1)[1] + PDV + EDGE + POLE_L)[1];
  if (lastPanelBot > 1340) throw new Error("the last row's panels leave the frame: " + lastPanelBot.toFixed(0));
  if (lastFoot < 1350) throw new Error("the last row no longer bleeds off the bottom: " + lastFoot.toFixed(0));
  { const l = toS(headC(0, ROWS - 1)[0] - HW, 0)[0], r = toS(headC(COLS - 1, ROWS - 1)[0] + HW, headC(0, ROWS - 1)[1])[0];
    if (toS(headC(0, ROWS - 1)[0] - HW, headC(0, ROWS - 1)[1])[0] < 16 || r > 1064) throw new Error("an end column leaves the frame"); }
  console.error("FRAME03 grid " + COLS + "x" + ROWS + " heads " + drawnHeads + " brass " + drawnGrant + " plain " + NOT_GRANT + " persp D " + D.toFixed(0) + " f " + FOC.toFixed(0) + " last panel bottom " + lastPanelBot.toFixed(0) + " foot " + lastFoot.toFixed(0));

  /* MATERIALS */
  const BASE = 0, TRAY = 1, WALL = 2, ALU = 3, GLASS = 4, BUS = 5, FACE = 6, SPINE = 7, POLE = 8, HOUSING = 9, LENS = 10, BRASS = 11, RIVET = 12, COLLAR = 13;
  const chamfer = (x, y, hw, hh, c) => Math.max(sdRR(x, y, hw, hh, 0.8), (Math.abs(x) + Math.abs(y) - (hw + hh - c)) * Math.SQRT1_2);
  const FR = 4.2;                                           /* the aluminium frame's width, a thick bevelled rail */
  const probe = (X, Y) => {
    const tx = X - (TRAY_X0 + TRAY_X1) / 2, ty = Y - (TRAY_Y0 + TRAY_Y1) / 2;
    const dTray = sdRR(tx, ty, (TRAY_X1 - TRAY_X0) / 2, (TRAY_Y1 - TRAY_Y0) / 2, 46);
    if (dTray > 0) return [0.35 * F(X / 90, Y / 90, 2) + 0.05 * F(X / 1.5, Y / 1.5, 1), BASE];
    if (dTray > -FILLET) { const u = -dTray / FILLET; return [T * Math.sqrt(1 - (1 - u) * (1 - u)), WALL]; }
    let h = T + 0.05 * F(X / 40, Y / 0.7, 1), m = TRAY;
    const i = Math.round((X - GX0 - PX / 2) / PX), j = Math.floor((Y - GY0) / PY);
    if (i < 0 || i >= COLS || j < 0 || j >= ROWS) return [h, m];
    const c = headC(i, j), x = X - c[0], y = Y - c[1];
    const yb = PDV + EDGE;
    if (Math.abs(x) < POLE_W && y > yb - 2 && y < yb + POLE_L) {
      const r = Math.abs(x) / POLE_W; h = T + 8 + 2.4 * Math.sqrt(1 - r * r); m = POLE;
    }
    if (Math.abs(x) < POLE_W + 1.8 && y > yb + POLE_L - 4 && y < yb + POLE_L) { h = T + 9 + 2.6 * Math.sqrt(clamp(1 - (x / (POLE_W + 1.8)) ** 2, 0, 1)); m = COLLAR; }
    { const hy = y - (yb + (HOU_T + HOU_B) / 2), hh = (HOU_B - HOU_T) / 2, dH = sdRR(x, hy, HOU_W, hh, 5);
      if (dH < 0) { h = dH < -3.2 ? T + 15.2 : T + 12 + 3.2 * Math.sqrt(clamp(1 - ((dH + 3.2) / 3.2) ** 2, 0, 1)); m = HOUSING;
        const dl = Math.hypot(x, hy + 0.5);
        if (dl < LENS_R + 1.1) { h = T + 15.6 + 0.6 * Math.sqrt(clamp(1 - (dl / (LENS_R + 1.1)) ** 2, 0, 1)); m = COLLAR; }
        if (dl < LENS_R) { h = T + 14.6 + 1.2 * Math.sqrt(1 - (dl / LENS_R) ** 2); m = LENS; } } }
    if (isGrant(i, j)) {
      const py = y - (yb + (PL_T + PL_B) / 2), ph = (PL_B - PL_T) / 2, dB = sdRR(x, py, PL_W, ph, 2.6);
      if (dB < 0) {
        h = T + 12.6 + 2.4 * smooth(0, 2.4, -dB) + 0.05 * F(X / 0.6, Y / 0.6, 1); m = BRASS;
        if (Math.abs(dB + 3.4) < 0.5) h -= 0.5;
        const rv = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(s => Math.hypot(x - s[0] * (PL_W - 3.6), py - s[1] * (ph - 3.0)));
        const rmin = Math.min.apply(null, rv);
        if (rmin < 1.5) { h = T + 15.4 + 0.7 * Math.sqrt(1 - (rmin / 1.5) ** 2); m = RIVET; }
      }
    }
    /* the bracket: a stepped arm under the spine standing proud of the tray, so it throws its own short shadow east */
    if (Math.abs(x) < GAP / 2 + 2.4 && y > PDV - 2 && y < yb + HOU_T + 1 && (m === TRAY)) { h = T + 14 + 1.5 * Math.sqrt(clamp(1 - (x / (GAP / 2 + 2.4)) ** 2, 0, 1)); m = SPINE; }
    for (const sgn of [-1, 1]) {
      const px = x - sgn * (GAP / 2 + PW / 2), py = y - PDV / 2, dPan = chamfer(px, py, PW / 2, PDV / 2, 3.4);
      const tilt = 3.2 * (px + PW / 2) / PW;                 /* west edge low, east edge high */
      if (dPan < 0) {
        if (dPan > -FR) {                                    /* the rail: a rounded bevel up from the outer edge and down to the glass */
          const u = -dPan / FR, prof = u < 0.45 ? Math.sin(u / 0.45 * Math.PI / 2) : 1 - 0.35 * smooth(0.6, 1, u);
          h = T + 18 + tilt + 3.2 * prof; m = ALU;
        } else {
          h = T + 19.2 + tilt; m = GLASS;
          const cu = (px + PW / 2 - FR) / (PW - 2 * FR) * 4, cv = (py + PDV / 2 - FR) / (PDV - 2 * FR) * 6;
          const fu = Math.abs(cu - Math.round(cu)), fv = Math.abs(cv - Math.round(cv));
          if ((fu < 0.05 && cu > 0.2 && cu < 3.8) || (fv < 0.06 && cv > 0.2 && cv < 5.8)) { h -= 0.25; m = BUS; }
        }
        return [h, m];
      }
      if (Math.abs(px) < PW / 2 - 1.2 && y >= PDV && y < yb) { h = T + 18 + tilt - 6 * (y - PDV) / EDGE; m = FACE; return [h, m]; }
    }
    return [h, m];
  };
  /* the relief samples the screen: map each pixel back onto the tray, and scale every height by the depth scale there */
  let cX = NaN, cY = NaN, cV = null;
  const at = (X, Y) => { if (X !== cX || Y !== cY) { cX = X; cY = Y; const w = toW(X, Y), v = probe(w[0], w[1]); cV = [v[0] * w[2], v[1]]; } return cV; };

  const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  const sc = (c, k) => [c[0] * k, c[1] * k, c[2] * k];
  const C = {
    base: L("#3b3cb4"), base2: L("#4d4ac4"), tray: L("#7c44d2"), tray2: L("#9150d8"), wall: L("#b07ae8"),
    alu: L("#ece8fc"), face: L("#9c90d4"), glass: L("#14228a"), glass2: L("#2a4cd0"), bus: L("#8c9cec"), spine: L("#c4bcec"),
    pole: L("#2e2856"), housing: L("#2a2552"), lens: L("#141a4a"), collar: L("#9c94cc"),
    brass: L("#f2d628"), brass2: L("#fff27a"), rivet: L("#c9a81c")
  };
  const albedo = (X, Y, m) => {
    const w = toW(X, Y); X = w[0]; Y = w[1];
    switch (m) {
      case BASE: return sc(mix(C.base, C.base2, 0.5 + 0.5 * F(X / 300, Y / 260, 2)), 0.96 + 0.05 * F(X / 2, Y / 2, 1));
      case TRAY: return sc(mix(C.tray, C.tray2, 0.5 + 0.5 * F(X / 220, Y / 300, 2)), 0.96 + 0.035 * F(X / 30, Y / 0.6, 1));
      case WALL: return sc(C.wall, 0.97 + 0.03 * F(X / 30, Y / 0.6, 1));
      case ALU: return sc(C.alu, 0.94 + 0.05 * F(X / 1, Y / 6, 1));
      case FACE: return C.face;
      case GLASS: return mix(C.glass, C.glass2, 0.35 + 0.35 * F(X / 40, Y / 40, 1));
      case BUS: return C.bus;
      case SPINE: return C.spine;
      case POLE: return sc(C.pole, 0.95 + 0.06 * F(X / 0.8, Y / 5, 1));
      case HOUSING: return sc(C.housing, 0.96 + 0.05 * F(X / 2, Y / 2, 1));
      case LENS: return C.lens;
      case COLLAR: return C.collar;
      case BRASS: return mix(C.brass, C.brass2, 0.3 + 0.3 * F(X / 2, Y / 9, 1));
      case RIVET: return C.rivet;
    }
    return C.base;
  };

  TXLOOK.sky2d(cx, { tone: CH.TONE });
  const RL = TXLOOK.reliefLight(CH.TONE);
  const brassRow0 = ROWS - Math.ceil(FIG.cameras_grant / COLS);
  const brassTopY = toS(0, headC(0, brassRow0)[1])[1];
  TXBENCH.relief(cx, { ...RL, x: 0, y: 0, w: 1080, h: 1350, scale: 2,
    height: (X, Y) => at(X, Y)[0], material: (X, Y) => at(X, Y)[1], albedo,
    spec: { [BASE]: [0.12, 10], [TRAY]: [0.25, 14], [WALL]: [0.6, 18], [ALU]: [1.4, 44], [FACE]: [0.6, 20], [GLASS]: [1.9, 70], [BUS]: [0.9, 40],
            [SPINE]: [0.9, 30], [POLE]: [0.5, 22], [HOUSING]: [0.6, 24], [LENS]: [1.6, 80], [BRASS]: [1.8, 45], [RIVET]: [1.4, 40], [COLLAR]: [1.0, 30] },
    keyMask: (X, Y) => 0.7 + 0.3 * smooth(brassTopY - 260, brassTopY + 40, Y),
    ambient: 0.66, diffuse: 1.15, ao: 0.75, aoRadius: 6, shadow: 0.85, softness: 4, castLength: 70, dither: true });

  /* THE KEY'S WARMTH: the low coral key rakes in from the west, warmest on the tray's west half, cooling east */
  { const g = cx.createLinearGradient(0, 0, 1080, 0);
    g.addColorStop(0, "rgba(255,150,120,0.22)"); g.addColorStop(0.55, "rgba(255,150,120,0.08)"); g.addColorStop(1, "rgba(255,150,120,0)");
    cx.save(); cx.globalCompositeOperation = "soft-light"; cx.fillStyle = g; cx.fillRect(0, Y_TOP - 20, 1080, 1350); cx.restore(); }

  /* THE GLASS SHEET: one reflection of the low western key sweeps the whole tray. Each panel shows its own slice of it:
   * the bright streak slides across the glass with the column and down it with the row, strongest at the west and near
   * edge, so the field reads as one sheet of light over 126 tilted panes rather than one painted stripe repeated */
  cx.save(); cx.globalCompositeOperation = "screen";
  for (let j = 0; j < ROWS; j++) for (let i = 0; i < COLS; i++) {
    const c = headC(i, j);
    for (const sgn of [-1, 1]) {
      const wx0 = c[0] + sgn * (GAP / 2 + PW / 2) - PW / 2 + FR, wy0 = c[1] + FR, ww = PW - 2 * FR, wh = PDV - 2 * FR;
      const a = toS(wx0, wy0), b = toS(wx0 + ww, wy0 + wh);
      const gx = (i * 2 + (sgn > 0 ? 1 : 0)) / (2 * COLS - 1), gy = j / (ROWS - 1);
      const st = clamp(0.95 - 1.15 * gx + 0.35 * gy, 0.04, 0.96), k = 0.35 + 0.45 * (1 - gx) * (0.6 + 0.4 * gy);
      const g = cx.createLinearGradient(a[0], a[1], b[0], b[1]);
      g.addColorStop(0, "rgba(255,176,190," + (0.22 * k).toFixed(3) + ")");
      g.addColorStop(clamp(st - 0.16, 0, 1), "rgba(240,160,210," + (0.1 * k).toFixed(3) + ")");
      g.addColorStop(st, "rgba(255,232,214," + (0.95 * k).toFixed(3) + ")");
      g.addColorStop(clamp(st + 0.12, 0, 1), "rgba(240,160,210," + (0.12 * k).toFixed(3) + ")");
      g.addColorStop(1, "rgba(60,80,200,0)");
      cx.fillStyle = g; cx.beginPath();
      const q = [toS(wx0, wy0), toS(wx0 + ww, wy0), toS(wx0 + ww, wy0 + wh), toS(wx0, wy0 + wh)];
      cx.moveTo(q[0][0], q[0][1]); q.slice(1).forEach(p => cx.lineTo(p[0], p[1])); cx.closePath(); cx.fill();
    }
    if (isGrant(i, j)) {
      const yb = c[1] + PDV + EDGE, p0 = toS(c[0] - PL_W + 2, yb + PL_T + 1.4), p1 = toS(c[0] + PL_W - 2, yb + PL_T + 1.4);
      const g = cx.createLinearGradient(p0[0], 0, p1[0], 0);
      g.addColorStop(0, "rgba(255,250,210,0)"); g.addColorStop(0.2, "rgba(255,250,210,0.9)"); g.addColorStop(0.55, "rgba(255,250,210,0.15)"); g.addColorStop(1, "rgba(255,250,210,0)");
      cx.fillStyle = g; cx.fillRect(p0[0], p0[1], p1[0] - p0[0], 2.6 * p0[2]);
    }
  }
  cx.restore();

  /* THE WARM POOL on the grant block: the key's light thrown back off the brass, so the 30 read first in the feed */
  { const mid = toS(XC, headC(0, ROWS - 2)[1] + PDV)[1], g = cx.createRadialGradient(XC, mid, 30, XC, mid, 620);
    g.addColorStop(0, "rgba(255,214,150,0.30)"); g.addColorStop(0.6, "rgba(255,200,150,0.12)"); g.addColorStop(1, "rgba(255,200,150,0)");
    cx.save(); cx.globalCompositeOperation = "soft-light"; cx.fillStyle = g; cx.fillRect(0, brassTopY - 300, 1080, 1350); cx.restore(); }

  /* THE PILLS, from FIG, under the headline on the quiet plate above the tray */
  const hook = document.getElementById("hook"), dek = document.getElementById("dek");
  const lt = document.getElementById("l-total"), lg = document.getElementById("l-grant");
  lt.textContent = FIG.cameras_total + " cameras"; lg.textContent = FIG.cameras_grant + " grant funded";
  const hr = hook.getBoundingClientRect(), dr = dek.getBoundingClientRect();
  lt.style.left = "72px"; lt.style.top = Math.round(hr.bottom + 30) + "px";
  const ltr = lt.getBoundingClientRect();
  lg.style.left = Math.round(ltr.right + 16) + "px"; lg.style.top = lt.style.top;
  const tray0 = toS(XC, TRAY_Y0)[1];
  document.querySelectorAll(".lab").forEach(el => { const r = el.getBoundingClientRect();
    if (r.left < 64 || r.right > 1016 || r.top < 120 || r.bottom > tray0 - 8) throw new Error(el.id + " leaves the quiet plate: " + Math.round(r.bottom) + " vs tray " + Math.round(tray0));
    if (r.right > dr.left - 12 && r.bottom > dr.top && r.top < dr.bottom) throw new Error(el.id + " strikes the dek"); });
  if (hr.right > dr.left - 16 || dr.right > 1016 || dr.bottom > tray0 - 4 || hr.bottom > tray0 - 4) throw new Error("the type band runs into the tray: hook " + Math.round(hr.bottom) + " dek " + Math.round(dr.bottom) + " tray " + Math.round(tray0));
  console.error("FRAME03 type " + JSON.stringify([hr.top, hr.bottom, dr.bottom, tray0].map(Math.round)));

