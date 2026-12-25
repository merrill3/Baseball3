// The joint refit (R2.3c2 step 2; docs/overhaul/phase2-r23.md section 2, R2.3c2; state.md 200, "The carry spread"): the
// flight constants refit with the carry spread in. Every ball flies under a per-game air draw and a per-ball spin draw; its
// distance in the objective is the mean over the draws and its home run a probability over them (Gauss-Hermite quadrature),
// so a cell near the fence is a smooth share, as in MLB, not all or none. hookFrom is held at 13 (state.md 200 ruling 3: the
// hook stays pull-side). Proposes constants and the two spreads' SDs; changes no file under js/.
// Usage:
//   node tools/carryfit.js start --cache=V2 --start=A|B|C --sig=SPIN,AIR [--sample=15000] [--evals=300] --out=FILE.json
//   node tools/carryfit.js finish --cache=V2 --starts=A.json,B.json,C.json [--polish=60] [--threads=4] [--json=FILE]
// The draws (Claude's defaults, the form in state.md 200): spin, the per-ball draw, multiplies the ball's lift (its backspin
//   less its hook): max(0, 1 + SPIN z), no draw turning backspin to topspin; air, the per-game draw, multiplies the air's
//   density (drag and lift both, as a park's air does): 1 + AIR z. z standard normal, independent. The search uses 3 x 3
//   nodes; the report uses 5 x 3 (against 20,000 sampled draws, 3 to 15 nodes give the same mean and SD to ~1 ft).
// The lift draw's carry is not monotone: more lift lengthens a ball under ~28 degrees, barely moves one at 28-35 and shortens
//   a higher one, so its spread is smallest where the home runs are (as the split's ball part is: 8 ft at 25-35 degrees, 10-20
//   ft either side) and its mean sits a little under the plain flight (the refit takes that in).
// The starts (Claude's defaults): A R2.3c1's proposed constants with hookFrom 13; B tune.js today; C halfway between them
//   (each constant the geometric mean, hookFrom 13).
// The objective and the rest as tools/flightfit.js (cells, the home-run weight 100, every fifth game held out, the search on a
//   sample, a polish on every train ball, drag on 2024's balls with the shape held, 2025's and 2026's factors as info).
// The spreads: SPIN and AIR in the draw's own units come from tools/carrysplit.js's ball and game parts in feet, each divided
//   by the root mean square of the balls' sensitivities (feet of carry per unit of the draw, by a central difference), on the
//   balls whose carry falls 40+ ft short of the fence and whose launch angle is 25-50 degrees (BAND, below). finish re-splits
//   under the fitted constants and reports the SDs again, and the same constants under the all-angle SDs beside them (info).
'use strict';
const fs = require('fs');
const os = require('os');
const { Worker, isMainThread, parentPort, workerData } = require('worker_threads');
const { loadCore } = require('./lib/load');
const cache = require('./lib/audit/cache');
const F = require('./flightfit');
const CS = require('./carrysplit');

const KEYS = F.KEYS.filter((k) => k !== 'hookFrom'); // hookFrom held
const HOOK_FROM = 13, HR_W = 100, MIN_N = 30;
const EVC = [70, 85, 95, 100, 105, Infinity], LAC = [6, 10, 20, 25, 30, 35, 40, 50, 70];
const NCELL = (EVC.length - 1) * (LAC.length - 1) * 3;
const GH3 = { z: [0, Math.sqrt(3), -Math.sqrt(3)], w: [2 / 3, 1 / 6, 1 / 6] };
const GH5 = { z: [0, 1.3556261799742657, -1.3556261799742657, 2.8569700138728056, -2.8569700138728056], w: [0.5333333333333333, 0.2220759220056126, 0.2220759220056126, 0.011257411327720691, 0.011257411327720691] };

