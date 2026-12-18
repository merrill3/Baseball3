'use strict';
// R2.3s2 (state.md 257): the fit of TYPE[t].reach. Plays seeds (R2.3s1's engine.js, one season each, in parallel) at a point and reads
// each type's whiffs a swing against MLB's (R2.3s1, state.md 248), then proposes the next point by a Newton step on ln(reach) with
// the elasticity measured between the last two points (s1's -34 to -41 whiff points a unit of ln(reach) to start).
//   node tools/lib/audit/r23s2/fit.js --tag=NAME [--seeds=1,2] [--reach=JSON] [--prev=TAG]   (outputs in out/fit-TAG-sS.json)
const fs = require('fs'), path = require('path'), cp = require('child_process');
const a = process.argv.slice(2);
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const MLB = { FF: 21.9, SI: 13.7, FC: 22.9, SL: 32.8, CU: 31.8, CH: 31.1, FS: 34.5 };
const OUT = path.join(__dirname, 'out');
const tag = opt('tag'), seeds = opt('seeds', '1,2').split(','), reach = opt('reach', null), prev = opt('prev', null);
const file = (t, s) => path.join(OUT, 'fit-' + t + '-s' + s + '.json');

function read(t) {
  const runs = seeds.map((s) => JSON.parse(fs.readFileSync(file(t, s), 'utf8')));
  const wh = {}, sw = {};
  for (const r of runs) for (const ty of TYPES) { const c = r.cells[ty + '|all']; wh[ty] = (wh[ty] || 0) + c.wh; sw[ty] = (sw[ty] || 0) + c.sw; }
  const w = {}; for (const ty of TYPES) w[ty] = 100 * wh[ty] / sw[ty];
  const L = (k) => runs.reduce((s, r) => s + r.league[k], 0) / runs.length;
  return { w, k: L('k'), runs: L('runs'), hr: L('hr'), reach: runs[0].reach };
}

if (!a.includes('--read')) {
  const env = Object.assign({}, process.env, { B3_TWEAK: path.join(__dirname, 'tweaks/reach.js'), R23S2_REACH: reach || '{}' });
  const kids = seeds.map((s) => new Promise((ok, no) => {
    const p = cp.spawn('node', [path.join(__dirname, '../r23s1/engine.js'), '--seed=' + s, '--json=' + file(tag, s)], { env, stdio: 'inherit' });
    p.on('exit', (c) => (c ? no(new Error('seed ' + s + ' exit ' + c)) : ok()));
  }));
  Promise.all(kids).then(report, (e) => { console.error(e.message); process.exit(1); });
} else report();

function report() {
  // the point's reach (from tune.js and the tweak)
  const B3 = require('../../load').loadCore();
  const pt = JSON.parse(reach || '{}'); const f = {}; for (const ty of TYPES) f[ty] = pt[ty] !== undefined ? pt[ty] : (B3.tune.TYPE[ty].reach || 1);
  const r = read(tag);
  fs.writeFileSync(path.join(OUT, 'fit-' + tag + '.reach.json'), JSON.stringify(f) + '\n');
  let pf = null, pr = null;
  if (prev) { pf = JSON.parse(fs.readFileSync(path.join(OUT, 'fit-' + prev + '.reach.json'), 'utf8')); pr = read(prev); }
  const next = {};
  console.log('point ' + tag + ' (seeds ' + seeds + '): K ' + r.k.toFixed(2) + ', runs ' + r.runs.toFixed(3) + ', HR ' + r.hr.toFixed(3));
  console.log('type  reach   whiff  MLB   gap    elast  next');
  for (const ty of TYPES) {
    let el = -38;
    if (pr && Math.abs(Math.log(f[ty] / pf[ty])) > 0.004) { const e = (r.w[ty] - pr.w[ty]) / Math.log(f[ty] / pf[ty]); if (e < -15 && e > -80) el = e; }
    const gap = r.w[ty] - MLB[ty];
    next[ty] = +(f[ty] * Math.exp(-gap / el)).toFixed(3);
    console.log([ty, f[ty].toFixed(3), r.w[ty].toFixed(2), MLB[ty].toFixed(1), (gap >= 0 ? '+' : '') + gap.toFixed(2), el.toFixed(1), next[ty].toFixed(3)].join('  '));
  }
  console.log('next: ' + JSON.stringify(next));
}
