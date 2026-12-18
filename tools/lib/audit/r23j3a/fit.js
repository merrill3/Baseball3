// R2.3j3a: the offline fits of the depth link, on one point's engine cache and its terms (point.js). Measuring only.
//   node fit.js map ENGINE MLB_JSON OUT_JSON        the depth table: the engine's timing quantiles against MLB's depth quantiles
//   node fit.js pull ENGINE MAP_JSON [--sprayLA=free|v] [--json=F]   SWING.depthPull's 6 knots (and sprayLA if free)
//   node fit.js loss ENGINE MAP_JSON PULL_JSON [--lateLoss=0.47] [--json=F]   SWING.depthLoss's 5 free knots (1 out front)
// Every ball in play is replayed in place: its terms (tweak.js) give the pull formula and the exit speed apart from the parts being
// fitted, so a ball's direction becomes  pull - byTime - sprayLA0 x liftC + sprayLA x liftC + depthPull(depth)  (degrees toward the
// opposite field, at launch) and its landing direction moves by as much (the flight's own turn kept from the point); its exit speed
// becomes  (ev - nEv) / (time x dLoss) x time' x dLoss' + nEv. The balls, launch angles and counts stay the point's: a fit is then
// checked on real seasons (run.sh). Claude's defaults: the targets are MLB's fly balls (25-50 deg) by MLB's depth fifths (j1 244 (c));
// direction: the squared gaps of the opposite and pulled shares (points); speed: the squared EV gaps (mph) by fifth plus the squared
// gap of the opposite fly balls' 100+ share (points); Nelder-Mead from a few starts.
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('../cache');

const MLB_EDGES = [-1.73, 25.62, 29.3, 32.78, 37.1, 67.59];
const T_OPPO = [0.770, 0.509, 0.302, 0.135, 0.049], T_PULL = [0.029, 0.096, 0.210, 0.398, 0.684];
const T_EV = [85.0, 88.6, 91.1, 93.3, 90.9], T_O100 = 0.080, T_OPPO_ALL = 0.351;
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const fin = Number.isFinite;
const knots = (xs, ys, x) => { if (x <= xs[0]) return ys[0]; const n = xs.length - 1; if (x >= xs[n]) return ys[n]; let i = 1; while (xs[i] < x) i++; return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]); };

async function balls(dir) {
  const L = fs.readFileSync(path.join(dir, 'terms.tsv'), 'utf8').trim().split('\n');
  const H = L[0].split('\t');
  const T = L.slice(1).map((l) => { const v = l.split('\t'), o = {}; H.forEach((k, i) => { o[k] = ['stand', 'res', 'type'].includes(k) ? v[i] : v[i] === '' ? null : Number(v[i]); }); return o; });
  const tune = JSON.parse(fs.readFileSync(path.join(dir, 'tune.json'), 'utf8'));
  const out = []; let at = 0, miss = 0;
  await cache.each(dir, (r) => {
    if (!r.inplay) return;
    const t = T[at];
    if (!t || Math.abs(t.ev - r.launch_speed) > 0.051 || Math.abs(t.la - r.launch_angle) > 0.051) { miss++; return; }
    at++;
    const sp = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : fin(r.spray) ? r.spray : null; // the landing direction, as flydir.js
    if (r.bunt || sp === null) return;
    const land = r.stand === 'L' ? sp : -sp; // toward the pull side
    t.off = land + t.pull; t.hr = r.events === 'home_run' ? 1 : 0;
    if (t.la >= 25 && t.la <= 50) out.push(t); // every measure here reads fly balls only
  }, { cols: ['inplay', 'bunt', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'stand', 'events', 'spray'] });
  process.stderr.write('fit.js: ' + out.length + ' balls in play matched (' + at + ' of ' + T.length + ' terms; ' + miss + ' rows skipped)\n');
  return { B: out, tune, tmAll: T.map((t) => t.tm).filter(fin) };
}

function nm(f, x0, step, iters) {
  const n = x0.length; let P = [x0.slice()];
  for (let i = 0; i < n; i++) { const x = x0.slice(); x[i] += step[i]; P.push(x); }
  let F = P.map(f);
  for (let it = 0; it < iters; it++) {
    const idx = F.map((v, i) => i).sort((a, b) => F[a] - F[b]); P = idx.map((i) => P[i]); F = idx.map((i) => F[i]);
    const c = Array(n).fill(0); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[j] += P[i][j] / n;
    const at = (t) => c.map((v, j) => v + t * (P[n][j] - v));
    const xr = at(-1), fr = f(xr);
    if (fr < F[0]) { const xe = at(-2), fe = f(xe); if (fe < fr) { P[n] = xe; F[n] = fe; } else { P[n] = xr; F[n] = fr; } }
    else if (fr < F[n - 1]) { P[n] = xr; F[n] = fr; }
    else { const xc = at(0.5), fc = f(xc); if (fc < F[n]) { P[n] = xc; F[n] = fc; } else { for (let i = 1; i <= n; i++) { P[i] = P[i].map((v, j) => P[0][j] + 0.5 * (v - P[0][j])); F[i] = f(P[i]); } } }
  }
  const i = F.indexOf(Math.min(...F)); return { x: P[i], f: F[i] };
}

