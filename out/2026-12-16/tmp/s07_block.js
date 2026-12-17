  /* THE CAMERA. The four counties are seen from the south at an elevation of about 49 degrees, orthographic: the ground
   * plane foreshortens by S = sin(e) north to south, and anything standing up rises C = cos(e) per unit of its height. The
   * plan is TXGeo's Texas Albers fitted to a 1080 x 1800 plan sheet; screen = (X, S * Y). Being an oblique world, the map
   * is held by gazetteer provenance; this script checks every label against its town's own screen point below. */
  const S = 0.75, C = Math.sqrt(1 - S * S), PW = 1080, PH = 1350 / S;
  const toScreen = (p) => [p[0], p[1] * S];

  /* THE GEOGRAPHY: the committed county TopoJSON and the gazetteer's towns, through TXGeo's Texas Albers */
  const topo = await new Promise((res, rej) => { const x = new XMLHttpRequest(); x.open("GET", "@@ASSETS@@/geo/tx-counties.topo.json"); x.onload = () => { try { res(JSON.parse(x.responseText)); } catch (e) { rej(e); } }; x.onerror = () => rej(new Error("county topojson did not load")); x.send(); });
  const counties = TXGeo.counties(topo), state = TXGeo.outline(topo);
  const proj = TXGeo.texasProjection(state, [[0, 0], [PW, PH]]);
  const raw = proj.txRaw;

  /* THE TOWNS: Round Rock (the story's), FIG's seven, Kyle (covered) and Austin (plain). Names only; the gazetteer places them. */
  const KEYS = { "Round Rock": "rr", "Pflugerville": "pf", "Bastrop": "ba", "Taylor": "ta", "Hutto": "hu", "Manor": "ma", "Sunset Valley": "sv", "Elgin": "el", "Kyle": "ky", "Austin": "au" };
  const NEIGH = FIG.neighbour_cities.map(n => { if (!KEYS[n]) throw new Error("no label for " + n); return KEYS[n]; });
  const LL = {}; for (const n in KEYS) LL[KEYS[n]] = TXGeo.place(n);
  const FOUR = ["Williamson", "Travis", "Bastrop", "Hays"];
  /* the scale: Taylor (north) to Kyle (south) spans screen 205 to just above the type, so the four counties bleed left and right */
  const KY_S = ty0 - 84, TA_S = 205;
  { const a = raw(LL.ky), t = raw(LL.ta), z = (KY_S - TA_S) / S / (a[1] - t[1]);
    TXGeo.zoomTo(proj, state, LL.ky, [400, KY_S / S], z);
    const fb = d3.geoPath(proj).bounds({ type: "FeatureCollection", features: counties.features.filter(f => FOUR.indexOf(f.properties.name) >= 0) });
    TXGeo.zoomTo(proj, state, LL.ky, [400 + (548 - (fb[0][0] + fb[1][0]) / 2), KY_S / S], 1);
    const gb = d3.geoPath(proj).bounds({ type: "FeatureCollection", features: counties.features.filter(f => FOUR.indexOf(f.properties.name) >= 0) });
    if (!(gb[0][0] < 0 && gb[1][0] > 1080)) throw new Error("the four counties do not bleed both edges: " + gb.map(p => p.map(Math.round)));
  }
  const P = {}; for (const n in KEYS) P[KEYS[n]] = TXGeo.mark(proj, n);   /* plan points */
  const PS = {}; for (const k in P) PS[k] = toScreen(P[k]);                  /* screen points of the column bases */
  console.error("FRAME07 towns " + JSON.stringify(Object.keys(PS).map(k => [k, PS[k].map(Math.round)])));

  /* THE CORRIDOR, implied by the towns: the line through Georgetown, Round Rock, Austin, Kyle and San Marcos. Never drawn; it
   * only splits the Edwards limestone (west) from the Blackland clay (east). Plan coordinates. */
  const LINE = ["Georgetown", "Round Rock", "Austin", "Kyle", "San Marcos"].map(n => proj(TXGeo.place(n))).sort((a, b) => a[1] - b[1]);
  const lineX = (Y) => { if (Y <= LINE[0][1]) { const a = LINE[0], b = LINE[1]; return a[0] + (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1]); }
    for (let k = 0; k < LINE.length - 1; k++) { const a = LINE[k], b = LINE[k + 1]; if (Y <= b[1]) return a[0] + (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1]); }
    const a = LINE[LINE.length - 2], b = LINE[LINE.length - 1]; return a[0] + (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1]); };

  /* RASTERS at device resolution, in screen space (the plan drawn through the camera's foreshortening) */
  const GW = 2160, GH = 2700, N = GW * GH;
  const vis = counties.features.filter(f => { const b = d3.geoPath(proj).bounds(f); return b[1][0] > -40 && b[0][0] < PW + 40 && b[1][1] > -40 && b[0][1] < PH + 40; });
  const names = vis.map(f => f.properties && f.properties.name);
  for (const nm of FOUR) if (names.indexOf(nm) < 0) throw new Error("county missing from the frame: " + nm);
  const isFour = vis.map(f => FOUR.indexOf(f.properties.name) >= 0);
  const off = (draw) => { const c = document.createElement("canvas"); c.width = GW; c.height = GH; const g = c.getContext("2d"); g.setTransform(2, 0, 0, 2 * S, 0, 0); draw(g); return g.getImageData(0, 0, GW, GH).data; };
  const mIds = off(g => vis.forEach((f, k) => { g.fillStyle = "rgb(" + ((k + 1) & 255) + "," + ((k + 1) >> 8) + ",0)"; g.beginPath(); d3.geoPath(proj, g)(f); g.fill(); }));
  const mSeam = off(g => { g.strokeStyle = "#fff"; g.lineWidth = 2.4; g.lineJoin = "round"; g.beginPath(); d3.geoPath(proj, g)(TXGeo.borders(topo)); g.stroke(); });
  const mRiv = off(g => { g.strokeStyle = "#fff"; g.lineJoin = "round"; g.lineCap = "round"; g.lineWidth = 4.8; g.beginPath(); d3.geoPath(proj, g)(TXGeo.river("Colorado River")); g.stroke(); });

  const FOURM = new Float32Array(N), CID = new Int32Array(N), SEAM = new Float32Array(N), RIV = new Float32Array(N);
  let four = 0;
  for (let q = 0; q < N; q++) {
    const a = mIds[q * 4 + 3], id = a > 127 ? (mIds[q * 4] + 256 * mIds[q * 4 + 1]) : 0;
    CID[q] = id; FOURM[q] = id && isFour[id - 1] ? 1 : 0; four += FOURM[q];
    SEAM[q] = mSeam[q * 4 + 3] / 255; RIV[q] = mRiv[q * 4 + 3] / 255;
  }
  function blur(src, r) {
    const tmp = new Float32Array(N), o = new Float32Array(N);
    for (let y = 0; y < GH; y++) { let s = 0; const b = y * GW;
      for (let x = -r; x <= r; x++) s += src[b + clamp(x, 0, GW - 1)];
      for (let x = 0; x < GW; x++) { tmp[b + x] = s / (2 * r + 1); s += src[b + Math.min(GW - 1, x + r + 1)] - src[b + Math.max(0, x - r)]; } }
    for (let x = 0; x < GW; x++) { let s = 0;
      for (let y = -r; y <= r; y++) s += tmp[clamp(y, 0, GH - 1) * GW + x];
      for (let y = 0; y < GH; y++) { o[y * GW + x] = s / (2 * r + 1); s += tmp[Math.min(GH - 1, y + r + 1) * GW + x] - tmp[Math.max(0, y - r) * GW + x]; } }
    return o;
  }
  const RAISE = blur(blur(FOURM, 4), 4), SEAMw = blur(SEAM, 4), SEAMb = blur(SEAM, 1), RIVb = blur(RIV, 2);
  console.error("FRAME07 counties " + vis.length + ", four-county share " + (four / N).toFixed(3));

  /* THE COLUMNS, in world units (css px of plan; heights rise C per unit on screen). The seven share one chalk finish and
   * one height; Round Rock's is taller, polished, on a stepped plinth with a capital; Kyle's chalk column wears a navy
   * plum sleeve over its top. Every raised neighbour is one of FIG.neighbour_cities, counted against FIG. */
  const COL = {}; let raisedNeighbours = 0;
  const SEVEN_H = 86, RR_H = 150;
  COL.rr = { r: 20, foot: 40, h: RR_H, kind: "rr",
    drums: [{ z0: 0, z1: 7, r: 36, m: "plinth", bev: 2.4 }, { z0: 7, z1: 13, r: 29, m: "plinth", bev: 1.6 }, { z0: 13, z1: RR_H - 9, r: 20, m: "honed", bev: 0.8, flute: true }, { z0: RR_H - 9, z1: RR_H, r: 25, m: "honed", bev: 1.1 }] };
  for (const k of NEIGH) { COL[k] = { r: 14, foot: 22, h: SEVEN_H, kind: "col", drums: [{ z0: 0, z1: SEVEN_H, r: 14, m: "chalk", bev: 3.2 }] }; raisedNeighbours++; }
  COL.ky = { r: 14, foot: 22, h: SEVEN_H + 4, kind: "sleeve", drums: [{ z0: 0, z1: SEVEN_H, r: 14, m: "chalk", bev: 3.2 }, { z0: SEVEN_H - 36, z1: SEVEN_H + 4, r: 16.2, m: "sleeve", bev: 4.5 }] };
  COL.au = { r: 10, foot: 15, h: 0, kind: "inlay", drums: [] };
  if (raisedNeighbours !== FIG.neighbour_count) throw new Error("drew " + raisedNeighbours + " neighbour columns, FIG says " + FIG.neighbour_count);
  const standing = Object.keys(COL).filter(k => COL[k].kind === "col");
  if (standing.length !== FIG.neighbour_count) throw new Error("chalk columns are not FIG's neighbours");
  if (!(COL.rr.h > 1.5 * SEVEN_H)) throw new Error("Round Rock's column must stand clearly tallest");

  /* HEIGHT AND MATERIAL, css px out of the bench, in screen space; plan coordinates for every field that lives on the ground */
  const BEY = 1, LIME = 2, CLAY = 3, SEAMM = 4, WALL = 5, RIVER = 6, STONE = 7, STONEC = 8, SLEEVE = 9, INLAY = 10, BEYSEAM = 11;
  const BASE = 14;
  const cOff = (id) => (((id * 2654435761) >>> 0) % 1000) / 1000;
  const HB = new Float32Array(N), MT = new Uint8Array(N), WEST = new Float32Array(N);
  const twAt = (X, Y) => { const dx = Math.max(0, tx0 - 30 - X, X - tx1 - 30), dy = Math.max(0, ty0 - 30 - Y, Y - ty1 - 30); return 1 - smooth(0, 140, Math.hypot(dx, dy)); };
  const PK = Object.keys(COL);
  const FR = [".kick", ".count"].map(q => document.querySelector(q)).filter(Boolean).map(e => e.getBoundingClientRect());
  const fwAt = (X, Y) => { let v = 0; for (const r of FR) { const dx = Math.max(0, r.left - 24 - X, X - r.right - 24), dy = Math.max(0, r.top - 24 - Y, Y - r.bottom - 24); v = Math.max(v, 1 - smooth(0, 60, Math.hypot(dx, dy))); } return v; };
  for (let j = 0; j < GH; j++) for (let i = 0; i < GW; i++) {
    const q = j * GW + i, X = (i + 0.5) / 2, Y = (j + 0.5) / 2, Yp = Y / S;
    const t = smooth(0.05, 0.85, RAISE[q]), id = CID[q], tw = twAt(X, Y);
    const w = smooth(-3, 3, lineX(Yp) + 26 * F(X / 110, Yp / 110, 3) + 6 * F(X / 14, Yp / 14, 2) - X); WEST[q] = w;
    let h, m;
    let hb = 4 + 1.6 * cOff(id + 11) * (1 - 0.5 * tw) + (1 - 0.6 * tw) * (0.6 * F(X / 50, Yp / 50, 3) + 0.16 * F(X / 4, Yp / 11, 1)) + 0.06 * F(X / 2, Yp / 2, 1);
    let mb = BEY;
    if (SEAMw[q] > 0.03) { hb -= (2.4 - 1.2 * tw) * smooth(0.03, 0.5, SEAMw[q]); if (SEAMb[q] > 0.4) mb = BEYSEAM; }
    if (RIVb[q] > 0.05) { hb -= 1.8 * Math.min(1, RIVb[q] * 1.4); if (RIVb[q] > 0.35) mb = RIVER; }
    if (t < 0.02) { h = hb; m = mb; }
    else {
      const hv = 4.4 * (0.5 + 0.5 * F(X / 70, Yp / 70, 4)), hs = Math.floor(hv / 1.1) * 1.1, hf = hv / 1.1 - Math.floor(hv / 1.1);
      const hills = (1 - fwAt(X, Y)) * (hs + 1.1 * smooth(0.8, 1, hf) + 0.12 * F(X / 6, Yp / 6, 1));
      const prairie = 0.45 * F(X / 80, Yp / 80, 2) + 0.18 * F(X / 7, Yp / 22, 1);
      let top = BASE + 2.2 * cOff(id) + w * (hills + 2.6) + (1 - w) * prairie + 0.07 * F(X / 1.4, Yp / 1.4, 1);
      h = hb + (top - hb) * Math.sqrt(t * (2 - t));
      m = t < 0.7 ? WALL : (w > 0.5 ? LIME : CLAY);
      const sw = SEAMw[q]; if (sw > 0.03 && t > 0.6) { h -= 3.4 * smooth(0.03, 0.5, sw); if (SEAMb[q] > 0.4) m = SEAMM; }
      const rv = RIVb[q]; if (rv > 0.05 && t > 0.6) { h -= 3.0 * Math.min(1, rv * 1.4); if (rv > 0.35) m = RIVER; }
    }
    /* each column's footprint: a full-height disc (it throws the long cast; the standing shaft is drawn over it), a dressed
     * collar round it where it meets the ground; Austin a flush inlay */
    for (const k of PK) {
      const c = COL[k], p = P[k], dp = Math.hypot(X - p[0], Yp - p[1]);
      if (dp >= c.foot) continue;
      const ground = BASE + 1;
      if (c.kind === "inlay") {
        if (dp < c.r) { h = ground - 0.2 + 0.4 * Math.sqrt(1 - (dp / c.r) ** 2) + 0.08 * F(X / 1.5, Yp / 1.5, 1); m = INLAY; }
        else { const u = (dp - c.r) / (c.foot - c.r); h = ground - 1.6 * Math.sin(u * Math.PI); m = STONEC; }
        continue;
      }
      const rr = c.drums[0].r;
      if (dp < rr) { h = ground + c.h * C; m = c.kind === "sleeve" ? SLEEVE : STONE; }
      else { const u = (dp - rr) / (c.foot - rr); h = ground + 3 * Math.sqrt(Math.max(0, 1 - u * u)); m = STONEC; }
    }
    HB[q] = h; MT[q] = m;
  }
  const idx = (X, Y) => clamp(Math.floor(Y * 2), 0, GH - 1) * GW + clamp(Math.floor(X * 2), 0, GW - 1);

  /* COLOUR. Chalk limestone west, plum Blackland clay east, each county its own shade; the plinth a deep violet; the river a
   * cool blue. */
  const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  const sc = (c, k) => [c[0] * k, c[1] * k, c[2] * k];
  const LIMES = ["#f8e2bc", "#f4dbb2", "#fbe6c6", "#f0d6a8"].map(c => L(c));
  const CLAYS = ["#8e3f5e", "#9a4a52", "#86405f", "#a3505a"].map(c => L(c));
  const BY1 = L("#5b4bb0"), BY2 = L("#7a5cc4"), BYS = L("#3e3488"), SEAMC = L("#3c2350"), WALLC = L("#6a3a6a");
  const RI1 = L("#3b86e8"), RI2 = L("#7cc0f6"), ST1 = L("#fbead0"), ST2 = L("#ecd3ac"), SLV = L("#2c2a5a"), SLV2 = L("#41386e");
  const CALM = L("#4f3f9e");
  const albedo = (X, Y, m) => {
    const q = idx(X, Y), id = CID[q] || 1, k = ((id * 2654435761) >>> 0) % 4, tw = twAt(X, Y), Yp = Y / S;
    if (m === LIME || m === CLAY || m === WALL || m === SEAMM) {
      const w = WEST[q];
      let c = mix(sc(CLAYS[k], 0.94 + 0.12 * cOff(id + 5)), sc(LIMES[k], 0.96 + 0.06 * cOff(id + 5)), w);
      const grain = 0.9 + 0.06 * F(X / 3, Yp / 3, 2) + w * 0.05 * F(X / 18, Yp / 18, 2) + (1 - w) * 0.05 * F(X / 2, Yp / 14, 1);
      c = sc(c, grain);
      if (m === WALL) c = mix(c, WALLC, 0.45);
      if (m === SEAMM) c = mix(c, SEAMC, 0.6);
      return c;
    }
    if (m === BEY || m === BEYSEAM) { let c = mix(BY1, BY2, 0.3 * cOff(id + 2) + 0.35 + 0.35 * F(X / 160, Yp / 140, 2)); c = mix(c, CALM, 0.5 * tw); if (m === BEYSEAM) c = mix(c, BYS, 0.55); return sc(c, 0.96 + 0.05 * F(X / 3, Yp / 3, 1)); }
    if (m === RIVER) return sc(mix(RI1, RI2, 0.5 + 0.5 * F(X / 20, Yp / 20, 1)), 0.95);
    if (m === STONE || m === INLAY) return sc(mix(ST1, ST2, 0.5 + 0.5 * F(X / 2.5, Yp / 2.5, 2)), 1.12);
    if (m === STONEC) return sc(mix(ST1, ST2, 0.8), 1.0);
    if (m === SLEEVE) return sc(mix(SLV, SLV2, 0.5 + 0.5 * F(X * 1.2, Yp * 1.2, 1)), 1);
    return BY1;
  };

  TXLOOK.sky2d(cx, { tone: CH.TONE });
  const RL = TXLOOK.reliefLight(CH.TONE);
  const AMB = 0.58, DIF = 1.05;
  TXBENCH.relief(cx, { ...RL, x: 0, y: 0, w: 1080, h: 1350, scale: 2,
    height: (X, Y) => HB[idx(X, Y)], material: (X, Y) => MT[idx(X, Y)], albedo,
    spec: { [BEY]: [0.05, 8], [BEYSEAM]: [0.03, 6], [LIME]: [0.08, 10], [CLAY]: [0.12, 12], [WALL]: [0.05, 8], [SEAMM]: [0.02, 4], [RIVER]: [0.7, 40], [STONE]: [0.3, 18], [STONEC]: [0.2, 14], [INLAY]: [0.2, 16], [SLEEVE]: [0.04, 6] },
    ambient: AMB, diffuse: DIF, ao: 0.8, aoRadius: 8, shadow: 0.82, softness: 3, castLength: 520, dither: true, visBlur: 1 });

  /* DISTANCE: a thin rose-violet air over the far (north) ground */
  { const sky = TXLOOK.palette(CH.TONE).skyMid, g = cx.createLinearGradient(0, 0, 0, 300);
    g.addColorStop(0, sky); g.addColorStop(1, "rgba(0,0,0,0)");
    cx.save(); cx.globalAlpha = 0.2; cx.fillStyle = g; cx.fillRect(0, 0, 1080, 300); cx.restore(); }

  /* THE STANDING COLUMNS, shaded per pixel under the same key and ambient as the bench. World axes: east, north, up. The
   * bench's key (screen x right, y down, z up) becomes east = Lx, north = -Ly. */
  const dk = TXDECK.deck(), az = dk.light.az * Math.PI / 180, el = dk.light.el * Math.PI / 180;
  const LW = [Math.sin(az) * Math.cos(el), Math.cos(az) * Math.cos(el), Math.sin(el)];
  const VW = [0, -C, S];
  const HW = (() => { const h = [LW[0] + VW[0], LW[1] + VW[1], LW[2] + VW[2]], l = Math.hypot(h[0], h[1], h[2]); return h.map(v => v / l); })();
  const kC = RL.keyColor, aC = RL.ambColor, BOUNCE = L("#7a4fa8");
  const MAT = {
    chalk:  { a1: L("#eee6d8"), a2: L("#dcd2c2"), spec: [0.06, 8], tooth: 0.09, bed: 0.06 },
    honed:  { a1: L("#fff0d6"), a2: L("#f3dcb8"), spec: [0.42, 46], tooth: 0.035, bed: 0.03 },
    plinth: { a1: L("#d9b48e"), a2: L("#c59a78"), spec: [0.18, 22], tooth: 0.06, bed: 0 },
    sleeve: { a1: L("#2e2b62"), a2: L("#463a78"), spec: [0.05, 5], tooth: 0.12, bed: 0 }
  };
  function shadeAt(mat, n, u, z, aoZ) {
    const M = MAT[mat];
    let a = mix(M.a1, M.a2, 0.5 + 0.5 * F(u / 9, z / 9, 2));
    let g = 1 + M.tooth * F(u / 1.6, z / 1.6, 2);
    if (M.bed) g *= 1 - M.bed * smooth(0.7, 1, 0.5 + 0.5 * Math.sin(z * 0.42 + 2.2 * F(u / 24, z / 30, 2)));
    a = sc(a, g);
    const lam = Math.max(0, n[0] * LW[0] + n[1] * LW[1] + n[2] * LW[2]);
    const sky = 0.62 + 0.38 * n[2], ao = 0.55 + 0.45 * smooth(0, 14, aoZ);
    const sp = M.spec[0] * Math.pow(Math.max(0, n[0] * HW[0] + n[1] * HW[1] + n[2] * HW[2]), M.spec[1]);
    const bounce = 0.16 * Math.max(0, -n[1]) * (1 - smooth(0, 40, aoZ));
    const out = [0, 0, 0];
    for (let c = 0; c < 3; c++) { let v = a[c] * (AMB * sky * ao * aC[c] + DIF * lam * kC[c] + bounce * BOUNCE[c]) + sp * kC[c]; v = v / (1 + v * 0.35); out[c] = Math.pow(Math.max(0, Math.min(1, v)), 1 / 2.2); }
    return out;
  }
  /* one sample: the frontmost drum surface at screen (x, y), or null */
  function sample(col, bx, by, x, y) {
    const dx = x - bx;
    for (let d = col.drums.length - 1; d >= 0; d--) {
      const D = col.drums[d], r = D.r;
      /* the cap at z1 */
      const E = dx, Nn = (by - C * D.z1 - y) / S, rho = Math.hypot(E, Nn);
      if (rho <= r) {
        const b = D.bev, t = rho > r - b ? (rho - (r - b)) / b : 0, beta = t * 1.25, ux = rho > 0 ? E / rho : 0, uy = rho > 0 ? Nn / rho : 0;
        const n = [Math.sin(beta) * ux, Math.sin(beta) * uy, Math.cos(beta)];
        let c = shadeAt(D.m, n, E, Nn + 300, D.z1);
        if (D.m === "chalk" || D.m === "honed") { const ring = Math.abs(rho - 0.6 * r); if (ring < 0.7) c = sc(c, 0.86); }
        return c;
      }
      /* the front of the side */
      if (Math.abs(dx) <= r) {
        const rs = Math.sqrt(r * r - dx * dx), z = (by + S * rs - y) / C;
        if (z >= D.z0 && z <= D.z1) {
          let ex = dx / r, ny = -rs / r;
          const phi = Math.atan2(ny, ex);
          if (D.flute) { const f = Math.sin(phi * 16); ex += 0.16 * f * -Math.sin(phi); ny += 0.16 * f * Math.cos(phi); }
          if (D.m === "sleeve") { const f = Math.sin(phi * 11 + 0.08 * z) * smooth(D.z0, D.z0 + 30, z); ex += 0.22 * f * -Math.sin(phi); ny += 0.22 * f * Math.cos(phi); }
          /* the arris at the top of the side rounds into the cap */
          const tb = smooth(D.z1 - D.bev, D.z1, z) * 0.9;
          let n = [ex * Math.cos(tb), ny * Math.cos(tb), Math.sin(tb)]; const nl = Math.hypot(n[0], n[1], n[2]); n = n.map(v => v / nl);
          let c = shadeAt(D.m, n, r * phi, z, z);
          if (D.m === "sleeve" && z < D.z0 + 1.6) c = sc(c, 0.7);   /* the hem's own shadow line */
          return c;
        }
      }
    }
    return null;
  }
  const order = PK.filter(k => COL[k].drums.length).sort((a, b) => PS[a][1] - PS[b][1]);
  const ov = document.createElement("canvas"); ov.width = GW; ov.height = GH;
  const og = ov.getContext("2d"), oimg = og.createImageData(GW, GH), od = oimg.data;
  const COLBOX = {};
  for (const k of order) {
    const col = COL[k], [bx, by] = PS[k], R = Math.max(...col.drums.map(D => D.r)), top = by - C * col.h - R * S;
    COLBOX[k] = [bx - R, top, bx + R, by + R * S];
    for (let j = Math.floor(top * 2) - 2; j <= Math.ceil((by + R * S) * 2) + 2; j++) for (let i = Math.floor((bx - R) * 2) - 2; i <= Math.ceil((bx + R) * 2) + 2; i++) {
      if (i < 0 || j < 0 || i >= GW || j >= GH) continue;
      let acc = [0, 0, 0], hits = 0;
      for (const [sx, sy] of [[0.25, 0.25], [0.75, 0.25], [0.25, 0.75], [0.75, 0.75]]) {
        const c = sample(col, bx, by, (i + sx) / 2, (j + sy) / 2);
        if (c) { acc[0] += c[0]; acc[1] += c[1]; acc[2] += c[2]; hits++; }
      }
      if (!hits) continue;
      const q = (j * GW + i) * 4, al = hits / 4, pa = od[q + 3] / 255;
      for (let c = 0; c < 3; c++) od[q + c] = 255 * (acc[c] / hits * al) + od[q + c] * (1 - al);
      od[q + 3] = 255 * (al + pa * (1 - al));
    }
  }
  /* od holds colour premultiplied by alpha; unpremultiply for putImageData */
  for (let q = 0; q < od.length; q += 4) if (od[q + 3] > 0 && od[q + 3] < 255) { const a = od[q + 3] / 255; od[q] = od[q] / a; od[q + 1] = od[q + 1] / a; od[q + 2] = od[q + 2] / a; }
  og.putImageData(oimg, 0, 0);
  cx.drawImage(ov, 0, 0, 1080, 1350);

  /* LABELS: each pill beside the top of its own column (Austin beside its inlay), tried round it until it clears every
   * other pill, every column and the type; then measured against the town's own screen point */
  const placed = [];
  const hit = (a, b) => !(a[2] < b[0] || a[0] > b[2] || a[3] < b[1] || a[1] > b[3]);
  const ORDER = ["rr", "ky", "au", "sv", "pf", "hu", "ta", "ma", "el", "ba"];
  const pins = Object.keys(COLBOX).map(k => COLBOX[k]).concat([[PS.au[0] - 15, PS.au[1] - 12, PS.au[0] + 15, PS.au[1] + 12]]);
  for (const k of ORDER) {
    const el = document.getElementById("l-" + k), r = el.getBoundingClientRect(), W = r.width, H = r.height;
    const box = COLBOX[k] || [PS.au[0] - 15, PS.au[1] - 12, PS.au[0] + 15, PS.au[1] + 12];
    const a = [(box[0] + box[2]) / 2, box[1] + 14], g = (box[2] - box[0]) / 2 + 8;
    const tries = [[-g - W, -H / 2], [g, -H / 2], [-W / 2, -H - 14], [-g - W, -H - 4], [g, -H - 4], [-g - W, 8], [g, 8]];
    let ok = null;
    for (const [dx, dy] of tries) {
      const b = [a[0] + dx, a[1] + dy, a[0] + dx + W, a[1] + dy + H];
      if (b[0] < 64 || b[2] > 1016 || b[1] < 136 || b[3] > ty0 - 12) continue;
      if (placed.some(o => hit(b, [o[0] - 6, o[1] - 6, o[2] + 6, o[3] + 6]))) continue;
      if (pins.some(o => hit(b, [o[0] - 3, o[1] - 3, o[2] + 3, o[3] + 3]))) continue;
      ok = b; break;
    }
    if (!ok) throw new Error("no clear seat for the " + k + " label at " + a.map(Math.round));
    el.style.left = Math.round(ok[0]) + "px"; el.style.top = Math.round(ok[1]) + "px"; placed.push(ok);
    /* the town's ground point to the pill, through the column it stands on */
    const p = PS[k], gap = Math.hypot(Math.max(0, ok[0] - box[2], box[0] - ok[2]), Math.max(0, ok[1] - box[3], box[1] - ok[3]));
    if (gap > 30) throw new Error(k + " label sits " + gap.toFixed(0) + " px from its column");
    if (Math.abs((box[0] + box[2]) / 2 - p[0]) > 0.5 || box[3] < p[1]) throw new Error(k + " column is not standing on its town");
  }

