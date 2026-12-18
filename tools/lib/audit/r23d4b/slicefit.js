'use strict';
// R2.3d4b step 1 (docs/overhaul/phase2-r23.md section 2; state.md 229): BALL.sliceLift refit alone on audit cache v2's real air
// balls, every other flight constant held at today's (c3's), on the opposite-field cells only (15+ deg toward the opposite field).
// Measuring only: proposes a value, changes nothing under js/.
// Usage: node tools/lib/audit/r23d4b/slicefit.js CACHE_V2 [--json=FILE]
// How (Claude's defaults):
// - The balls and cells are tools/flightfit.js's (readBalls: 6-70 deg, 70+ mph, Denver out; every fifth game held out).
// - Each ball flies over the carry spread (BALL.spinSd, airSd) by Gauss-Hermite quadrature, as tools/carryfit.js (c2's fit, which
//   set today's constants with the spread in): its distance is the mean over the draws and its home run a probability. 3 x 3 nodes
//   in the search, 5 x 3 in the report.
// - The objective, as flightfit.js's on the opposite-field cells only: their cell rms^2 + (100 x their home runs' relative gap)^2.
//   A distance-only optimum (the cells' rms alone) is reported beside it.
// - The "replay's" opposite-field HR rate: HR per ball on the opposite field, real against the engine's expected (with the draws)
//   and plain (no draws, as tools/replay.js passes spinZ 0, airZ 0), on every opposite air ball and on d4's fly balls (25-50 deg),
//   all and 95+ mph.
const path = require('path');
const fs = require('fs');
const { loadCore } = require('../../load');
const F = require('../../../flightfit');
const CF = require('../../../carryfit');

const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const MIN_N = 30, HR_W = 100;

function fly(b, P, sig, five) {
  if (!sig) { const f = F.airFlight(b, P); return { r: f.r, hr: f.hr ? 1 : 0 }; }
  return CF.spread(b, P, sig, five ? CF.GH5 : CF.GH3, CF.GH3);
}

// Per-cell gaps and home runs on a set: { cellRms, cells, meanGap, hr, rhr, hrGap, J }
function stats(balls, P, sig, five) {
  const cells = new Map(); let hr = 0, rhr = 0, gap = 0;
  for (const b of balls) {
    const f = fly(b, P, sig, five), d = f.r - b.dist;
    const c = cells.get(b.cell) || { n: 0, g: 0 }; c.n++; c.g += d; cells.set(b.cell, c);
    gap += d; hr += f.hr; if (b.res === 'home_run') rhr++;
    b._f = f;
  }
  let s = 0, n = 0; for (const c of cells.values()) if (c.n >= MIN_N) { s += (c.g / c.n) ** 2; n++; }
  const cellRms = Math.sqrt(s / Math.max(1, n)), hrGap = rhr ? hr / rhr - 1 : 0;
  return { cellRms, cells: n, meanGap: gap / balls.length, hr, rhr, hrGap, J: cellRms * cellRms + (HR_W * hrGap) ** 2, n: balls.length };
}

function hrRates(balls) { // after stats() set b._f
  const out = {};
  const sets = { air: balls, fly: balls.filter((b) => b.la >= 25 && b.la <= 50) };
  for (const k in sets) for (const [tag, f] of [['all', () => true], ['95+', (b) => b.ev >= 95]]) {
    const s = sets[k].filter(f), real = s.filter((b) => b.res === 'home_run').length, eng = s.reduce((t, b) => t + b._f.hr, 0);
    out[k + ' ' + tag] = { n: s.length, real: +(100 * real / s.length).toFixed(2), engine: +(100 * eng / s.length).toFixed(2) };
  }
  return out;
}

