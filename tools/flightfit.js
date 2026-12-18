// The flight fit (R2.3c1 steps 2-3; docs/overhaul/phase2-r23.md section 2, R2.3c step 2): every 2024-2026 air ball in
// audit-cache-v2 through the engine's flight (B3.ball.flight, as tools/replay.js's flight part), and the flight constants
// that bring its distances and home runs to Statcast's. It proposes constants; it changes no file under js/.
// Usage: node tools/flightfit.js --cache=V2 [--sample=30000] [--evals=600] [--polish=250] [--json=FILE] [--quick]
//   --cache: audit-cache-v2 (needs hit_distance_sc; runbook.md, v2). --sample: train balls the first search runs on (then a
//   polish on every train ball). --json: the whole result (constants, metrics, tables). --quick: a small run for a smoke test.
// The balls (the plan): fair balls in play, not bunts, launch angle 6-70 degrees, exit speed 70+ mph, |spray| <= 45 degrees,
//   hit_distance_sc present, Denver's home games (home_team COL) left out. Spray as replay.js (ballOf). Every fifth game
//   (game_pk % 5 == 0) is held out of the fit and reported on its own (Claude's default for "every fifth game by game_pk").
// The constants: drag, dragPow, lift, liftFull, sliceLift, hookLift, hookFrom, hookTo (dragRef held at 140).
// The objective: the cells' rms distance gap (each cell's mean engine-minus-real distance, every cell with 30+ balls weighted
//   equally) squared, plus (100 x the home runs' relative gap) squared, so 1% more or fewer home runs than the real ones costs
//   as much as 1 ft of cell rms (Claude's default). Cells: exit speed 70 / 85 / 95 / 100 / 105+ mph x launch angle 6 / 10 /
//   20 / 25 / 30 / 35 / 40 / 50-70 degrees x spray pulled (15+ degrees toward the pull side) / center / opposite (15+ the other
//   way); Claude's defaults, replay.js's cells with a 6-10 degree column added.
// Stages: (1) the shape: all eight on all three seasons' train balls (Nelder-Mead on a sample, then a polish on every train
//   ball); (2) drag alone on 2024's train balls with the shape held, so BALL.live 1 stays 2024's ball (plan check 6);
//   (3) drag alone on 2025's and on 2026's, reported as factors of 2024's (info only); (4) the report through B3.ball.flight
//   itself, before (tune.js today) and after (the proposed constants, rounded as tune.js would hold them).
// The search uses airFlight, a copy of B3.ball.flight's first flight to the first landing (the same steps in the same order,
//   at the league's mean park); tools/tests/flightfit.test.js checks it against B3.ball.flight ball by ball.
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const cache = require('./lib/audit/cache');
const { ballOf } = require('./replay');