// One ball's flight over the draws: { r (mean landing), hr (probability), v (variance of the landing) }.
function spread(b, P, sig, qs, qa) {
  let r = 0, r2 = 0, hr = 0;
  for (let i = 0; i < qa.z.length; i++) {
    const air = 1 + sig.air * qa.z[i];
    for (let j = 0; j < qs.z.length; j++) {
      const w = qa.w[i] * qs.w[j], f = F.airFlight(b, P, air, Math.max(0, 1 + sig.spin * qs.z[j]));
      r += w * f.r; r2 += w * f.r * f.r; if (f.hr) hr += w;
    }
  }
  return { r: r, hr: hr, v: Math.max(0, r2 - r * r) };
}

// Sums over a set of balls (so workers can add them): per cell n and gap, squared gaps, expected and real home runs.
function sums(balls, P, sig, qs, qa) {
  const n = new Float64Array(NCELL), gap = new Float64Array(NCELL);
  let sq = 0, hr = 0, rhr = 0, vv = 0;
  for (const b of balls) {
    const f = sig.spin || sig.air ? spread(b, P, sig, qs, qa) : (() => { const x = F.airFlight(b, P); return { r: x.r, hr: x.hr ? 1 : 0, v: 0 }; })();
    const d = f.r - b.dist;
    n[b.cell]++; gap[b.cell] += d; sq += d * d; vv += f.v; hr += f.hr; if (b.res === 'home_run') rhr++;
  }
  return { n: Array.from(n), gap: Array.from(gap), sq, hr, rhr, vv, N: balls.length };
}
function add(a, b) { if (!a) return b; for (let i = 0; i < NCELL; i++) { a.n[i] += b.n[i]; a.gap[i] += b.gap[i]; } a.sq += b.sq; a.hr += b.hr; a.rhr += b.rhr; a.vv += b.vv; a.N += b.N; return a; }
function scoreOf(s) {
  let cs = 0, cn = 0;
  for (let c = 0; c < NCELL; c++) if (s.n[c] >= MIN_N) { const m = s.gap[c] / s.n[c]; cs += m * m; cn++; }
  const cellRms = Math.sqrt(cs / Math.max(1, cn)), hrGap = s.rhr ? s.hr / s.rhr - 1 : 0;
  return { J: cellRms * cellRms + (HR_W * hrGap) ** 2, cellRms, ballRms: Math.sqrt(s.sq / Math.max(1, s.N)), spreadSd: Math.sqrt(s.vv / Math.max(1, s.N)), hr: s.hr, rhr: s.rhr, hrGap, cells: cn };
}

// The search's parameters: each constant as a log factor of the start (hookFrom held).
const toP = (base, x) => { const P = Object.assign({}, base); KEYS.forEach((k, i) => { P[k] = base[k] * Math.exp(x[i]); }); P.hookFrom = HOOK_FROM; return P; };

