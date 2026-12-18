'use strict';
// R2.3j2 (docs/overhaul/phase2-r23.md section 6.2): the slice's form, fitted. Measuring only: proposes two values, changes
// nothing under js/ or tune.js. The form lives here, at fit time.
// Today (js/core/ball.js 99): back = min(1, la / liftFull) x max(0, 1 - sliceLift x max(0, -side)). sliceLift is one constant,
// and d4b (state.md 230 step 1) showed it can't shorten the 10-30 degree opposite balls without lengthening the 40-70 degree ones.
// Here sliceLift becomes a function of launch angle with ONE new shape term, fitted jointly with sliceLift:
//   lin: sliceLift x max(0, 1 - la / sliceTop)      (a linear fall to 0 at sliceTop degrees)
//   cos: sliceLift x cos(la)^k
// Both reduce to today's form (sliceTop -> infinity, k = 0).
// Usage:
//   node tools/lib/audit/r23j2/sliceform.js fit CACHE_V2 --form=lin|cos [--evals=45] [--obj=dist] [--json=FILE]
//     (--obj=dist: the opposite cells' rms alone, no HR term; reported beside the joint fit, as d4b's distance-only optimum)
//   node tools/lib/audit/r23j2/sliceform.js report CACHE_V2 --fits=lin.json,cos.json [--json=FILE]
// How (Claude's defaults, carried from d4b's slicefit.js so the numbers compare):
// - The balls and cells are tools/flightfit.js's (readBalls: 6-70 deg, 70+ mph, |spray| <= 45, Denver out; every fifth game
//   held out). Opposite field = 15+ degrees toward the opposite field (cell % 3 == 2).
// - Each ball flies over the carry spread (BALL.spinSd, airSd) by Gauss-Hermite quadrature, as tools/carryfit.js: 3 x 3 nodes
//   in the search, 5 x 3 in the report. Every other flight constant held at c3's (tune.js today).
// - The objective, d4b's: the opposite cells' rms^2 + (100 x their home runs' relative gap)^2, on the train balls.
// - The search: Nelder-Mead (flightfit.js's) on the two numbers, from sliceLift 0.016 and a mid shape (sliceTop 60, k 2).
// - The per-angle sliceLift goes into airFlight through one mutated copy of the constants per ball (airFlight reads
//   sliceLift only in that one product), so the flight itself is flightfit.js's unchanged.
const fs = require('fs');
const { loadCore } = require('../../load');
const F = require('../../../flightfit');
const CF = require('../../../carryfit');

const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const MIN_N = 30, HR_W = 100, D2R = Math.PI / 180;
const EVL = [70, 85, 95, 100, 105], LAL = [6, 10, 20, 25, 30, 35, 40, 50];

// The angle factor g(la) for a form and its shape value.
function gOf(form, shape) {
  if (form === 'flat') return () => 1;
  if (form === 'lin') return (la) => Math.max(0, 1 - la / shape);
  if (form === 'cos') return (la) => Math.pow(Math.cos(la * D2R), shape);
  throw new Error('form ' + form);
}

// Fly every ball at (form, sliceLift, shape); sets b._f = { r, hr }.
function flyAll(balls, P0, sig, form, sl, shape, five) {
  const g = gOf(form, shape), P = Object.assign({}, P0), qs = five ? CF.GH5 : CF.GH3;
  for (const b of balls) { P.sliceLift = sl * g(b.la); b._f = CF.spread(b, P, sig, qs, CF.GH3); }
}

// Stats on a set after flyAll: cell rms, mean gap, HR, J.
function stats(balls, pick) {
  const cells = new Map(); let hr = 0, rhr = 0, gap = 0, n = 0;
  for (const b of balls) {
    if (pick && !pick(b)) continue;
    const d = b._f.r - b.dist, c = cells.get(b.cell) || { n: 0, g: 0 }; c.n++; c.g += d; cells.set(b.cell, c);
    gap += d; n++; hr += b._f.hr; if (b.res === 'home_run') rhr++;
  }
  let s = 0, k = 0; for (const c of cells.values()) if (c.n >= MIN_N) { s += (c.g / c.n) ** 2; k++; }
  const cellRms = Math.sqrt(s / Math.max(1, k)), hrGap = rhr ? hr / rhr - 1 : 0;
  return { n, cellRms, cells: k, meanGap: n ? gap / n : 0, hr, rhr, hrGap, J: cellRms * cellRms + (HR_W * hrGap) ** 2 };
}