const KEYS = ['drag', 'dragPow', 'lift', 'liftFull', 'sliceLift', 'hookLift', 'hookFrom', 'hookTo'];
const ADD = { hookFrom: 1 }; // searched in degrees added; the rest as factors (log)
const EVC = [70, 85, 95, 100, 105, Infinity], LAC = [6, 10, 20, 25, 30, 35, 40, 50, 70], SPRAY = ['pulled', 'center', 'opposite'];
const MIN_N = 30, HR_W = 100;
const MPH = 5280 / 3600, G = 32.174, D2R = Math.PI / 180;
const COLS = ['game_pk', 'game_date', 'home_team', 'description', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'];

// The balls: { ev, la, sp, pull, stand, res, dist, year, pk, held, fence, wallH, cell, evi, lai }.
async function readBalls(dir, B3, opts) {
  opts = opts || {};
  if (!cache.manifest(dir).columns.some((c) => c.name === 'hit_distance_sc')) throw new Error(dir + ' has no hit_distance_sc: flightfit.js needs audit-cache-v2');
  const out = [], drop = { bunt: 0, la: 0, ev: 0, spray: 0, dist: 0, col: 0, missing: 0 };
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play') return;
    if (r.bunt || /bunt/.test(r.events || '')) { drop.bunt++; return; }
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null || r.hc_y === null) { drop.missing++; return; }
    if (r.launch_angle < 6 || r.launch_angle >= 70) { drop.la++; return; }
    if (r.launch_speed < 70) { drop.ev++; return; }
    const b = ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc);
    if (Math.abs(b.sp) > 45) { drop.spray++; return; }
    if (b.dist === null) { drop.dist++; return; }
    if (r.home_team === 'COL') { drop.col++; return; }
    b.pull = b.stand === 'R' ? -b.sp : b.sp;
    b.year = Number(String(r.game_date).slice(0, 4)); b.pk = r.game_pk; b.held = r.game_pk % 5 === 0; b.home = r.home_team;
    for (const c of opts.extra || []) b[c] = r[c]; // R2.3c2: more columns kept on the ball (tools/carrysplit.js: batter)
    b.fence = B3.data.fenceAt(b.sp); b.wallH = B3.data.wallAt(b.sp);
    let i = 0; while (b.ev >= EVC[i + 1]) i++;
    let j = 0; while (b.la >= LAC[j + 1]) j++;
    const k = b.pull > 15 ? 0 : b.pull < -15 ? 2 : 1;
    b.evi = i; b.lai = j; b.cell = (i * (LAC.length - 1) + j) * 3 + k;
    out.push(b);
  }, { years: opts.years, cols: COLS.concat(opts.extra || []) });
  return { balls: out, drop };
}

// B3.ball.flight's first flight at the mean park (air 1), to the first landing: { r, hr }. P: the BALL constants.
// R2.3c2 (tools/carryfit.js): air (default 1), the air's density against the mean park's (the per-game carry draw), and spin
// (default 1), a multiplier on the ball's lift (the per-ball carry draw); with both at 1 the flight is the same as before.
function airFlight(b, P, air, spin) {
  if (air === undefined) air = 1;
  if (spin === undefined) spin = 1;
  const v = b.ev * MPH, la = b.la * D2R;
  const side = b.pull;
  const back = Math.min(1, b.la / P.liftFull) * Math.max(0, 1 - P.sliceLift * Math.max(0, -side));
  const hook = (P.hookLift || 0) * Math.max(0, side + P.hookFrom) * Math.max(0, 1 - b.la / P.hookTo);
  const lift = b.la > 0 ? P.lift * air * spin * (back - hook) : 0;
  let vr = v * Math.cos(la), vh = v * Math.sin(la), r = 0, h = P.startHeight, t = 0, hr = false, wall = false;
  const dt = P.dt, base = P.drag * air * (P.live === undefined ? 1 : P.live);
  while (t < P.maxTime) {
    const s = Math.sqrt(vr * vr + vh * vh);
    const drag = base * Math.pow(P.dragRef / Math.max(s, 20), P.dragPow);
    vr += (-drag * s * vr - lift * s * vh) * dt;
    vh += (-drag * s * vh + lift * s * vr - G) * dt;
    r += vr * dt; h += vh * dt; t += dt;
    if (!hr && !wall && r >= b.fence) {
      if (h > b.wallH) hr = true;
      else { wall = true; r = b.fence; vr = -Math.abs(vr) * P.wallBack; vh = Math.min(vh, 0); }
    }
    if (h <= 0) return { r: r, hr: hr };
  }
  return { r: r, hr: hr };
}