(async () => {
  const dir = process.argv[2];
  const t0 = Date.now(), say = (s) => console.log('[' + Math.round((Date.now() - t0) / 1000) + ' s] ' + s);
  const B3 = loadCore(); B3.tune.BALL.live = 1;
  const P0 = Object.assign({}, B3.tune.BALL), sig = { spin: P0.spinSd, air: P0.airSd };
  const { balls } = await F.readBalls(dir, B3, { years: [2024, 2025, 2026] });
  const opp = balls.filter((b) => b.cell % 3 === 2), train = opp.filter((b) => !b.held), held = opp.filter((b) => b.held);
  say('air balls ' + balls.length + '; opposite field ' + opp.length + ' (train ' + train.length + ', held ' + held.length + ')');
  const at = (s) => Object.assign({}, P0, { sliceLift: s });
  // A scan (train, 3x3 nodes), then golden on both objectives.
  const scan = [];
  for (let s = 0.004; s <= 0.0301; s += 0.002) { const r = stats(train, at(s), sig); scan.push({ sliceLift: +s.toFixed(3), cellRms: +r.cellRms.toFixed(2), meanGap: +r.meanGap.toFixed(2), hrGap: +(100 * r.hrGap).toFixed(1), J: +r.J.toFixed(1) }); }
  console.log('scan (opposite cells, train): sliceLift  cellRms  meanGap  HR gap %  J'); for (const r of scan) console.log('  ' + [r.sliceLift, r.cellRms, r.meanGap, r.hrGap, r.J].join('  '));
  const sJ = F.golden((s) => stats(train, at(s), sig).J, 0.004, 0.04, 1e-5);
  const sD = F.golden((s) => stats(train, at(s), sig).cellRms, 0.004, 0.04, 1e-5);
  const pick = +sJ.toFixed(4);
  say('fit: joint (cells + HR) ' + sJ.toFixed(5) + ', distance only ' + sD.toFixed(5) + '; proposed ' + pick);
  const rep = {};
  for (const [name, s] of [['today', P0.sliceLift], ['proposed', pick], ['distanceOnly', +sD.toFixed(4)], ['c1 era 0.016', 0.016]]) {
    const P = at(s), o = stats(opp, P, sig, true), r = { sliceLift: s, oppo: o, oppoHeld: stats(held, P, sig, true), rates: hrRates(opp) };
    stats(opp, P, null); r.ratesPlain = hrRates(opp);
    const all = stats(balls, P, sig, true); r.all = all;
    rep[name] = r;
    say(name + ' sliceLift ' + s + ': oppo mean gap ' + o.meanGap.toFixed(1) + ' ft, oppo cell rms ' + o.cellRms.toFixed(2) + ' (held ' + r.oppoHeld.cellRms.toFixed(2) + '), oppo HR ' + o.hr.toFixed(0) + ' [' + o.rhr + '] ' +
      (100 * o.hrGap).toFixed(1) + ' %; all cells rms ' + all.cellRms.toFixed(2) + ' over ' + all.cells + ', all HR ' + all.hr.toFixed(0) + ' [' + all.rhr + ']');
    for (const k in r.rates) console.log('    oppo ' + k.padEnd(9) + ' n ' + r.rates[k].n + ': real ' + r.rates[k].real + ' %, engine (draws) ' + r.rates[k].engine + ' %, plain ' + r.ratesPlain[k].engine + ' %');
  }
  // The opposite cells' gap by cell, today -> proposed.
  const cellTab = {};
  for (const name of ['today', 'proposed']) { stats(opp, at(rep[name].sliceLift), sig, true); for (const b of opp) { const c = cellTab[b.cell] = cellTab[b.cell] || { n: 0, today: 0, proposed: 0, ev: b.evi, la: b.lai }; if (name === 'today') c.n++; c[name] += b._f.r - b.dist; } }
  console.log('opposite cells, gap ft today > proposed (ev bin, la bin, n):');
  for (const k of Object.keys(cellTab)) { const c = cellTab[k]; if (c.n >= MIN_N) console.log('  ev ' + [70, 85, 95, 100, 105][c.ev] + ' la ' + [6, 10, 20, 25, 30, 35, 40, 50][c.la] + ' n ' + c.n + ': ' + (c.today / c.n).toFixed(1) + ' > ' + (c.proposed / c.n).toFixed(1)); }
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify({ scan, fitJ: sJ, fitDist: sD, proposed: pick, report: rep }, null, 1) + '\n');
  say('done');
})().catch((e) => { console.error(e); process.exit(1); });