// The sensitivities and the spreads in the draws' units from the feet the split gives (on the main set, launch angles in BAND).
// -> { spin, air, ft, all: the same over every launch angle (info), bands }
// BAND (Claude's default): 25-50 degrees, where the home runs are. One lift draw for every angle doesn't fit the split: the
// ball part implies a spin SD of ~0.8-0.9 at 6-15 degrees (where hit_distance_sc is most sensitive to the launch angle's own
// measuring) and ~0.35-0.6 at 25-50, so an all-angle SD (~0.53 under the fitted constants, against 0.39) would widen the home-run band's spread by a third.
const BAND = [25, 50];
function sigmaOf(balls, P, band) {
  band = band || BAND;
  CS.carryAll(balls, P);
  const all = balls.filter((b) => b.carry < b.fence - CS.MARGIN), h = 0.05;
  for (const b of all) {
    const nb = Object.assign({}, b, { fence: Infinity });
    b.dSpin = (F.airFlight(nb, P, 1, 1 + h).r - F.airFlight(nb, P, 1, 1 - h).r) / (2 * h);
    b.dAir = (F.airFlight(nb, P, 1 + h, 1).r - F.airFlight(nb, P, 1 - h, 1).r) / (2 * h);
  }
  const rmsOf = (set, k) => Math.sqrt(set.reduce((t, b) => t + b[k] * b[k], 0) / set.length);
  const sAll = CS.splitAll(all);
  const allOut = { spin: Math.sqrt(sAll.ft.ball) / rmsOf(all, 'dSpin'), air: Math.sqrt(sAll.ft.game) / rmsOf(all, 'dAir'),
    ft: { park: Math.sqrt(sAll.ft.park), game: Math.sqrt(sAll.ft.game), ball: Math.sqrt(sAll.ft.ball) } };
  const short = all.filter((b) => b.la >= band[0] && b.la < band[1]);
  const s = CS.splitAll(short), rs = rmsOf(short, 'dSpin'), ra = rmsOf(short, 'dAir');
  const ft = { park: Math.sqrt(s.ft.park), game: Math.sqrt(s.ft.game), ball: Math.sqrt(s.ft.ball) };
  // How well the form fits: the spin SD each launch-angle band's ball part implies (one SD for all is the form).
  const bands = [6, 15, 25, 35, 50, 70].slice(0, -1).map((lo, i, a) => {
    const hi = [6, 15, 25, 35, 50, 70][i + 1], set = all.filter((b) => b.la >= lo && b.la < hi);
    if (set.length < 2000) return null;
    const sp = CS.splitAll(set), rss = rmsOf(set, 'dSpin'), ras = rmsOf(set, 'dAir');
    return { la: lo + '-' + hi, balls: set.length, ballFt: +Math.sqrt(sp.ft.ball).toFixed(1), gameFt: +Math.sqrt(sp.ft.game).toFixed(1), dSpin: +rss.toFixed(1), dAir: +ras.toFixed(1),
      spin: +(Math.sqrt(sp.ft.ball) / rss).toFixed(3), air: +(Math.sqrt(sp.ft.game) / ras).toFixed(4) };
  }).filter(Boolean);
  return { spin: ft.ball / rs, air: ft.game / ra, ft, dSpin: rs, dAir: ra, band, balls: short.length, all: allOut, bands, split: s };
}

async function load(dir, B3) {
  const { balls, drop } = await F.readBalls(dir, B3, { years: [2024, 2025, 2026], extra: ['batter'] });
  for (const b of balls) { b.park = b.home; b.game = b.pk; }
  return { balls, drop };
}

function startConsts(which, B3) {
  const today = Object.assign(F.oldBall(B3)), c1 = CS.constsOf('c1', B3);
  if (which === 'A') return Object.assign({}, c1, { hookFrom: HOOK_FROM });
  if (which === 'B') return Object.assign({}, today, { hookFrom: HOOK_FROM });
  if (which === 'C') { const P = Object.assign({}, today); for (const k of KEYS) P[k] = Math.sqrt(today[k] * c1[k]); P.hookFrom = HOOK_FROM; return P; }
  throw new Error('start is A, B or C');
}

// A pool of workers, each holding a share of the balls; eval(P, sig, nodes) -> summed sums.
function pool(balls, threads) {
  const parts = Array.from({ length: threads }, () => []);
  balls.forEach((b, i) => parts[i % threads].push(b));
  const ws = parts.map((p) => new Worker(__filename, { workerData: { balls: p } }));
  return {
    eval: (P, sig, five) => Promise.all(ws.map((w) => new Promise((res) => { w.once('message', res); w.postMessage({ P, sig, five }); }))).then((rs) => rs.reduce((a, b) => add(a, b), null)),
    close: () => ws.forEach((w) => w.terminate())
  };
}

