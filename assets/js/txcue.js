/* TXCue: a velocity scene acts on its words, never on a timer (December 11th, 2026).
 *
 * The first Texas Velocity run's films were failed by the room on P2, C4, C5 and slideshow detector
 * items 1 and 2 on every film: characters bobbed on fixed periods (2.0 s, 1.3 s, 4.2 s loops) shifted
 * so one peak happened to land near an accent word, the counter read 01 while the voice said 17, a
 * stamp looped 17 times, a planned action never happened on its word. Each was written by hand as
 * Math.sin(t * k). This file is the one way a scene times its acting:
 *
 *   load it with   script src="@@ASSETS@@/js/txcue.js"   (motion_plates.py resolves the token), then
 *     const cue = TXCue.scene(TIMELINE, 3);          // scene 3 of velocity.py timeline's output
 *     window.txMotion = { seconds: cue.hold, frame: async (t) => {
 *       const lift = cue.pose(t, cue.at('seventeen'));   // anticipation, peak on the word, hold, release
 *       arm.setAttribute('transform', `rotate(${-40 * lift})`);
 *       counter.textContent = cue.count(t, cue.at('seventeen'), 0, 17).toFixed(0);  // lands ON the word
 *       eyes.setAttribute('height', 16 * (1 - cue.blink(t)));                   // sparse natural blinks
 *       body.setAttribute('transform', `translate(0 ${cue.breath(t)})`);        // a held character breathes
 *     }};
 *
 * TIMELINE is the JSON `python3 scripts/velocity/velocity.py timeline` writes: every scene's start,
 * hold and every spoken word's time inside that scene, measured on the real voice takes, the same times
 * the Reel's captions and designed effects use. So a pose, a counter and an effect keyed to one word
 * land together.
 */
(function (root) {
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const ease = (x) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
  const norm = (w) => String(w || '').toLowerCase().replace(/[^a-z0-9$%]/g, '');

  function rand(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

  function scene(timeline, n) {
    const sc = (timeline.scenes || []).find((s) => s.n === n);
    if (!sc) throw new Error(`TXCue: scene ${n} is not in the timeline`);
    const words = sc.words || [];
    return {
      n, hold: sc.hold, start: sc.start, words,
      /* the scene-local second the k-th (1-based) occurrence of a word starts */
      at(word, k = 1) {
        const want = norm(word);
        const hits = words.filter((w) => norm(w.w) === want);
        if (hits.length < k) throw new Error(`TXCue: scene ${n} never says ${JSON.stringify(word)}`);
        return hits[k - 1].t;
      },
      end(word, k = 1) {
        const want = norm(word);
        const hits = words.filter((w) => norm(w.w) === want);
        if (hits.length < k) throw new Error(`TXCue: scene ${n} never says ${JSON.stringify(word)}`);
        return hits[k - 1].end;
      },
      /* 0 to 1: a small counter-move (anticipation), the rise peaking ON `at`, a hold, then a release.
         A pose keyed here obeys P2 (peak within 0.1 s of its word) and C5 (anticipation and hold). */
      pose(t, at, o = {}) {
        const ant = o.anticipation ?? 0.1, rise = o.rise ?? 0.14, hold = o.hold ?? 0.9, fall = o.fall ?? 0.35;
        const dip = o.dip ?? 0.12;
        const a0 = at - rise - ant, a1 = at - rise;
        if (t < a0) return 0;
        if (t < a1) return -dip * Math.sin(Math.PI * (t - a0) / ant);
        if (t < at) return ease((t - a1) / rise);
        if (t < at + hold) return 1;
        if (o.keep) return 1;
        return 1 - ease((t - at - hold) / fall);
      },
      /* a value that moves from `from` and lands exactly on `to` at `at` (never after its word) */
      count(t, at, from, to, dur = 0.9) {
        return from + (to - from) * ease((t - (at - dur)) / dur);
      },
      /* 0 to 1 eyelid: blinks 2.8 to 5 s apart, seeded per scene, never periodic */
      blink(t, seed = n * 7919) {
        const r = rand(seed); let at = 0.6 + r() * 1.5;
        while (at < t + 0.2) { if (Math.abs(t - at) < 0.09) return 1 - Math.abs(t - at) / 0.09; at += 2.8 + r() * 2.2; }
        return 0;
      },
      /* a held character breathes: about 2 px over a slow, uneven cycle */
      breath(t, px = 2) { return px * (Math.sin(t * 1.9 + n) * 0.7 + Math.sin(t * 0.83 + 2 * n) * 0.3); },
      /* true while the narrator says this scene's words: a character's mouth never moves on them (C: no lip flap) */
      speaking(t) { return words.some((w) => t >= w.t && t <= w.end); },
    };
  }

  root.TXCue = { scene, ease, clamp };
})(typeof window !== 'undefined' ? window : globalThis);
