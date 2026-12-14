// R2.3d1 (the launch-and-soft sweep, docs/overhaul/phase2-r23.md section 2): re-fits state.md 180's launch settings on today's
// flight, at the shift's share 1. Measuring only: the fit goes to tools/lib/audit/d1/shift.json (the share-1 end of
// tools/lib/d1point.js), never into tune.js.
// Usage: node tools/launchfit.js [--games=1000] [--jobs=4] [--iter=120] [--soft=0.89] [--write] [--eval=k=v,...]
//   Rated test teams (batted.js --rated), the same games for every trial (common random numbers), split over --jobs workers.
//   The knobs: BAT.launchK, BAT.launchSd, SWING.launchBase, attack, launchCurve, launchCurveUnder, offUnder (state.md 180's list),
//   started from 180's values. The targets (R2.3d's detail): ground ball / line drive / fly ball / pop-up shares 43.8 / 22 / 23.8 /
//   10.4 %, the launch angle's spread 28.5, exit speed by type 86.5 / 93.4 / 90.0 / 82.0 and the fly balls' (line drives' and
//   flies') edge over grounders 7.2 mph. Objective (Claude's default): the sum of squared misses, a point of share, a degree of
//   spread and a mph each weighing 1. Nelder-Mead on scaled knobs.
//   --eval prints one point's numbers (k=v as d1point.js reads them) and stops; --write saves the best fit to shift.json.
'use strict';
const path = require('path');
const fs = require('fs');
const { fork } = require('child_process');

const KN = [['BAT.launchK', 3], ['BAT.launchSd', 1.5], ['SWING.launchBase', 0.05], ['SWING.attack', 1.5], ['SWING.launchCurve', 0.02],
  ['SWING.launchCurveUnder', 0.1], ['SWING.offUnder', 0.05]];
const LO = { 'BAT.launchSd': 0, 'SWING.launchBase': 0, 'SWING.launchCurve': 0, 'SWING.launchCurveUnder': 0, 'SWING.offUnder': 0.3 };
const HI = { 'SWING.launchBase': 1, 'SWING.offUnder': 1.5 };
const TARGET = { gb: 43.8, ld: 22, fb: 23.8, pu: 10.4, lasd: 28.5, ev_gb: 86.5, ev_ld: 93.4, ev_fb: 90.0, ev_pu: 82.0, edge: 7.2 };

function stats(c) {
  const b = c.bbe, n = b.length, mean = (xs) => xs.reduce((s, x) => s + x, 0) / xs.length;
  const typ = (la) => (la < 10 ? 0 : la < 25 ? 1 : la <= 50 ? 2 : 3);
  const by = [[], [], [], []];
  for (const x of b) by[typ(x.la)].push(x);
  const lam = mean(b.map((x) => x.la));
  return {
    n, games: c.games, runs: c.runs / (2 * c.games), hr: c.hr / (2 * c.games), avg: c.h / c.ab, k: 100 * c.k / c.pa,
    gb: 100 * by[0].length / n, ld: 100 * by[1].length / n, fb: 100 * by[2].length / n, pu: 100 * by[3].length / n,
    lasd: Math.sqrt(mean(b.map((x) => (x.la - lam) * (x.la - lam)))), la: lam,
    ev: mean(b.map((x) => x.ev)), ev_gb: mean(by[0].map((x) => x.ev)), ev_ld: mean(by[1].map((x) => x.ev)), ev_fb: mean(by[2].map((x) => x.ev)),
    ev_pu: mean(by[3].map((x) => x.ev)),
    edge: mean(b.filter((x) => x.la >= 10 && x.la <= 50).map((x) => x.ev)) - mean(by[0].map((x) => x.ev))
  };
}

// Pools workers' counts: each sends its raw counts; the parent merges them.
function merge(cs) {
  const o = { games: 0, runs: 0, pa: 0, ab: 0, h: 0, k: 0, hr: 0, bbe: [] };
  for (const c of cs) { for (const k of ['games', 'runs', 'pa', 'ab', 'h', 'k', 'hr']) o[k] += c[k]; for (const x of c.bbe) o.bbe.push(x); }
  return o;
}

if (process.argv[2] === '--launchfit-worker') {
  const { run } = require('./batted');
  const d1 = require('./lib/d1point');
  const [games, seed] = [parseInt(process.argv[3], 10), process.argv[4]];
  process.on('message', (pt) => {
    const tw = path.join(require('os').tmpdir(), 'launchfit-' + process.pid + '.js');
    fs.writeFileSync(tw, 'module.exports = (B3) => require(' + JSON.stringify(path.resolve(__dirname, 'lib', 'd1point.js')) + ').apply(B3, ' + JSON.stringify(pt) + ');');
    delete require.cache[tw]; // a new point each message: batted.js require()s the tweak file
    const c = run(games, seed, true, tw);
    process.send({ games: c.games, runs: c.runs, pa: c.pa, ab: c.ab, h: c.h, k: c.k, hr: c.hr, bbe: c.bbe.map((x) => ({ ev: x.ev, la: x.la })) });
  });
  return;
}