function hrRates(balls) {
  const out = {};
  const sets = { air: balls, fly: balls.filter((b) => b.la >= 25 && b.la <= 50) };
  for (const k in sets) for (const [tag, f] of [['all', () => true], ['95+', (b) => b.ev >= 95]]) {
    const s = sets[k].filter(f), real = s.filter((b) => b.res === 'home_run').length, eng = s.reduce((t, b) => t + b._f.hr, 0);
    out[k + ' ' + tag] = { n: s.length, real: +(100 * real / s.length).toFixed(2), engine: +(100 * eng / s.length).toFixed(2) };
  }
  return out;
}

async function load(dir) {
  const B3 = loadCore(); B3.tune.BALL.live = 1;
  const P0 = Object.assign({}, B3.tune.BALL), sig = { spin: P0.spinSd, air: P0.airSd };
  const { balls } = await F.readBalls(dir, B3, { years: [2024, 2025, 2026] });
  return { P0, sig, balls };
}

(async () => {
  const mode = process.argv[2], dir = process.argv[3];
  const t0 = Date.now(), say = (s) => console.log('[' + Math.round((Date.now() - t0) / 1000) + ' s] ' + s);
  const { P0, sig, balls } = await load(dir);
  const opp = balls.filter((b) => b.cell % 3 === 2), train = opp.filter((b) => !b.held), held = opp.filter((b) => b.held);
  say('air balls ' + balls.length + '; opposite field ' + opp.length + ' (train ' + train.length + ', held ' + held.length + ')');

  if (mode === 'fit') {
    const form = arg('form'), evals = +arg('evals', 45);
    const lo = form === 'lin' ? 10 : 0; // sliceTop above the 6-degree floor of the balls; k >= 0
    const J = (x) => {
      const sl = Math.max(0, x[0]), sh = Math.max(lo, x[1]);
      flyAll(train, P0, sig, form, sl, sh, false); const s = stats(train);
      say(form + ' sliceLift ' + sl.toFixed(5) + ' shape ' + sh.toFixed(3) + ': rms ' + s.cellRms.toFixed(2) + ', HR gap ' + (100 * s.hrGap).toFixed(1) + ' %, J ' + s.J.toFixed(1));
      return arg('obj') === 'dist' ? s.cellRms * s.cellRms : s.J;
    };
    const x0 = form === 'lin' ? [0.016, 60] : [0.016, 2], step = form === 'lin' ? [0.006, 25] : [0.006, 2];
    const r = F.nelderMead(J, x0, step, evals);
    const fit = { form, obj: arg('obj', 'joint'), sliceLift: Math.max(0, r.x[0]), shape: Math.max(lo, r.x[1]), J: r.f, evals: r.evals };
    say('fit ' + JSON.stringify(fit));
    if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(fit, null, 1) + '\n');
    return;
  }

  if (mode === 'report') {
    const cands = [{ name: 'today', form: 'flat', sliceLift: P0.sliceLift, shape: 0 }, { name: 'd4b 0.0164', form: 'flat', sliceLift: 0.0164, shape: 0 }];
    for (const f of (arg('fits') || '').split(',').filter(Boolean)) {
      const j = JSON.parse(fs.readFileSync(f, 'utf8'));
      const sl = +j.sliceLift.toFixed(4), sh = j.form === 'lin' ? +j.shape.toFixed(1) : +j.shape.toFixed(2); // rounded as tune.js would hold them
      cands.push({ name: j.form + ' (fit)', form: j.form, sliceLift: sl, shape: sh, raw: j });
    }
    const rep = [], cellTab = {};
    for (const c of cands) {
      flyAll(balls, P0, sig, c.form, c.sliceLift, c.shape, true);
      const isOpp = (b) => b.cell % 3 === 2;
      const r = Object.assign({}, c, {
        oppTrain: stats(train), oppHeld: stats(held), opp: stats(opp),
        gap10_30: stats(opp, (b) => b.la >= 10 && b.la < 30).meanGap, gap35_50: stats(opp, (b) => b.la >= 35 && b.la < 50).meanGap,
        gap50_70: stats(opp, (b) => b.la >= 50).meanGap,
        center: stats(balls, (b) => b.cell % 3 === 1), all: stats(balls), rates: hrRates(opp)
      });
      for (const b of opp) { const t = cellTab[b.cell] = cellTab[b.cell] || { ev: b.evi, la: b.lai, n: 0, real: 0, rhr: 0, gap: {}, hr: {} }; if (c === cands[0]) { t.n++; t.real += b.dist; if (b.res === 'home_run') t.rhr++; } t.gap[c.name] = (t.gap[c.name] || 0) + b._f.r - b.dist; t.hr[c.name] = (t.hr[c.name] || 0) + b._f.hr; }
      rep.push(r);
      say(c.name + ' (' + c.form + ' sliceLift ' + c.sliceLift + ' shape ' + c.shape + '): opp cell rms train ' + r.oppTrain.cellRms.toFixed(2) + ' held ' + r.oppHeld.cellRms.toFixed(2) +
        '; mean gap ' + r.opp.meanGap.toFixed(1) + ' (10-30: ' + r.gap10_30.toFixed(1) + ', 35-50: ' + r.gap35_50.toFixed(1) + ', 50-70: ' + r.gap50_70.toFixed(1) + ')' +
        '; opp HR ' + r.opp.hr.toFixed(0) + ' [' + r.opp.rhr + '] ' + (100 * r.opp.hrGap).toFixed(1) + ' %; center rms ' + r.center.cellRms.toFixed(2) +
        '; all cells rms ' + r.all.cellRms.toFixed(2) + ' over ' + r.all.cells + ', all HR ' + r.all.hr.toFixed(0) + ' [' + r.all.rhr + '] ' + (100 * r.all.hrGap).toFixed(1) + ' %');
      for (const k in r.rates) console.log('    opp ' + k.padEnd(8) + ' n ' + r.rates[k].n + ': real ' + r.rates[k].real + ' %, engine ' + r.rates[k].engine + ' %');
      void isOpp;
    }
    console.log('\nopposite cells (5 x 3 nodes, all seasons): ev  la  n  real ft | gap ft: ' + cands.map((c) => c.name).join(' / ') + ' | HR real: ' + cands.map((c) => c.name).join(' / '));
    const keys = Object.keys(cellTab).map(Number).sort((a, b) => a - b);
    for (const k of keys) {
      const t = cellTab[k]; if (t.n < MIN_N) continue;
      console.log('  ' + String(EVL[t.ev]).padStart(3) + ' ' + String(LAL[t.la]).padStart(2) + ' ' + String(t.n).padStart(5) + ' ' + (t.real / t.n).toFixed(0).padStart(4) + ' | ' +
        cands.map((c) => (t.gap[c.name] / t.n).toFixed(1).padStart(6)).join(' ') + ' | ' + t.rhr + ': ' + cands.map((c) => t.hr[c.name].toFixed(0)).join(' / '));
    }
    if (arg('json')) {
      const strip = (s) => Object.fromEntries(Object.entries(s).map(([k, v]) => [k, typeof v === 'number' ? +v.toFixed(4) : v]));
      fs.writeFileSync(arg('json'), JSON.stringify({ candidates: rep.map((r) => ({ name: r.name, form: r.form, sliceLift: r.sliceLift, shape: r.shape, oppTrain: strip(r.oppTrain), oppHeld: strip(r.oppHeld), opp: strip(r.opp),
        gap10_30: +r.gap10_30.toFixed(2), gap35_50: +r.gap35_50.toFixed(2), gap50_70: +r.gap50_70.toFixed(2), center: strip(r.center), all: strip(r.all), rates: r.rates })),
      cells: keys.filter((k) => cellTab[k].n >= MIN_N).map((k) => { const t = cellTab[k]; return { ev: EVL[t.ev], la: LAL[t.la], n: t.n, real: +(t.real / t.n).toFixed(1), rhr: t.rhr,
        gap: Object.fromEntries(Object.entries(t.gap).map(([n, g]) => [n, +(g / t.n).toFixed(2)])), hr: Object.fromEntries(Object.entries(t.hr).map(([n, h]) => [n, +h.toFixed(1)])) }; }) }, null, 1) + '\n');
    }
    say('done');
    return;
  }
  throw new Error('mode: fit | report');
})().catch((e) => { console.error(e); process.exit(1); });
