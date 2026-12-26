<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import { init } from '@@ASSETS@@/js/txthree.js';
import { initKit } from '@@ASSETS@@/js/txkit.js';

const FOV = 22;                       /* a long lens, so the two rows stay nearly true in size across the frame */
const ELEV = 27 * Math.PI / 180;      /* the camera's drop below level */
const YAW = 10 * Math.PI / 180;       /* a little round to the right, so the lit left faces show */
const PITCH_X = 13.5, ROW_Z = 24, GAP = 24, PR = 12.5, PH = 3.2;   /* zigzag pitch, row depth, the step between groups, plinth radius and height (m) */
const FIT_W = 0.9;                    /* the ten plinths' extent across the frame */

window.renderReady = (async () => {
  const TXT = init(THREE);
  const FIG = window.FIG;
  const keys = Object.keys(FIG).sort().join(',');
  if (keys !== 'rural_min_pct,rural_units,units') throw new Error('FIG must carry exactly units, rural_units, rural_min_pct: ' + keys);
  const UNITS = FIG.units, RURAL = FIG.rural_units, MINPCT = FIG.rural_min_pct;
  if (!Number.isInteger(UNITS) || !Number.isInteger(RURAL) || RURAL < 1 || RURAL >= UNITS) throw new Error('bad unit counts ' + UNITS + ' ' + RURAL);
  const share = RURAL / UNITS * 100;
  if (Math.abs(share - MINPCT) > 1e-9) throw new Error('the drawing is meant to sit exactly at the minimum: ' + share + ' vs ' + MINPCT);

  const { K, gl, W } = await CH.boot(THREE, TXT, initKit, { kicker: "Who can apply", counter: "06 / 09", src: "c13 c14", fit: { min: 76, max: 100, maxLines: 2 } });
  const dekEl = document.getElementById('dek');
  const TYPE_BOT = dekEl.getBoundingClientRect().bottom;

  const R = CH.stage(TXT, gl, W, { fov: FOV, near: 1, far: 4000, fog: 0 });
  const rnd = CH.rng(20261225);
  const tex = (w, h, paint, rep) => CH.canvasTex(THREE, w, h, paint, rep);
  const btex = (w, h, paint, rep) => { const t = CH.canvasTex(THREE, w, h, paint, rep); t.colorSpace = THREE.NoColorSpace; return t; };

  /* ---- THE ROOM: the deck's win sweep, a cooler blue floor so caliche and concrete both stand off it ---- */
  TXT.studio(R, Object.assign(CH.studioOpts(), { w: 900, d: 360, h: 260, radius: 60, floor: 0x3d8fdc }));