const ncell = (EVC.length - 1) * (LAC.length - 1) * 3;
// The objective's parts on a set of balls under constants P: { J, cellRms, ballRms, hr, rhr, cells }.
function score(balls, P, fly) {
  fly = fly || airFlight;
  const n = new Float64Array(ncell), gap = new Float64Array(ncell);
  let hr = 0, rhr = 0, sq = 0;
  for (const b of balls) {
    const f = fly(b, P), d = f.r - b.dist;
    n[b.cell]++; gap[b.cell] += d; sq += d * d;
    if (f.hr) hr++; if (b.res === 'home_run') rhr++;
  }
  let cs = 0, cn = 0;
  for (let c = 0; c < ncell; c++) if (n[c] >= MIN_N) { const m = gap[c] / n[c]; cs += m * m; cn++; }
  const cellRms = Math.sqrt(cs / Math.max(1, cn)), hrGap = rhr ? hr / rhr - 1 : 0;
  return { J: cellRms * cellRms + (HR_W * hrGap) ** 2, cellRms, ballRms: Math.sqrt(sq / Math.max(1, balls.length)), hr, rhr, hrGap, cells: cn };
}

// Nelder-Mead on x (a plain minimizer; no package). -> { x, f, evals }
function nelderMead(f, x0, step, maxEvals) {
  const n = x0.length;
  let pts = [x0.slice()].concat(x0.map((_, i) => { const p = x0.slice(); p[i] += step[i]; return p; }));
  let vals = pts.map(f), evals = n + 1;
  while (evals < maxEvals) {
    const ord = vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]);
    pts = ord.map((i) => pts[i]); vals = ord.map((i) => vals[i]);
    if (Math.abs(vals[n] - vals[0]) < 1e-6 * (1 + Math.abs(vals[0]))) break;
    const c = new Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let k = 0; k < n; k++) c[k] += pts[i][k] / n;
    const at = (a) => c.map((ck, k) => ck + a * (pts[n][k] - ck));
    const xr = at(-1), fr = f(xr); evals++;
    if (fr < vals[0]) {
      const xe = at(-2), fe = f(xe); evals++;
      if (fe < fr) { pts[n] = xe; vals[n] = fe; } else { pts[n] = xr; vals[n] = fr; }
    } else if (fr < vals[n - 1]) { pts[n] = xr; vals[n] = fr; }
    else {
      const xc = fr < vals[n] ? at(-0.5) : at(0.5), fc = f(xc); evals++;
      if (fc < Math.min(fr, vals[n])) { pts[n] = xc; vals[n] = fc; }
      else { for (let i = 1; i <= n; i++) { pts[i] = pts[i].map((x, k) => pts[0][k] + 0.5 * (x - pts[0][k])); vals[i] = f(pts[i]); evals++; } }
    }
  }
  const best = vals.indexOf(Math.min.apply(null, vals));
  return { x: pts[best], f: vals[best], evals };
}

// Golden-section search for one number on [lo, hi].
function golden(f, lo, hi, tol) {
  const g = (Math.sqrt(5) - 1) / 2;
  let a = lo, b = hi, c = b - g * (b - a), d = a + g * (b - a), fc = f(c), fd = f(d);
  while (b - a > tol) {
    if (fc < fd) { b = d; d = c; fd = fc; c = b - g * (b - a); fc = f(c); } else { a = c; c = d; fc = fd; d = a + g * (b - a); fd = f(d); }
  }
  return (a + b) / 2;
}

const toP = (base, x) => { const P = Object.assign({}, base); KEYS.forEach((k, i) => { P[k] = ADD[k] ? base[k] + x[i] : base[k] * Math.exp(x[i]); }); return P; };
// Rounded as tune.js holds such constants (Claude's default): drag and lift to 3 significant figures in 1e-5 steps, the
// shares to 4 decimals, the powers to 2 decimals, the degrees to 0.1.
function rounded(P) {
  const o = Object.assign({}, P);
  o.drag = +P.drag.toFixed(6); o.lift = +P.lift.toFixed(6); o.dragPow = +P.dragPow.toFixed(3); o.sliceLift = +P.sliceLift.toFixed(4);
  o.hookLift = +P.hookLift.toFixed(4); o.liftFull = +P.liftFull.toFixed(1); o.hookFrom = +P.hookFrom.toFixed(1); o.hookTo = +P.hookTo.toFixed(1);
  return o;
}