const a = process.argv.slice(2);
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const GAMES = parseInt(opt('games', '1000'), 10), JOBS = parseInt(opt('jobs', '4'), 10), ITER = parseInt(opt('iter', '120'), 10);
const SOFT = Number(opt('soft', '0.89'));
const workers = [];
for (let j = 0; j < JOBS; j++) workers.push(fork(__filename, ['--launchfit-worker', String(Math.ceil(GAMES / JOBS)), 'lf' + (j + 1)]));

function evalPoint(pt) {
  return Promise.all(workers.map((w) => new Promise((res) => { w.once('message', res); w.send(pt); }))).then((cs) => stats(merge(cs)));
}
function loss(s) {
  let l = 0;
  for (const k of Object.keys(TARGET)) l += (s[k] - TARGET[k]) * (s[k] - TARGET[k]);
  return l;
}
const fmt = (s) => 'runs ' + s.runs.toFixed(2) + ' HR ' + s.hr.toFixed(2) + ' AVG ' + s.avg.toFixed(3) + ' K% ' + s.k.toFixed(1) +
  ' | shares ' + [s.gb, s.ld, s.fb, s.pu].map((x) => x.toFixed(1)).join(' / ') + ' | LA sd ' + s.lasd.toFixed(1) + ' mean ' + s.la.toFixed(1) +
  ' | EV ' + s.ev.toFixed(1) + ' by type ' + [s.ev_gb, s.ev_ld, s.ev_fb, s.ev_pu].map((x) => x.toFixed(1)).join(' / ') + ' | edge ' + s.edge.toFixed(1);

async function main() {
  if (opt('eval', null) !== null) {
    const pt = require('./lib/d1point').parse(opt('eval', ''));
    const s = await evalPoint(pt);
    console.log(fmt(s) + ' | loss ' + loss(s).toFixed(2));
    console.log(JSON.stringify(s));
    workers.forEach((w) => w.kill());
    return;
  }
  const S180 = require('./lib/d1point').S180;
  const x0 = KN.map(([k]) => S180[k.split('.')[1]]);
  const toPt = (x) => {
    const pt = { soft: SOFT };
    KN.forEach(([k], i) => { let v = x[i]; if (LO[k] !== undefined) v = Math.max(LO[k], v); if (HI[k] !== undefined) v = Math.min(HI[k], v); pt[k] = v; });
    return pt;
  };
  const cache = [];
  const f = async (z) => {
    const x = z.map((zi, i) => x0[i] + zi * KN[i][1]);
    const s = await evalPoint(toPt(x));
    const l = loss(s);
    cache.push({ x, l, s });
    console.log('#' + cache.length + ' loss ' + l.toFixed(3) + ' | ' + x.map((v) => +v.toFixed(3)).join(' ') + '\n    ' + fmt(s));
    return l;
  };
  // Nelder-Mead (standard coefficients) on z, the knobs in units of their steps.
  const n = KN.length;
  let simplex = [];
  const z0 = new Array(n).fill(0);
  simplex.push({ z: z0, l: await f(z0) });
  for (let i = 0; i < n; i++) { const z = z0.slice(); z[i] = 1; simplex.push({ z, l: await f(z) }); }
  for (let it = 0; it < ITER && cache.length < ITER; it++) {
    simplex.sort((p, q) => p.l - q.l);
    const c = new Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[j] += simplex[i].z[j] / n;
    const w = simplex[n];
    const at = (t) => c.map((cj, j) => cj + t * (w.z[j] - cj));
    const zr = at(-1), lr = await f(zr);
    if (lr < simplex[0].l) {
      const ze = at(-2), le = await f(ze);
      simplex[n] = le < lr ? { z: ze, l: le } : { z: zr, l: lr };
    } else if (lr < simplex[n - 1].l) {
      simplex[n] = { z: zr, l: lr };
    } else {
      const zc = lr < w.l ? at(-0.5) : at(0.5), lc = await f(zc);
      if (lc < Math.min(lr, w.l)) simplex[n] = { z: zc, l: lc };
      else for (let i = 1; i <= n; i++) { const z = simplex[i].z.map((v, j) => simplex[0].z[j] + 0.5 * (v - simplex[0].z[j])); simplex[i] = { z, l: await f(z) }; }
    }
  }
  cache.sort((p, q) => p.l - q.l);
  const best = cache[0];
  const knobs = {};
  KN.forEach(([k], i) => { knobs[k.split('.')[1]] = +toPt(best.x)[k].toFixed(4); });
  console.log('\nBest (loss ' + best.l.toFixed(3) + '): ' + JSON.stringify(knobs) + '\n  ' + fmt(best.s));
  if (a.indexOf('--write') >= 0) {
    const out = { note: 'R2.3d1: state.md 180\'s launch settings re-fitted on today\'s flight at share 1 (tools/launchfit.js; PIT.soft ' + SOFT +
      '; rated test teams, ' + GAMES + ' games, common random numbers). Measuring only, not in tune.js.', games: GAMES, soft: SOFT, trials: cache.length,
    loss: +best.l.toFixed(3), knobs, at: best.s, target: TARGET, s180: S180 };
    fs.mkdirSync(path.join(__dirname, 'lib', 'audit', 'd1'), { recursive: true });
    fs.writeFileSync(path.join(__dirname, 'lib', 'audit', 'd1', 'shift.json'), JSON.stringify(out, null, 2) + '\n');
    console.log('wrote tools/lib/audit/d1/shift.json');
  }
  workers.forEach((w) => w.kill());
}
main();
