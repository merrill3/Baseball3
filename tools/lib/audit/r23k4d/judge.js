'use strict';
// R2.3k4d (state.md 310): the packet's pre-set rule (phase2-r23.md 6.3 item 3g), the noise check on it (charter 5.6) and the judge.
//   node judge.js noise RUNS_DIR NOISE_DIR      the unchanged head's seeds 4-9 as six seed sets against the before; prints the
//                                                common factor that makes every set pass (with 6 sets, "at most 1 in 10" = none fails)
//   node judge.js point RUNS_DIR NAME [--f=F]    a point (point.sh's files) against the before, every band x F (default 1)
// The rule's parts and their bands (F = 1 is the packet's rule as written; Claude's defaults where it leaves the reading open):
//   matched  H3 matched share 19.9 +- 1.5 % on seed 1 and on seed 2
//   gap      pooled pair-gap SD, x and z, within +-3 % of MLB 2024's 5.63 / 5.97, on seed 1
//   zone     league zone %, mean of seeds 1-2, within 0.3 of the before's
//   bb       BB %, mean of seeds 1-3, within 0.38 of the before's
//   chase    chase %, mean of seeds 1-2, within 2.24 of the before's
//   runs     4.45 +- 0.15 a team-game on each of seeds 1-3;   hr  1.14 +- 0.07 on each
//   ledger   no rolled part (rate, context, advance) of a group other than strikeouts and walks moves more than 0.05 runs a
//            team-game against the before's (ledger on seed 1)
//   time     the season's time on seed 1 within +3 % of the before's (read from runs made alone, time.sh; not in point.sh's runs)
// The noise check's reading (Claude's defaults, written before any fit): six sets, the cyclic triples of seeds 4-9, (4,5,6) (5,6,7)
// (6,7,8) (7,8,9) (8,9,4) (9,4,5), each relabelled seeds 1-3 and judged against the before (seeds 1-3). The two parts whose target
// the unchanged engine misses by design (matched, gap: the very gaps the packet closes) are judged on their spread only: re-centred on
// the before's own seed-1 / seed-2 values, same half-widths. The rest are judged as written. The time part is read from alone runs.
const fs = require('fs'), path = require('path');
const j = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? Number(a.slice(k.length + 3)) : d; };
const L = (s, k) => s.line['league.' + k];
function led(a, b) { // the largest move of a non-K, non-BB rolled ledger part, a against b
  let w = ['-', 0];
  for (const k of Object.keys(a.rolled)) { if (k === 'strikeouts' || /walk/.test(k)) continue; for (const p of ['rate', 'context', 'advance']) { const d = a.rolled[k][p] - b.rolled[k][p]; if (Math.abs(d) > Math.abs(w[1])) w = [k + ' ' + p, d]; } }
  return w;
}
// Each part: its deviation over its band (pass at F when <= F), and a printable value.
function parts(P, B, mode) {
  const out = {};
  const put = (k, need, val) => { out[k] = { need, val }; };
  const m = P.eng.map((e) => 100 * e.groups.formH3.matched), mc = mode === 'noise' ? B.eng.map((e) => 100 * e.groups.formH3.matched) : [19.9, 19.9];
  put('matched', Math.max(...m.map((x, i) => Math.abs(x - mc[i]) / 1.5)), m.map((x) => x.toFixed(2)).join(' / '));
  const g = P.eng[0].scatter.pairs.pooled, gc = mode === 'noise' ? B.eng[0].scatter.pairs.pooled : { gx: 5.63, gz: 5.97 };
  put('gap', Math.max(Math.abs(g.gx / gc.gx - 1), Math.abs(g.gz / gc.gz - 1)) / 0.03, g.gx.toFixed(2) + ' / ' + g.gz.toFixed(2));
  const z = mean(P.eng.map((e) => e.plate.zone_pct)), zb = mean(B.eng.map((e) => e.plate.zone_pct));
  put('zone', Math.abs(z - zb) / 0.3, z.toFixed(2) + ' [before ' + zb.toFixed(2) + ']');
  const bb = mean(P.sea.map((s) => L(s, 'bb_pct'))), bbb = mean(B.sea.map((s) => L(s, 'bb_pct')));
  put('bb', Math.abs(bb - bbb) / 0.38, bb.toFixed(2) + ' [before ' + bbb.toFixed(2) + ']');
  const c = mean(P.eng.map((e) => e.plate.chase_pct)), cb = mean(B.eng.map((e) => e.plate.chase_pct));
  put('chase', Math.abs(c - cb) / 2.24, c.toFixed(2) + ' [before ' + cb.toFixed(2) + ']');
  const r = P.sea.map((s) => L(s, 'runs')), h = P.sea.map((s) => L(s, 'hr'));
  put('runs', Math.max(...r.map((x) => Math.abs(x - 4.45) / 0.15)), r.map((x) => x.toFixed(3)).join(' / '));
  put('hr', Math.max(...h.map((x) => Math.abs(x - 1.14) / 0.07)), h.map((x) => x.toFixed(3)).join(' / '));
  if (P.led && B.led) { const w = led(P.led, B.led); put('ledger', Math.abs(w[1]) / 0.05, w[0] + ' ' + w[1].toFixed(3)); } else put('ledger', NaN, 'missing');
  return out;
}
const mode = process.argv[2], D = process.argv[3];
const loadAt = (dir, n, s, ls) => ({ eng: s.slice(0, 2).map((x) => j(path.join(dir, n(x) + '-s' + x + '.json'))), sea: s.map((x) => j(path.join(dir, n(x) + '-s' + x + '.season.json'))), led: j(path.join(dir, n(ls) + '-l' + ls + '.ledger.json')) });
const B = loadAt(D, () => 'before', [1, 2, 3], 1);
if (mode === 'noise') {
  const N = process.argv[4], sets = [[4, 5, 6], [5, 6, 7], [6, 7, 8], [7, 8, 9], [8, 9, 4], [9, 4, 5]];
  let worst = 0; const by = {};
  for (const s of sets) {
    const P = loadAt(N, (x) => 'h' + x, s, s[0]), ps = parts(P, B, 'noise');
    const need = Math.max(...Object.values(ps).map((p) => p.need)); worst = Math.max(worst, need);
    for (const k of Object.keys(ps)) by[k] = Math.max(by[k] || 0, ps[k].need);
    console.log('set ' + s.join(',') + ': needs F ' + need.toFixed(2) + '   ' + Object.keys(ps).map((k) => k + ' ' + ps[k].need.toFixed(2) + ' (' + ps[k].val + ')').join('; '));
  }
  console.log('largest need by part: ' + Object.keys(by).map((k) => k + ' ' + by[k].toFixed(2)).join(', '));
  console.log('common factor F = ' + Math.max(1, worst).toFixed(2) + (worst <= 1 ? ' (the rule as written passes the noise check: no widening)' : ' (every band x F)'));
} else {
  const F = arg('f', 1), P = loadAt(D, () => process.argv[4], [1, 2, 3], 1), ps = parts(P, B, 'point');
  const pass = Object.values(ps).every((p) => p.need <= F);
  console.log(process.argv[4] + ' at F ' + F + ': ' + (pass ? 'PASSES' : 'FAILS'));
  for (const k of Object.keys(ps)) console.log('  ' + (ps[k].need <= F ? 'pass ' : 'FAIL ') + k.padEnd(8) + ps[k].val + '   (' + ps[k].need.toFixed(2) + ' of its band)');
}