// the measures at a setting: { map, pull: {at, deg} | null, sprayLA, loss: {at, mul} | null, lateLoss }
function measure(B, tune, s) {
  const S0 = tune.SWING, la0 = S0.sprayLA, ll0 = S0.lateLoss;
  const bins = MLB_EDGES.slice(0, 5).map(() => ({ n: 0, o: 0, p: 0, ev: 0 }));
  let nf = 0, no = 0, n100 = 0;
  for (const b of B) {
    if (b.la < 25 || b.la > 50) continue;
    const depth = s.map ? knots(s.map.tm, s.map.depth, b.tm) : b.depth;
    const byT = s.pull && depth !== null ? knots(s.pull.at, s.pull.deg, depth) : b.byTime;
    const pull = b.pull - b.byTime - la0 * b.liftC + s.sprayLA * b.liftC + byT;
    const land = -pull + b.off, dir = land > 15 ? 0 : land < -15 ? 2 : 1;
    const t0 = 1 - b.tl * (b.late ? 1 + ll0 : 1), t1 = 1 - b.tl * (b.late ? 1 + s.lateLoss : 1);
    const d1 = s.loss && depth !== null ? knots(s.loss.at, s.loss.mul, depth) : 1;
    const ev = (b.ev - b.nEv) / (t0 * b.dLoss) * t1 * d1 + b.nEv;
    nf++; if (dir === 2) { no++; if (ev >= 100) n100++; }
    if (depth === null) continue;
    let i = 0; while (i < 4 && depth >= MLB_EDGES[i + 1]) i++;
    const x = bins[i]; x.n++; x.ev += ev; if (dir === 2) x.o++; if (dir === 0) x.p++;
  }
  const N = bins.reduce((a, x) => a + x.n, 0);
  return { oppo: no / nf, oppo100: n100 / Math.max(1, no), bins: bins.map((x) => ({ share: x.n / N, oppo: x.o / x.n, pulled: x.p / x.n, ev: x.ev / x.n })) };
}

const show = (m) => '  opposite ' + (100 * m.oppo).toFixed(1) + ' % (100+ ' + (100 * m.oppo100).toFixed(1) + ' %); by fifth: ' +
  m.bins.map((b, i) => (100 * b.share).toFixed(0) + '% o ' + (100 * b.oppo).toFixed(1) + '/' + (100 * T_OPPO[i]).toFixed(1) + ' p ' + (100 * b.pulled).toFixed(1) + '/' + (100 * T_PULL[i]).toFixed(1) + ' ev ' + b.ev.toFixed(1) + '/' + T_EV[i]).join(' | ');