// The tables through B3.ball.flight itself (the engine's function, the report's source): per cell and per exit speed x launch angle.
function engineTables(B3, balls, P) {
  const saved = {}; for (const k of KEYS) { saved[k] = B3.tune.BALL[k]; B3.tune.BALL[k] = P[k]; }
  const savedLive = B3.tune.BALL.live; B3.tune.BALL.live = 1;
  const cells = Array.from({ length: ncell }, () => ({ n: 0, real: 0, eng: 0, hr: 0, ehr: 0 }));
  const evla = Array.from({ length: (EVC.length - 1) * (LAC.length - 1) }, () => ({ n: 0, hr: 0, ehr: 0, real: 0, eng: 0 }));
  const parts = { train: { n: 0, sq: 0, hr: 0, rhr: 0 }, held: { n: 0, sq: 0, hr: 0, rhr: 0 } };
  const years = {};
  // R2.3c3: no carry draws (spinZ, airZ 0), as airFlight's air 1 and spin 1.
  const fly = (b) => { const f = B3.ball.flight({ ev: b.ev, la: b.la, sp: b.sp, pull: b.pull, spinZ: 0, airZ: 0 }); return { r: f.land ? f.land.r : NaN, hr: !!f.hr }; };
  let mismatch = 0;
  try {
    for (const b of balls) {
      const f = fly(b);
      if (!Number.isFinite(f.r)) { mismatch++; continue; }
      const d = f.r - b.dist, c = cells[b.cell], e = evla[b.evi * (LAC.length - 1) + b.lai], p = parts[b.held ? 'held' : 'train'];
      const y = years[b.year] = years[b.year] || { n: 0, sq: 0, hr: 0, rhr: 0, gap: 0 };
      for (const x of [c, e]) { x.n++; x.real += b.dist; x.eng += f.r; if (b.res === 'home_run') x.hr++; if (f.hr) x.ehr++; }
      for (const x of [p, y]) { x.n++; x.sq += d * d; if (f.hr) x.hr++; if (b.res === 'home_run') x.rhr++; }
      y.gap += d;
    }
  } finally { for (const k of KEYS) B3.tune.BALL[k] = saved[k]; B3.tune.BALL.live = savedLive; }
  const cellRms = (pick) => { let s = 0, n = 0; cells.forEach((c, i) => { if (c.n >= MIN_N && pick(i)) { const m = (c.eng - c.real) / c.n; s += m * m; n++; } }); return { rms: Math.sqrt(s / Math.max(1, n)), cells: n }; };
  return {
    cells, evla, mismatch,
    train: { n: parts.train.n, rms: Math.sqrt(parts.train.sq / parts.train.n), hr: parts.train.hr, rhr: parts.train.rhr },
    held: { n: parts.held.n, rms: Math.sqrt(parts.held.sq / parts.held.n), hr: parts.held.hr, rhr: parts.held.rhr },
    years: Object.fromEntries(Object.keys(years).map((y) => [y, { n: years[y].n, rms: Math.sqrt(years[y].sq / years[y].n), meanGap: years[y].gap / years[y].n, hr: years[y].hr, rhr: years[y].rhr }])),
    cellRms: cellRms(() => true)
  };
}