async function nmAsync(f, x0, step, maxEvals) {
  const n = x0.length;
  let pts = [x0.slice()].concat(x0.map((_, i) => { const p = x0.slice(); p[i] += step[i]; return p; }));
  let vals = []; for (const p of pts) vals.push(await f(p));
  let evals = n + 1;
  while (evals < maxEvals) {
    const ord = vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]);
    pts = ord.map((i) => pts[i]); vals = ord.map((i) => vals[i]);
    if (Math.abs(vals[n] - vals[0]) < 1e-6 * (1 + Math.abs(vals[0]))) break;
    const c = new Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let k = 0; k < n; k++) c[k] += pts[i][k] / n;
    const at = (a) => c.map((ck, k) => ck + a * (pts[n][k] - ck));
    const xr = at(-1), fr = await f(xr); evals++;
    if (fr < vals[0]) { const xe = at(-2), fe = await f(xe); evals++; if (fe < fr) { pts[n] = xe; vals[n] = fe; } else { pts[n] = xr; vals[n] = fr; } }
    else if (fr < vals[n - 1]) { pts[n] = xr; vals[n] = fr; }
    else {
      const xc = fr < vals[n] ? at(-0.5) : at(0.5), fc = await f(xc); evals++;
      if (fc < Math.min(fr, vals[n])) { pts[n] = xc; vals[n] = fc; }
      else { for (let i = 1; i <= n; i++) { pts[i] = pts[i].map((x, k) => pts[0][k] + 0.5 * (x - pts[0][k])); vals[i] = await f(pts[i]); evals++; } }
    }
  }
  const best = vals.indexOf(Math.min.apply(null, vals));
  return { x: pts[best], f: vals[best], evals };
}
async function goldenAsync(f, lo, hi, tol) {
  const g = (Math.sqrt(5) - 1) / 2;
  let a = lo, b = hi, c = b - g * (b - a), d = a + g * (b - a), fc = await f(c), fd = await f(d);
  while (b - a > tol) { if (fc < fd) { b = d; d = c; fd = fc; c = b - g * (b - a); fc = await f(c); } else { a = c; c = d; fc = fd; d = a + g * (b - a); fd = await f(d); } }
  return (a + b) / 2;
}

const pick = (P) => Object.fromEntries(F.KEYS.concat(['dragRef']).map((k) => [k, P[k]]));

