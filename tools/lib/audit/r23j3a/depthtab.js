// R2.3j3a: the depth link's measures on either cache. node depthtab.js CACHE [--edges=a,b,c,d,e,f] [--json=FILE] [--years=...]
//   - the balls in play's 21 quantiles (0, 5, ..., 100 %) of contact depth (intercept_ball_minus_batter_pos_y_inches) and, on an
//     engine cache, of the *when* error (the timing column, ms): the depth table's two sides (SWING.depthMap);
//   - fly balls (25-50 deg) by contact depth, binned at the edges (default: this cache's own fifths; pass MLB's to compare like with
//     like): share, opposite / pulled (landing direction, 15 deg, as r23d4/flydir.js), EV, the opposite ones' EV, 100+ share, HR;
//   - every fly ball: the opposite share, its 100+ share and HR rate (on 95+ too).
// Measuring only (Claude's defaults: bunts out; a ball needs exit speed, launch angle and a landing spot).
'use strict';
const fs = require('fs');
const cache = require('../cache');

const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const man = cache.manifest(dir), has = (c) => man.columns.some((x) => x.name === c);
const years = arg('years', null) ? arg('years').split(',').map(Number) : undefined;
const D = 'intercept_ball_minus_batter_pos_y_inches';
const COLS = ['inplay', 'bunt', 'launch_angle', 'launch_speed', 'hc_x', 'hc_y', 'stand', 'events', D].concat(['spray', 'timing'].filter(has));
const fin = Number.isFinite;
const Q = (a, p) => { const i = p * (a.length - 1), lo = Math.floor(i), hi = Math.ceil(i); return a[lo] + (a[hi] - a[lo]) * (i - lo); };
const pct = (x) => (100 * x).toFixed(1);

(async () => {
  const bip = [];
  await cache.each(dir, (r) => {
    if (!r.inplay || r.bunt || !fin(r.launch_angle) || !fin(r.launch_speed)) return;
    const sp = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : fin(r.spray) ? r.spray : null;
    const p = sp === null ? null : r.stand === 'L' ? sp : -sp; // toward the pull side
    bip.push({ ev: r.launch_speed, la: r.launch_angle, dir: p === null ? -1 : p > 15 ? 0 : p < -15 ? 2 : 1, hr: r.events === 'home_run' ? 1 : 0,
      depth: fin(r[D]) ? r[D] : null, tm: fin(r.timing) ? r.timing : null });
  }, { cols: COLS, years });
  const O = { n: bip.length };
  const qs = Array.from({ length: 21 }, (_, i) => i / 20);
  const dep = bip.filter((o) => o.depth !== null).map((o) => o.depth).sort((a, b) => a - b);
  if (dep.length) O.depthQ = qs.map((p) => Math.round(Q(dep, p) * 100) / 100);
  const tms = bip.filter((o) => o.tm !== null).map((o) => o.tm).sort((a, b) => a - b);
  if (tms.length) O.tmQ = qs.map((p) => Math.round(Q(tms, p) * 100) / 100);
  console.log('balls in play ' + bip.length + (dep.length ? '; with depth ' + dep.length : '') + (tms.length ? '; with timing ' + tms.length : ''));
  if (O.depthQ) console.log('  depth quantiles (in): ' + O.depthQ.join(' '));
  if (O.tmQ) console.log('  timing quantiles (ms): ' + O.tmQ.join(' '));
  const fly = bip.filter((o) => o.la >= 25 && o.la <= 50 && o.dir >= 0);
  const fd = fly.filter((o) => o.depth !== null).sort((a, b) => a.depth - b.depth);
  let E = arg('edges', null) ? arg('edges').split(',').map(Number) : null;
  if (!E && fd.length) E = [0, 0.2, 0.4, 0.6, 0.8, 1].map((p) => Math.round(Q(fd.map((o) => o.depth), p) * 100) / 100);
  const sum = (a) => {
    const op = a.filter((o) => o.dir === 2), h = op.filter((o) => o.ev >= 95);
    return { n: a.length, oppo: op.length / a.length, pulled: a.filter((o) => o.dir === 0).length / a.length, ev: a.reduce((s, o) => s + o.ev, 0) / a.length,
      oppoEv: op.reduce((s, o) => s + o.ev, 0) / Math.max(1, op.length), oppo100: op.filter((o) => o.ev >= 100).length / Math.max(1, op.length),
      oppoHr: op.filter((o) => o.hr).length / Math.max(1, op.length), oppoHr95: h.filter((o) => o.hr).length / Math.max(1, h.length) };
  };
  O.fly = sum(fly);
  const f = O.fly;
  console.log('fly balls (25-50 deg) ' + fly.length + ': opposite ' + pct(f.oppo) + ' %, pulled ' + pct(f.pulled) + ' %; opposite EV ' + f.oppoEv.toFixed(1) + ', 100+ ' + pct(f.oppo100) + ' %, HR ' + pct(f.oppoHr) + ' % (95+ ' + pct(f.oppoHr95) + ' %)');
  if (E && fd.length) {
    O.edges = E; O.bins = [];
    console.log('by contact depth (edges ' + E.join(' / ') + '; ' + fd.length + ' fly balls with depth): share, opposite, pulled, EV, opposite EV (100+), opposite HR');
    for (let i = 0; i < 5; i++) {
      const a = fd.filter((o) => (i === 0 || o.depth >= E[i]) && (i === 4 || o.depth < E[i + 1]));
      const b = Object.assign({ lo: E[i], hi: E[i + 1] }, sum(a)); b.share = a.length / fd.length; O.bins.push(b);
      console.log('  ' + (E[i] + '..' + E[i + 1]).padEnd(14) + pct(b.share).padStart(5) + ' %  oppo ' + pct(b.oppo).padStart(5) + '  pulled ' + pct(b.pulled).padStart(5) + '  EV ' + b.ev.toFixed(1) + '  oppo EV ' + b.oppoEv.toFixed(1) + ' (' + pct(b.oppo100) + ')  HR ' + pct(b.oppoHr));
    }
  }
  const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(O, null, 1) + '\n');
})();
