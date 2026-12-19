'use strict';
// R2.3k4e (state.md 315): the packet's pre-set rule (phase2-r23.md 6.3 item 3h), the noise check on it (charter 5.6, with "Level,
// not noise", state.md 308) and the judge. Reads point.sh's files (tools/lib/audit/r23k4d/point.sh: engine.js on seeds 1-2,
// seasontest on seeds 1-3, the run ledger on seed 1).
//   node judge.js noise RUNS_DIR NOISE_DIR [--json=FILE]   the unchanged head's seeds 4-9 as six seed sets against the before; prints
//                                                           the common factor F that makes every set pass (6 sets: "at most 1 in 10"
//                                                           = none fails), HR and class.FB_HR left out of it (judged as drift)
//   node judge.js point RUNS_DIR NAME [--f=F] [--json=FILE] a point against the before, every factored band x F (default 1)
// PRE-SET (Claude's defaults where the packet leaves the reading open; written before step 0 was run):
//   matched  H3 matched share 19.9 +- 1.5 % on seed 1 and on seed 2
//   gap      pooled pair-gap SD, x and z, within +-3 % of MLB 2024's 5.63 / 5.97 (k4b's mlb.json: 5.626 / 5.970), on seed 1
//   between  the pair gap's between-pitcher part (k4b's scatter.js pairSpread 'between', pitcher x pair cells with 10+ pairs), x and
//            z, within +-10 % of MLB 2024's 2.058 / 2.067, on seed 1
//   zone     league zone % (the engine's zone box, B3.data.inZone: the engine's own definition, whose table reads MLB's attack zone,
//            state.md 312), mean of seeds 1-2, within 0.3 of the before's
//   bb       BB %, mean of seeds 1-3, within 0.38 of the before's
//   chase    chase %, mean of seeds 1-2, within 2.24 of the before's (k4c's drift band, kept)
//   runs     4.45 +- 0.15 a team-game on each of seeds 1-3
//   ledger   no rolled part (rate, context, advance) of a group other than strikeouts and walks + HBP moves more than 0.05 runs a
//            team-game against the before's (ledger on seed 1); the FB group read without class FB HR (judged as drift below)
//   time     the season's time on seed 1 within +3 % of the before's (alone runs; not in point.sh's files)
//   Judged as drift (charter 5.6 "Level, not noise"; not widened, not in the factor):
//   hr       league HR a team-game, mean of seeds 1-3, within the drift guard's league band of the before's mean
//            (base-r23.json: 3.5 x SD 0.0362 x sqrt(2/3) = 0.1034); each seed against 1.07-1.21 printed as information
//   fbhr     class FB HR's rate / context / advance (ledger, seed 1) within the drift guard's ledger band (4 x SD x sqrt(2/3)) and
//            its 0.05 cap, against the before's
// The noise check (as k4d's): six cyclic triples of seeds 4-9, (4,5,6) (5,6,7) (6,7,8) (7,8,9) (8,9,4) (9,4,5), each relabelled
// seeds 1-3; matched, gap and between (whose MLB targets the unchanged engine misses by design: the gaps the packet closes) re-centred
// on the before's own values, same half-widths; the rest as written. HR and FB HR printed, not in the factor.
const fs = require('fs'), path = require('path');
const j = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const opt = {}; for (const a of process.argv) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; }
const BASE = j(path.join(__dirname, '../drift/base-r23.json'));
const HRBAND = BASE.league_rule.x * BASE.values['league|league.hr'].sd * Math.sqrt(2 / 3);
const LR = BASE.ledger_rule, fbBand = (f) => Math.min(LR.cap, LR.x * BASE.values['ledger|class.FB_HR|' + f].sd * Math.sqrt(2 / LR.run_seeds.length));
const MLB = { gx: 5.626, gz: 5.970, bx: 2.058, bz: 2.067 };
const L = (s, k) => s.line['league.' + k];
const fbhr = (Ld) => Ld.classes.find((c) => c.cls === 'FB HR');
function rolled(Ld) { // rolled parts with FB HR taken out of the FB group
  const o = JSON.parse(JSON.stringify(Ld.rolled)), h = fbhr(Ld);
  if (h) for (const k of ['rate', 'context', 'advance']) o.FB[k] -= h[k];
  return o;
}
function led(a, b) {
  const A = rolled(a), B = rolled(b); let w = ['-', 0];
  for (const k of Object.keys(A)) { if (k === 'strikeouts' || /walk/.test(k)) continue; for (const p of ['rate', 'context', 'advance']) { const d = A[k][p] - B[k][p]; if (Math.abs(d) > Math.abs(w[1])) w = [k + (k === 'FB' ? '(ex HR)' : '') + ' ' + p, d]; } }
  return w;
}
function parts(P, B, mode) {
  const out = {}, put = (k, need, val, drift) => { out[k] = { need, val, drift: !!drift }; };
  const noise = mode === 'noise';
  const m = P.eng.map((e) => 100 * e.groups.formH3.matched), mc = noise ? B.eng.map((e) => 100 * e.groups.formH3.matched) : [19.9, 19.9];
  put('matched', Math.max(...m.map((x, i) => Math.abs(x - mc[i]) / 1.5)), m.map((x) => x.toFixed(2)).join(' / '));
  const g = P.eng[0].scatter.pairs, gb = B.eng[0].scatter.pairs;
  const gc = noise ? { gx: gb.pooled.gx, gz: gb.pooled.gz } : { gx: MLB.gx, gz: MLB.gz };
  put('gap', Math.max(Math.abs(g.pooled.gx / gc.gx - 1), Math.abs(g.pooled.gz / gc.gz - 1)) / 0.03, g.pooled.gx.toFixed(2) + ' / ' + g.pooled.gz.toFixed(2));
  const bc = noise ? { x: gb.between.gx, z: gb.between.gz } : { x: MLB.bx, z: MLB.bz };
  put('between', Math.max(Math.abs(g.between.gx / bc.x - 1), Math.abs(g.between.gz / bc.z - 1)) / 0.10, g.between.gx.toFixed(2) + ' / ' + g.between.gz.toFixed(2) + ' [MLB ' + MLB.bx + ' / ' + MLB.bz + ']');
  const z = mean(P.eng.map((e) => e.plate.zone_pct)), zb = mean(B.eng.map((e) => e.plate.zone_pct));
  put('zone', Math.abs(z - zb) / 0.3, z.toFixed(2) + ' [before ' + zb.toFixed(2) + ']');
  const bb = mean(P.sea.map((s) => L(s, 'bb_pct'))), bbb = mean(B.sea.map((s) => L(s, 'bb_pct')));
  put('bb', Math.abs(bb - bbb) / 0.38, bb.toFixed(2) + ' [before ' + bbb.toFixed(2) + ']');
  const c = mean(P.eng.map((e) => e.plate.chase_pct)), cb = mean(B.eng.map((e) => e.plate.chase_pct));
  put('chase', Math.abs(c - cb) / 2.24, c.toFixed(2) + ' [before ' + cb.toFixed(2) + ']');
  const r = P.sea.map((s) => L(s, 'runs'));
  put('runs', Math.max(...r.map((x) => Math.abs(x - 4.45) / 0.15)), r.map((x) => x.toFixed(3)).join(' / '));
  if (P.led && B.led) { const w = led(P.led, B.led); put('ledger', Math.abs(w[1]) / 0.05, w[0] + ' ' + w[1].toFixed(3)); } else put('ledger', NaN, 'missing');
  const h = P.sea.map((s) => L(s, 'hr')), hb = mean(B.sea.map((s) => L(s, 'hr')));
  put('hr', Math.abs(mean(h) - hb) / HRBAND, 'mean ' + mean(h).toFixed(3) + ' [before ' + hb.toFixed(3) + ', band ' + HRBAND.toFixed(4) + '; seeds ' + h.map((x) => x.toFixed(3)).join(' / ') + ' against 1.07-1.21]', true);
  if (P.led && B.led) {
    const a = fbhr(P.led), b = fbhr(B.led); let w = ['-', 0, 1];
    for (const k of ['rate', 'context', 'advance']) { const d = a[k] - b[k], nd = Math.abs(d) / fbBand(k); if (nd > w[2] || w[0] === '-') w = [k, d, nd]; }
    put('fbhr', w[2], 'FB HR ' + w[0] + ' ' + w[1].toFixed(4) + ' (band ' + fbBand(w[0]).toFixed(4) + ')', true);
  }
  return out;
}
const mode = process.argv[2], D = process.argv[3];
const loadAt = (dir, n, s, ls) => ({ eng: s.slice(0, 2).map((x) => j(path.join(dir, n(x) + '-s' + x + '.json'))), sea: s.map((x) => j(path.join(dir, n(x) + '-s' + x + '.season.json'))), led: j(path.join(dir, n(ls) + '-l' + ls + '.ledger.json')) });
const B = loadAt(D, () => 'before', [1, 2, 3], 1), res = {};
if (mode === 'noise') {
  const N = process.argv[4], sets = [[4, 5, 6], [5, 6, 7], [6, 7, 8], [7, 8, 9], [8, 9, 4], [9, 4, 5]];
  let worst = 0; const by = {}; res.sets = [];
  for (const s of sets) {
    const P = loadAt(N, (x) => 'h' + x, s, s[0]), ps = parts(P, B, 'noise');
    const need = Math.max(...Object.values(ps).filter((p) => !p.drift).map((p) => p.need)); worst = Math.max(worst, need);
    for (const k of Object.keys(ps)) by[k] = Math.max(by[k] || 0, ps[k].need);
    res.sets.push({ set: s, need, parts: ps });
    console.log('set ' + s.join(',') + ': needs F ' + need.toFixed(2) + '   ' + Object.keys(ps).map((k) => k + (ps[k].drift ? '*' : '') + ' ' + ps[k].need.toFixed(2) + ' (' + ps[k].val + ')').join('; '));
  }
  res.by = by; res.F = Math.max(1, worst);
  console.log('largest need by part (* = drift, not in the factor): ' + Object.keys(by).map((k) => k + ' ' + by[k].toFixed(2)).join(', '));
  console.log('common factor F = ' + res.F.toFixed(2) + (worst <= 1 ? ' (the rule as written passes the noise check: no widening)' : ' (every factored band x F)'));
} else {
  const F = Number(opt.f || 1), P = loadAt(D, () => process.argv[4], [1, 2, 3], 1), ps = parts(P, B, 'point');
  const ok = (p) => p.need <= (p.drift ? 1 : F), pass = Object.values(ps).every(ok);
  res.F = F; res.parts = ps; res.pass = pass;
  console.log(process.argv[4] + ' at F ' + F + ': ' + (pass ? 'PASSES (time read separately)' : 'FAILS'));
  for (const k of Object.keys(ps)) console.log('  ' + (ok(ps[k]) ? 'pass ' : 'FAIL ') + (k + (ps[k].drift ? '*' : '')).padEnd(9) + ps[k].val + '   (' + ps[k].need.toFixed(2) + ' of its band)');
}
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(res, null, 1) + '\n');
