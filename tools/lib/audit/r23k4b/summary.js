'use strict';
// R2.3k4b: one line a sweep point. Usage: node summary.js [NAME ...] (default: every point in out/runs with a seed-1 engine file).
// 'before' (the starting head) and 'k4' (k4's closest point) take their seasons and ledgers from ../r23k4/out/runs (the same code:
// js/ is unchanged since e016f98) and their engine reads from this folder's out/runs. Columns: the H3 matched share (seeds 1, 2),
// the pooled pair gap SD x / z (seed 1; MLB 2024 5.63 / 5.97), zone % and chase % (mean of seeds 1-2), BB %, K %, HR (mean of seeds
// 1-3), runs (seeds 1, 2, 3), and the ledger's largest part move against 'before' other than strikeouts and walks + HBP.
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, 'out/runs'), K4 = path.join(__dirname, '../r23k4/out/runs');
const j = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const src = { before: [K4, 'before'], k4: [K4, 'resid_1.28'] };
function load(n) {
  const [d, t] = src[n] || [R, n];
  const eng = [1, 2].map((s) => j(path.join(R, n + '-s' + s + '.json')));
  const sea = [1, 2, 3].map((s) => j(path.join(d, t + '-s' + s + '.season.json')));
  const led = j(path.join(d, t + '.ledger.json'));
  return { eng, sea, led };
}
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const B = load('before');
function line(n) {
  const { eng, sea, led } = load(n); if (!eng[0]) return null;
  const e = eng.filter(Boolean), s = sea.filter(Boolean), p = eng[0].scatter.pairs.pooled;
  const L = (k) => (s.length ? mean(s.map((x) => x.line['league.' + k])) : NaN);
  let worst = ['', 0];
  if (led && B.led) for (const g of Object.keys(led.rolled)) { if (g === 'strikeouts' || /walk/.test(g)) continue; for (const part of ['rate', 'context', 'advance']) { const d = led.rolled[g][part] - B.led.rolled[g][part]; if (Math.abs(d) > Math.abs(worst[1])) worst = [g + ' ' + part, d]; } }
  return { n, m1: 100 * eng[0].groups.formH3.matched, m2: eng[1] ? 100 * eng[1].groups.formH3.matched : NaN, gx: p.gx, gz: p.gz, rx: p.rx, lx: p.lx,
    zone: mean(e.map((x) => x.plate.zone_pct)), chase: mean(e.map((x) => x.plate.chase_pct)), bb: L('bb_pct'), k: L('k_pct'), hr: L('hr'), runs: s.map((x) => x.line['league.runs']), worst };
}
const names = process.argv.slice(2).length ? process.argv.slice(2) : ['before', 'k4'].concat(fs.readdirSync(R).filter((f) => /-s1\.json$/.test(f)).map((f) => f.replace(/-s1\.json$/, '')).filter((n) => n !== 'before' && n !== 'k4'));
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
console.log('point'.padEnd(14), 'match s1/s2   gapx  gapz  (rx  lx)    zone  chase   BB%   K%    HR     runs s1/s2/s3      ledger largest other part');
for (const n of names) { const r = line(n); if (!r) continue; console.log(r.n.padEnd(14), f(r.m1, 2), '/', f(r.m2, 2), ' ', f(r.gx, 2), f(r.gz, 2), ' (' + f(r.rx, 2), f(r.lx, 2) + ') ', f(r.zone, 2), f(r.chase, 2), ' ', f(r.bb, 2), f(r.k, 2), f(r.hr, 3), ' ', r.runs.map((x) => f(x, 2)).join('/'), '  ', r.worst[0], f(r.worst[1], 3)); }