function cellsHeld(B3, balls, P) { return engineTables(B3, balls.filter((b) => b.held), P).cellRms; }

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const quick = argv.includes('--quick');
  const dir = opt('cache', null);
  if (!dir) { console.error('usage: node tools/flightfit.js --cache=V2 [--sample=30000] [--evals=600] [--polish=250] [--json=FILE] [--quick]'); process.exit(2); }
  const t0 = Date.now(), say = (s) => console.log('[' + Math.round((Date.now() - t0) / 1000) + ' s] ' + s);
  const B3 = loadCore();
  B3.tune.BALL.live = 1; // real balls with 2024's ball, as replay.js
  const before = Object.assign({}, B3.tune.BALL);
  const { balls, drop } = await readBalls(dir, B3, { years: [2024, 2025, 2026] });
  const train = balls.filter((b) => !b.held), held = balls.filter((b) => b.held);
  const byYear = (y) => train.filter((b) => b.year === y);
  say('air balls ' + balls.length + ' (train ' + train.length + ', held out ' + held.length + '); left out: ' + JSON.stringify(drop) +
    '; by season ' + [2024, 2025, 2026].map((y) => y + ' ' + balls.filter((b) => b.year === y).length).join(', '));
  // A fixed sample for the first search (every k-th train ball, so the seasons and cells keep their shares).
  const nSample = quick ? 4000 : +opt('sample', '30000'), stepK = Math.max(1, Math.floor(train.length / nSample));
  const sample = train.filter((_, i) => i % stepK === 0);
  const evals = quick ? 120 : +opt('evals', '600'), polish = quick ? 40 : +opt('polish', '250');
  const s0 = score(train, before);
  say('before (tune.js today), train: cell rms ' + s0.cellRms.toFixed(2) + ' ft over ' + s0.cells + ' cells, ball rms ' + s0.ballRms.toFixed(1) + ' ft, home runs ' + s0.hr + ' [' + s0.rhr + ']');
  const x0 = KEYS.map(() => 0), step = KEYS.map((k) => (ADD[k] ? 4 : 0.15));
  let fs1 = 0;
  const f1 = (x) => { fs1++; return score(sample, toP(before, x)).J; };
  const r1 = nelderMead(f1, x0, step, evals);
  say('stage 1a (sample of ' + sample.length + '): J ' + f1(x0).toFixed(1) + ' -> ' + r1.f.toFixed(1) + ' in ' + r1.evals + ' evaluations');
  const f2 = (x) => score(train, toP(before, x)).J;
  const r2 = nelderMead(f2, r1.x, step.map((s) => s / 4), polish);
  let shape = toP(before, r2.x);
  say('stage 1b (every train ball): J ' + f2(r1.x).toFixed(1) + ' -> ' + r2.f.toFixed(1) + ' in ' + r2.evals + ' evaluations');
  // Stage 2: drag on 2024's train balls, the shape held.
  const fitDrag = (set, P) => golden((d) => score(set, Object.assign({}, P, { drag: d })).J, P.drag * 0.8, P.drag * 1.25, P.drag * 1e-4);
  const d24 = fitDrag(byYear(2024), shape);
  const after = rounded(Object.assign({}, shape, { drag: d24 }));
  const d25 = fitDrag(byYear(2025), after), d26 = fitDrag(byYear(2026), after);
  const dAll = fitDrag(train, after);
  say('stage 2: drag on 2024 ' + d24.toPrecision(4) + ' (all three seasons ' + dAll.toPrecision(4) + '); 2025 x' + (d25 / after.drag).toFixed(3) + ', 2026 x' + (d26 / after.drag).toFixed(3));
  // Stage 4: the report through B3.ball.flight.
  const T0 = engineTables(B3, balls, before), T1 = engineTables(B3, balls, after);
  const H0 = cellsHeld(B3, balls, before), H1 = cellsHeld(B3, balls, after);
  say('report: ball rms train ' + T0.train.rms.toFixed(1) + ' -> ' + T1.train.rms.toFixed(1) + ' ft, held out ' + T0.held.rms.toFixed(1) + ' -> ' + T1.held.rms.toFixed(1) +
    '; cell rms ' + T0.cellRms.rms.toFixed(2) + ' -> ' + T1.cellRms.rms.toFixed(2) + ' (held out ' + H0.rms.toFixed(2) + ' -> ' + H1.rms.toFixed(2) + '); home runs ' +
    (T0.train.hr + T0.held.hr) + ' -> ' + (T1.train.hr + T1.held.hr) + ' [' + (T1.train.rhr + T1.held.rhr) + ']' + (T1.mismatch ? '; ' + T1.mismatch + ' balls never landed' : ''));
  const res = {
    tool: 'flightfit', built: new Date().toISOString().slice(0, 10), cache: cache.manifestHash(dir), quick,
    balls: { all: balls.length, train: train.length, held: held.length, dropped: drop, byYear: Object.fromEntries([2024, 2025, 2026].map((y) => [y, balls.filter((b) => b.year === y).length])) },
    rule: { cells: { ev: EVC, la: LAC, spray: SPRAY, minN: MIN_N }, hrWeight: HR_W, held: 'game_pk % 5 == 0', sample: sample.length, evals: [r1.evals, r2.evals] },
    before: Object.fromEntries(KEYS.concat(['dragRef']).map((k) => [k, before[k]])),
    proposed: Object.fromEntries(KEYS.concat(['dragRef']).map((k) => [k, after[k]])),
    drag: { y2024: after.drag, allSeasons: +dAll.toPrecision(4), factor2025: +(d25 / after.drag).toFixed(4), factor2026: +(d26 / after.drag).toFixed(4) },
    report: {
      before: { train: T0.train, held: T0.held, cellRms: T0.cellRms, heldCellRms: H0, years: T0.years },
      after: { train: T1.train, held: T1.held, cellRms: T1.cellRms, heldCellRms: H1, years: T1.years }
    },
    cells: T0.cells.map((c, i) => ({ ev: EVC[Math.floor(i / 3 / (LAC.length - 1))], la: LAC[Math.floor(i / 3) % (LAC.length - 1)], spray: SPRAY[i % 3], n: c.n,
      real: c.n ? +(c.real / c.n).toFixed(1) : null, before: c.n ? +(c.eng / c.n).toFixed(1) : null, after: T1.cells[i].n ? +(T1.cells[i].eng / T1.cells[i].n).toFixed(1) : null,
      hr: c.hr, hrBefore: c.ehr, hrAfter: T1.cells[i].ehr })),
    hr: T0.evla.map((c, i) => ({ ev: EVC[Math.floor(i / (LAC.length - 1))], la: LAC[i % (LAC.length - 1)], n: c.n, real: c.hr, before: c.ehr, after: T1.evla[i].ehr,
      dist: { real: c.n ? +(c.real / c.n).toFixed(1) : null, before: c.n ? +(c.eng / c.n).toFixed(1) : null, after: T1.evla[i].n ? +(T1.evla[i].eng / T1.evla[i].n).toFixed(1) : null } }))
  };
  console.log('\nproposed (not applied): ' + KEYS.map((k) => k + ' ' + before[k] + ' -> ' + after[k]).join(', '));
  console.log('\nhome runs by exit speed x launch angle, real / before / after (all balls); columns from ' + LAC.slice(0, -1).join(', ') + ' degrees');
  for (let i = 0; i < EVC.length - 1; i++) console.log(String(EVC[i]).padStart(4) + ' ' + res.hr.slice(i * (LAC.length - 1), (i + 1) * (LAC.length - 1)).map((c) => (c.real + '/' + c.before + '/' + c.after).padStart(15)).join(''));
  console.log('\ndistance gap (engine - real, ft) by cell, before -> after; rows exit speed, columns launch angle, three lines a row (pulled / center / opposite)');
  for (let i = 0; i < EVC.length - 1; i++) for (let k = 0; k < 3; k++) {
    console.log((k ? '    ' : String(EVC[i]).padStart(4)) + ' ' + SPRAY[k].padEnd(8) + LAC.slice(0, -1).map((_, j) => {
      const c = res.cells[(i * (LAC.length - 1) + j) * 3 + k];
      return c.n >= MIN_N ? ((c.before - c.real).toFixed(0) + '>' + (c.after - c.real).toFixed(0)).padStart(10) : ('(' + c.n + ')').padStart(10);
    }).join(''));
  }
  if (opt('json', null)) fs.writeFileSync(opt('json', null), JSON.stringify(res, null, 1) + '\n');
  say('done');
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { airFlight, score, nelderMead, golden, rounded, readBalls, KEYS };