(async () => {
  const cmd = process.argv[2];
  if (cmd === 'map') {
    const eng = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')), mlb = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
    // the engine's timing ascending pairs with MLB's depth descending (late = deep); ties in timing (whole ms) are nudged apart
    const tm = eng.tmQ.slice(); for (let i = 1; i < tm.length; i++) if (tm[i] <= tm[i - 1]) tm[i] = tm[i - 1] + 0.01;
    const map = { tm, depth: mlb.depthQ.slice().reverse() };
    fs.writeFileSync(process.argv[5], JSON.stringify(map) + '\n'); console.log(JSON.stringify(map)); return;
  }
  const { B, tune, tmAll } = await balls(process.argv[3]);
  const map = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
  const base = { map, pull: null, sprayLA: tune.SWING.sprayLA, loss: null, lateLoss: tune.SWING.lateLoss };
  console.log('the point (sprayPerMs x tm, mapped depth):'); console.log(show(measure(B, tune, base)));
  if (cmd === 'pull') {
    const KMAX = Number(arg('kmax', '90'));
    const free = arg('sprayLA', String(tune.SWING.sprayLA)) === 'free';
    const la = free ? null : Number(arg('sprayLA', String(tune.SWING.sprayLA)));
    const J = (x) => { const s = Object.assign({}, base, { pull: { at: MLB_EDGES, deg: x.slice(0, 6) }, sprayLA: free ? Math.max(0, x[6]) : la }); const m = measure(B, tune, s);
      // Claude's default: knots held within +-KMAX degrees (a penalty past it), so the curve can't buy the end bins with a wild end knot
      const pen = x.slice(0, 6).reduce((a, v) => a + Math.max(0, Math.abs(v) - KMAX) ** 2, 0);
      return m.bins.reduce((a, b, i) => a + (100 * (b.oppo - T_OPPO[i])) ** 2 + (100 * (b.pulled - T_PULL[i])) ** 2, 0) + pen; };
    let best = null;
    for (const st of [[60, 40, 25, 15, 5, -10], [45, 30, 20, 10, 0, -20], [80, 50, 30, 10, -5, -30]]) {
      const x0 = free ? st.concat([1.0]) : st, r = nm(J, x0, x0.map((v, i) => (i === 6 ? 0.4 : 8)), 400);
      const r2 = nm(J, r.x, r.x.map((v, i) => (i === 6 ? 0.1 : 2)), 300);
      console.log('  start ' + st.join(',') + ': J ' + r2.f.toFixed(2) + ' at ' + r2.x.map((v) => v.toFixed(2)).join(', '));
      if (!best || r2.f < best.f) best = r2;
    }
    const res = { at: MLB_EDGES, deg: best.x.slice(0, 6).map((v) => Math.round(v * 100) / 100), sprayLA: free ? Math.round(Math.max(0, best.x[6]) * 1000) / 1000 : la, J: best.f };
    const m = measure(B, tune, Object.assign({}, base, { pull: res, sprayLA: res.sprayLA }));
    console.log('fit: ' + JSON.stringify(res)); console.log(show(m));
    const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(Object.assign(res, { measure: m }), null, 1) + '\n');
  }
  if (cmd === 'iterate') {
    // Claude's default (the plan's order, run to a fixed point): depthPull fitted to the fifths at sprayLA s, then sprayLA alone to the
    // overall opposite share of fly balls (35.1 %, MLB 2024-26 on this measure) with the curve held, and again from there.
    const KMAX = Number(arg('kmax', '90'));
    let s = Number(arg('sprayLA', String(tune.SWING.sprayLA))), deg = [70, 40, 0, -5, -50, -80];
    const Jof = (la) => (x) => { const m = measure(B, tune, Object.assign({}, base, { pull: { at: MLB_EDGES, deg: x }, sprayLA: la }));
      return m.bins.reduce((a, b, i) => a + (100 * (b.oppo - T_OPPO[i])) ** 2 + (100 * (b.pulled - T_PULL[i])) ** 2, 0) + x.reduce((a, v) => a + Math.max(0, Math.abs(v) - KMAX) ** 2, 0); };
    for (let k = 0; k < Number(arg('rounds', '5')); k++) {
      const J = Jof(s); let best = null;
      for (const st of [deg, [60, 40, 25, 15, 5, -10].map((v, i) => (deg[i] + v) / 2)]) {
        let r = nm(J, st, st.map(() => 10), 250); r = nm(J, r.x, r.x.map(() => 3), 200); r = nm(J, r.x, r.x.map(() => 1), 150);
        if (!best || r.f < best.f) best = r;
      }
      deg = best.x;
      let lo = 0, hi = 3; // bisection: the opposite share falls as sprayLA falls
      for (let i = 0; i < 30; i++) { const mid = (lo + hi) / 2, m = measure(B, tune, Object.assign({}, base, { pull: { at: MLB_EDGES, deg }, sprayLA: mid })); if (m.oppo > T_OPPO_ALL) hi = mid; else lo = mid; }
      const s1 = (lo + hi) / 2;
      console.log('round ' + (k + 1) + ': J ' + best.f.toFixed(2) + ' at sprayLA ' + s.toFixed(3) + ', knots ' + deg.map((v) => v.toFixed(2)).join(', ') + '; sprayLA for 35.1 % -> ' + s1.toFixed(3));
      console.log(show(measure(B, tune, Object.assign({}, base, { pull: { at: MLB_EDGES, deg }, sprayLA: s1 }))));
      s = s1;
    }
    const res = { at: MLB_EDGES, deg: deg.map((v) => Math.round(v * 100) / 100), sprayLA: Math.round(s * 1000) / 1000 };
    const m = measure(B, tune, Object.assign({}, base, { pull: res, sprayLA: res.sprayLA }));
    console.log('fit: ' + JSON.stringify(res)); console.log(show(m));
    const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(Object.assign(res, { measure: m }), null, 1) + '\n');
  }
  if (cmd === 'shape') {
    // Round 2 (the architect, state.md 263): depthLoss as a shape. Fitted on MLB's exit speed by depth fifth relative to its mean
    // (the five fifths' plain mean, MLB's and the engine's alike), then divided by its mean over every ball in play (their mapped
    // depths), so the league's mean multiplier is 1. No 100+ term (a level). Claude's default: squared gaps in points of the mean.
    const P = JSON.parse(fs.readFileSync(process.argv[5], 'utf8')), ll = Number(arg('lateLoss', String(tune.SWING.lateLoss)));
    const s0 = Object.assign({}, base, { pull: P, sprayLA: P.sprayLA, lateLoss: ll });
    const mT = T_EV.reduce((a, v) => a + v, 0) / 5;
    const rel = (m) => { const me = m.bins.reduce((a, b) => a + b.ev, 0) / 5; return m.bins.map((b) => b.ev / me); };
    console.log('with the pull fit, lateLoss ' + ll + ', no depth loss:'); console.log(show(measure(B, tune, s0)));
    const J = (x) => { const r = rel(measure(B, tune, Object.assign({}, s0, { loss: { at: MLB_EDGES, mul: x.concat([1]) } }))); return r.reduce((a, v, i) => a + (100 * (v - T_EV[i] / mT)) ** 2, 0); };
    let best = null;
    for (const st of [[0.92, 0.95, 0.97, 0.99, 0.99], [0.95, 0.97, 0.98, 1, 0.97], [0.88, 0.93, 0.96, 0.98, 1]]) {
      const r = nm(J, st, st.map(() => 0.03), 400), r2 = nm(J, r.x, r.x.map(() => 0.005), 300);
      console.log('  start ' + st.join(',') + ': J ' + r2.f.toFixed(4) + ' at ' + r2.x.map((v) => v.toFixed(4)).join(', '));
      if (!best || r2.f < best.f) best = r2;
    }
    const raw = best.x.concat([1]), map2 = s0.map;
    const mean = tmAll.reduce((a, t) => a + knots(MLB_EDGES, raw, knots(map2.tm, map2.depth, t)), 0) / tmAll.length;
    const res = { at: MLB_EDGES, mul: raw.map((v) => Math.round(v / mean * 10000) / 10000), lateLoss: ll, raw: raw.map((v) => Math.round(v * 10000) / 10000), meanRaw: mean, J: best.f };
    const m = measure(B, tune, Object.assign({}, s0, { loss: res }));
    console.log('fit (renormalized by ' + mean.toFixed(4) + ' over ' + tmAll.length + ' balls in play): ' + JSON.stringify(res)); console.log(show(m));
    console.log('  relative EV by fifth: ' + rel(m).map((v, i) => v.toFixed(4) + '/' + (T_EV[i] / mT).toFixed(4)).join('  '));
    const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(Object.assign(res, { measure: m }), null, 1) + '\n');
  }
  if (cmd === 'loss') {
    const P = JSON.parse(fs.readFileSync(process.argv[5], 'utf8')), ll = Number(arg('lateLoss', String(tune.SWING.lateLoss)));
    const s0 = Object.assign({}, base, { pull: P, sprayLA: P.sprayLA, lateLoss: ll });
    console.log('with the pull fit, lateLoss ' + ll + ', no depth loss:'); console.log(show(measure(B, tune, s0)));
    const J = (x) => { const m = measure(B, tune, Object.assign({}, s0, { loss: { at: MLB_EDGES, mul: x.concat([1]) } }));
      return m.bins.reduce((a, b, i) => a + (b.ev - T_EV[i]) ** 2, 0) + (100 * (m.oppo100 - T_O100)) ** 2; };
    let best = null;
    for (const st of [[0.92, 0.95, 0.97, 0.99, 0.99], [0.95, 0.97, 0.98, 1, 0.97], [0.88, 0.93, 0.96, 0.98, 1]]) {
      const r = nm(J, st, st.map(() => 0.03), 400), r2 = nm(J, r.x, r.x.map(() => 0.005), 300);
      console.log('  start ' + st.join(',') + ': J ' + r2.f.toFixed(3) + ' at ' + r2.x.map((v) => v.toFixed(4)).join(', '));
      if (!best || r2.f < best.f) best = r2;
    }
    const res = { at: MLB_EDGES, mul: best.x.map((v) => Math.round(v * 10000) / 10000).concat([1]), lateLoss: ll, J: best.f };
    const m = measure(B, tune, Object.assign({}, s0, { loss: res }));
    console.log('fit: ' + JSON.stringify(res)); console.log(show(m));
    const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(Object.assign(res, { measure: m }), null, 1) + '\n');
  }
})();
