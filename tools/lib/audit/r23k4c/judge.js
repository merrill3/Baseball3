'use strict';
// R2.3k4c (state.md 301): k4's rule (phase2-r23.md 6.3 items 3d and 3f, unchanged) judged at a point against the before.
// Usage: node judge.js RUNS_DIR NAME [NAME ...]   (RUNS_DIR holds point.sh's files; 'before' is the starting head)
// The parts, written before the build's first run (working notes; Claude's defaults where the packet leaves the reading open):
//   matched    k1b's H3 engine-formula matched share, 18.4-21.4 % on seed 1 and on seed 2
//   gap        the pooled pair gap SD, x and z, within +-3 % of MLB 2024's 5.63 / 5.97, on seed 1 and on seed 2
//   zone       zone %, mean of seeds 1-2, within 0.3 of 49.46 (k4's band) and of the before's
//   bb         BB %, mean of seeds 1-3, within 0.38 of the before's (k4's band: 3.5 x the drift SD 0.109)
//   chase      chase %, mean of seeds 1-2, within 2.24 of the before's (k4's band)
//   runs       4.3-4.6 a team-game on each of seeds 1-3;  hr  1.07-1.21 on each
//   ledger     no rolled part (rate, context, advance) of a group other than strikeouts and walks moves more than 0.05 runs a
//              team-game against the before (k4b's reading of "no ledger part over 0.05 except roll.BB and roll.K")
const fs = require('fs'), path = require('path');
const D = process.argv[2], names = process.argv.slice(3).filter((a) => !a.startsWith('--'));
const j = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
function load(n) {
  return { eng: [1, 2].map((s) => j(path.join(D, n + '-s' + s + '.json'))), sea: [1, 2, 3].map((s) => j(path.join(D, n + '-s' + s + '.season.json'))), led: j(path.join(D, n + '.ledger.json')) };
}
const B = load('before');
const L = (s, k) => s.line['league.' + k];
function judge(n) {
  const P = load(n), out = { name: n, parts: {} }, ok = (k, pass, val) => { out.parts[k] = { pass, val }; };
  const m = P.eng.map((e) => 100 * e.groups.formH3.matched);
  ok('matched', m.every((x) => x >= 18.4 && x <= 21.4), m.map((x) => x.toFixed(2)).join(' / '));
  const g = P.eng.map((e) => [e.scatter.pairs.pooled.gx / 5.63, e.scatter.pairs.pooled.gz / 5.97]);
  ok('gap', g.every((r) => r.every((x) => Math.abs(x - 1) <= 0.03)), P.eng.map((e) => e.scatter.pairs.pooled.gx.toFixed(2) + ' / ' + e.scatter.pairs.pooled.gz.toFixed(2)).join(', '));
  const z = mean(P.eng.map((e) => e.plate.zone_pct)), zb = mean(B.eng.map((e) => e.plate.zone_pct));
  ok('zone', Math.abs(z - 49.46) <= 0.3 && Math.abs(z - zb) <= 0.3, z.toFixed(2) + ' [before ' + zb.toFixed(2) + ']');
  const bb = mean(P.sea.map((s) => L(s, 'bb_pct'))), bbb = mean(B.sea.map((s) => L(s, 'bb_pct')));
  ok('bb', Math.abs(bb - bbb) <= 0.38, bb.toFixed(2) + ' [before ' + bbb.toFixed(2) + ']');
  const c = mean(P.eng.map((e) => e.plate.chase_pct)), cb = mean(B.eng.map((e) => e.plate.chase_pct));
  ok('chase', Math.abs(c - cb) <= 2.24, c.toFixed(2) + ' [before ' + cb.toFixed(2) + ']');
  const r = P.sea.map((s) => L(s, 'runs')), h = P.sea.map((s) => L(s, 'hr'));
  ok('runs', r.every((x) => x >= 4.3 && x <= 4.6), r.map((x) => x.toFixed(2)).join(' / '));
  ok('hr', h.every((x) => x >= 1.07 && x <= 1.21), h.map((x) => x.toFixed(3)).join(' / '));
  let worst = ['-', 0];
  if (P.led && B.led) for (const k of Object.keys(P.led.rolled)) { if (k === 'strikeouts' || /walk/.test(k)) continue; for (const part of ['rate', 'context', 'advance']) { const d = P.led.rolled[k][part] - B.led.rolled[k][part]; if (Math.abs(d) > Math.abs(worst[1])) worst = [k + ' ' + part, d]; } }
  ok('ledger', !!P.led && Math.abs(worst[1]) <= 0.05, worst[0] + ' ' + worst[1].toFixed(3));
  out.k = mean(P.sea.map((s) => L(s, 'k_pct'))); out.corr = P.eng[0].scatter.pairs.corr; out.tunnel = P.eng.map((e) => e.tunnel);
  out.pass = Object.values(out.parts).every((p) => p.pass);
  return out;
}
const res = names.map(judge);
for (const r of res) {
  console.log(r.name + ': ' + (r.pass ? 'PASSES' : 'FAILS') + '  (K % ' + r.k.toFixed(2) + ', link r-l x ' + r.corr.rlx + ' z ' + r.corr.rlz + ')');
  for (const k of Object.keys(r.parts)) console.log('  ' + (r.parts[k].pass ? 'pass ' : 'FAIL ') + k.padEnd(8) + r.parts[k].val);
}
if (process.argv.includes('--json')) console.log(JSON.stringify(res));