async function main() {
  const argv = process.argv.slice(2), mode = argv[0];
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const dir = opt('cache', null);
  if (!dir || (mode !== 'start' && mode !== 'finish')) { console.error('usage: see the header of tools/carryfit.js'); process.exit(2); }
  const t0 = Date.now(), say = (s) => console.log('[' + Math.round((Date.now() - t0) / 1000) + ' s] ' + s);
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const { balls, drop } = await load(dir, B3);
  const train = balls.filter((b) => !b.held), held = balls.filter((b) => b.held);
  say('air balls ' + balls.length + ' (train ' + train.length + ', held out ' + held.length + ')');

  if (mode === 'start') {
    const which = opt('start', 'A'), [spin, air] = opt('sig', '0,0').split(',').map(Number), sig = { spin, air };
    const P0 = startConsts(which, B3);
    const nS = +opt('sample', '15000'), k = Math.max(1, Math.floor(train.length / nS)), sample = train.filter((_, i) => i % k === 0);
    let evals = 0;
    const f = async (x) => { evals++; return scoreOf(sums(sample, toP(P0, x), sig, GH3, GH3)).J; };
    const x0 = KEYS.map(() => 0), step = KEYS.map(() => 0.15);
    const J0 = await f(x0);
    const r = await nmAsync(f, x0, step, +opt('evals', '300'));
    const P = toP(P0, r.x), s = scoreOf(sums(sample, P, sig, GH3, GH3));
    say('start ' + which + ' (sample ' + sample.length + ', spin ' + spin + ', air ' + air + '): J ' + J0.toFixed(1) + ' -> ' + r.f.toFixed(1) + ' in ' + r.evals + ' evaluations; cell rms ' + s.cellRms.toFixed(2) + ', home runs ' + s.hr.toFixed(0) + ' [' + s.rhr + ']');
    fs.writeFileSync(opt('out'), JSON.stringify({ start: which, sig, sample: sample.length, evals: r.evals, J0, J: r.f, cellRms: s.cellRms, hrGap: s.hrGap, from: pick(P0), consts: pick(P) }, null, 1) + '\n');
    return;
  }

  // finish: the best start polished on every train ball, drag on 2024, the spreads re-measured, the report.
  const threads = +opt('threads', String(Math.min(4, os.cpus().length)));
  const starts = opt('starts', '').split(',').filter(Boolean).map((f) => JSON.parse(fs.readFileSync(f, 'utf8')));
  if (!starts.length) { console.error('finish needs --starts'); process.exit(2); }
  const sig0 = starts[0].sig;
  const P_T = pool(train, threads);
  const J = async (P, sig, five) => scoreOf(await P_T.eval(P, sig, five));
  const rows = [];
  for (const s of starts) { const r = await J(Object.assign(F.oldBall(B3), s.consts), sig0); rows.push({ start: s.start, sampleJ: s.J, trainJ: r.J, cellRms: r.cellRms, hrGap: r.hrGap, ballRms: r.ballRms, consts: s.consts, from: s.from }); }
  rows.sort((a, b) => a.trainJ - b.trainJ);
  say('starts on every train ball: ' + rows.map((r) => r.start + ' J ' + r.trainJ.toFixed(2) + ' (cell rms ' + r.cellRms.toFixed(2) + ', HR ' + (100 * r.hrGap).toFixed(1) + '%)').join('; '));
  const best = Object.assign(F.oldBall(B3), rows[0].consts);
  const fit = async (Pstart, sig, evals) => {
    const r = await nmAsync(async (x) => (await J(toP(Pstart, x), sig)).J, KEYS.map(() => 0), KEYS.map(() => 0.04), evals);
    return toP(Pstart, r.x);
  };
  let sig = sig0, shape = await fit(best, sig, +opt('polish', '60'));
  say('polish: ' + JSON.stringify(pick(shape)));
  // The spreads re-measured under the polished constants; one more polish if either moved more than 5%.
  const sp1 = sigmaOf(balls, shape);
  say('spreads under the polished constants: spin ' + sp1.spin.toFixed(4) + ' (was ' + sig.spin + '), air ' + sp1.air.toFixed(4) + ' (was ' + sig.air + '); ball ' + sp1.ft.ball.toFixed(1) + ' ft, game ' + sp1.ft.game.toFixed(1) + ' ft, park ' + sp1.ft.park.toFixed(1) + ' ft');
  let rounds = 1;
  if (Math.abs(sp1.spin / sig.spin - 1) > 0.05 || Math.abs(sp1.air / sig.air - 1) > 0.05) {
    sig = { spin: +sp1.spin.toFixed(4), air: +sp1.air.toFixed(4) };
    shape = await fit(shape, sig, +opt('polish', '60')); rounds++;
    say('second polish with the re-measured spreads: ' + JSON.stringify(pick(shape)));
  }
  const spF = sigmaOf(balls, shape), sigF = { spin: +spF.spin.toFixed(4), air: +spF.air.toFixed(4) };
  P_T.close();
  // Drag on 2024's train balls (shape held), then 2025's and 2026's factors (info).
  const byYear = (y) => pool(train.filter((b) => b.year === y), threads);
  const dragOn = async (y, P) => { const pl = byYear(y); try { return await goldenAsync(async (d) => scoreOf(await pl.eval(Object.assign({}, P, { drag: d }), sigF)).J, P.drag * 0.85, P.drag * 1.18, P.drag * 2e-4); } finally { pl.close(); } };
  const d24 = await dragOn(2024, shape);
  const after = F.rounded(Object.assign({}, shape, { drag: d24 }));
  const d25 = await dragOn(2025, after), d26 = await dragOn(2026, after);
  say('drag on 2024 ' + d24.toPrecision(4) + '; 2025 x' + (d25 / after.drag).toFixed(3) + ', 2026 x' + (d26 / after.drag).toFixed(3));
  // The report (5 x 3 nodes): train, held out, by season, the cells, home runs by exit speed x launch angle; beside the same
  // constants with no spread, R2.3c1's proposal and today's.
  const today = Object.assign(F.oldBall(B3)), c1 = CS.constsOf('c1', B3);
  const table = async (P, sig) => {
    const per = await Promise.all([train, held].map(async (set) => { const pl = pool(set, threads); try { return scoreOf(await pl.eval(P, sig, true)); } finally { pl.close(); } }));
    const years = {};
    for (const y of [2024, 2025, 2026]) { const pl = pool(balls.filter((b) => b.year === y), threads); try { const s = scoreOf(await pl.eval(P, sig, true)); years[y] = { hr: +s.hr.toFixed(0), rhr: s.rhr, ballRms: +s.ballRms.toFixed(1) }; } finally { pl.close(); } }
    return { train: per[0], held: per[1], years };
  };
  const zero = { spin: 0, air: 0 }, sigAll = { spin: +spF.all.spin.toFixed(4), air: +spF.all.air.toFixed(4) };
  const rep = { after: await table(after, sigF), afterAllAngles: await table(after, sigAll), afterNoSpread: await table(after, zero), c1: await table(c1, zero), today: await table(today, zero), todaySpread: await table(today, sigF) };
  // Cells and the EV x LA home-run table (all balls, 5 x 3 nodes), and the side check's cell.
  const cellT = Array.from({ length: NCELL }, () => ({ n: 0, real: 0, eng: 0, hr: 0, ehr: 0, c1: 0 }));
  const evla = Array.from({ length: (EVC.length - 1) * (LAC.length - 1) }, () => ({ n: 0, hr: 0, ehr: 0, c1hr: 0 }));
  const sideReal = [], sideEng = [], sideVar = [];
  for (const b of balls) {
    const f = spread(b, after, sigF, GH5, GH3), g = F.airFlight(b, c1), c = cellT[b.cell], e = evla[b.evi * (LAC.length - 1) + b.lai];
    c.n++; c.real += b.dist; c.eng += f.r; c.c1 += g.r; if (b.res === 'home_run') { c.hr++; e.hr++; } c.ehr += f.hr; e.n++; e.ehr += f.hr; if (g.hr) e.c1hr++;
    if (b.ev >= 98 && b.ev < 102 && b.la >= 26 && b.la < 30) { sideReal.push(b.dist); sideEng.push(f.r); sideVar.push(f.v); }
  }
  const sdv = (xs) => { const m = xs.reduce((a, b) => a + b, 0) / xs.length; return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1)); };
  const side = { balls: sideReal.length, real: +sdv(sideReal).toFixed(1), engine: +Math.sqrt(sdv(sideEng) ** 2 + sideVar.reduce((a, b) => a + b, 0) / sideVar.length).toFixed(1), engineNoSpread: +sdv(sideEng).toFixed(1) };
  const sp = sigmaOf(balls, after);
  const res = {
    tool: 'carryfit', built: new Date().toISOString().slice(0, 10), cache: cache.manifestHash(dir),
    balls: { all: balls.length, train: train.length, held: held.length, dropped: drop },
    rule: { hookFrom: HOOK_FROM, draws: 'spin: lift x (1 + spin z) per ball; air: density x (1 + air z) per game', nodes: { search: '3 x 3', report: '5 spin x 3 air' }, hrWeight: HR_W, held: 'game_pk % 5 == 0' },
    starts: rows.map((r) => ({ start: r.start, sampleJ: +r.sampleJ.toFixed(2), trainJ: +r.trainJ.toFixed(2), cellRms: +r.cellRms.toFixed(2), hrGap: +(100 * r.hrGap).toFixed(2), consts: r.consts, from: r.from })),
    rounds, sigStart: sig0, sigma: sigF, sigmaAllAngles: sigAll,
    spreadFt: { band: sp.band, balls: sp.balls, park: +sp.ft.park.toFixed(1), game: +sp.ft.game.toFixed(1), ball: +sp.ft.ball.toFixed(1), dSpin: +sp.dSpin.toFixed(1), dAir: +sp.dAir.toFixed(1),
      allAngles: { park: +sp.all.ft.park.toFixed(1), game: +sp.all.ft.game.toFixed(1), ball: +sp.all.ft.ball.toFixed(1), spin: +sp.all.spin.toFixed(4), air: +sp.all.air.toFixed(4) }, bands: sp.bands },
    before: pick(today), c1: pick(c1), proposed: pick(after),
    drag: { y2024: after.drag, factor2025: +(d25 / after.drag).toFixed(4), factor2026: +(d26 / after.drag).toFixed(4) },
    report: Object.fromEntries(Object.entries(rep).map(([k, v]) => [k, { train: { cellRms: +v.train.cellRms.toFixed(2), ballRms: +v.train.ballRms.toFixed(1), spreadSd: +v.train.spreadSd.toFixed(1), hr: +v.train.hr.toFixed(0), rhr: v.train.rhr },
      held: { cellRms: +v.held.cellRms.toFixed(2), ballRms: +v.held.ballRms.toFixed(1), hr: +v.held.hr.toFixed(0), rhr: v.held.rhr }, years: v.years }])),
    sideCheck: side,
    cells: cellT.map((c, i) => ({ ev: EVC[Math.floor(i / 3 / (LAC.length - 1))], la: LAC[Math.floor(i / 3) % (LAC.length - 1)], spray: ['pulled', 'center', 'opposite'][i % 3], n: c.n,
      real: c.n ? +(c.real / c.n).toFixed(1) : null, after: c.n ? +(c.eng / c.n).toFixed(1) : null, c1: c.n ? +(c.c1 / c.n).toFixed(1) : null, hr: c.hr, hrAfter: +c.ehr.toFixed(1) })),
    hr: evla.map((c, i) => ({ ev: EVC[Math.floor(i / (LAC.length - 1))], la: LAC[i % (LAC.length - 1)], n: c.n, real: c.hr, after: +c.ehr.toFixed(0), c1: c.c1hr }))
  };
  say('proposed: ' + JSON.stringify(res.proposed) + '; spreads spin ' + sigF.spin + ', air ' + sigF.air);
  for (const k in res.report) say(k.padEnd(14) + JSON.stringify(res.report[k]));
  say('side check: ' + JSON.stringify(side));
  console.log('\nhome runs by exit speed x launch angle, real / after (expected) / R2.3c1; columns ' + LAC.slice(0, -1).join(', '));
  for (let i = 0; i < EVC.length - 1; i++) console.log(String(EVC[i]).padStart(4) + ' ' + res.hr.slice(i * (LAC.length - 1), (i + 1) * (LAC.length - 1)).map((c) => (c.real + '/' + c.after + '/' + c.c1).padStart(16)).join(''));
  console.log('\ndistance gap (engine mean - real, ft) by cell, R2.3c1 > after; three lines a row (pulled / center / opposite)');
  for (let i = 0; i < EVC.length - 1; i++) for (let k = 0; k < 3; k++) console.log((k ? '    ' : String(EVC[i]).padStart(4)) + ' ' + ['pulled', 'center', 'opposite'][k].padEnd(8) + LAC.slice(0, -1).map((_, j) => {
    const c = res.cells[(i * (LAC.length - 1) + j) * 3 + k];
    return c.n >= MIN_N ? ((c.c1 - c.real).toFixed(0) + '>' + (c.after - c.real).toFixed(0)).padStart(10) : ('(' + c.n + ')').padStart(10);
  }).join(''));
  if (opt('json', null)) fs.writeFileSync(opt('json', null), JSON.stringify(res, null, 1) + '\n');
  say('done');
}

if (!isMainThread) {
  const balls = workerData.balls;
  parentPort.on('message', (m) => parentPort.postMessage(sums(balls, m.P, m.sig, m.five ? GH5 : GH3, GH3)));
} else if (require.main === module) { console.error('carryfit.js is retired with the flight it fits (state.md 513; tools/flightfit.js says more).'); process.exit(2); }
module.exports = { spread, sums, scoreOf, sigmaOf, startConsts, GH3, GH5, KEYS, HOOK_FROM, BAND };
