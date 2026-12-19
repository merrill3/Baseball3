'use strict';
// R2.3k4f (state.md 326): the packet's pre-set rule (phase2-r23.md 6.3 item 3j: "k4e's (3h), unchanged"), the noise check on it
// (charter 5.6 with "Level, not noise", state.md 308, and "Spread, not the start's level", state.md 323) and the judge. Reads
// k4d's point.sh files (engine.js on seeds 1-2, seasontest on seeds 1-3, the run ledger on seed 1).
//   node judge.js noise RUNS_DIR NOISE_DIR [--json=FILE]   the unchanged head's seeds 4-9 as six seed sets; every part re-centred on
//                                                           the six sets' own mean; prints the common factor F that makes every set
//                                                           pass (6 sets: "at most 1 in 10" = none fails); HR and class.FB_HR out of
//                                                           it (judged as drift, printed against the before)
//   node judge.js point RUNS_DIR NAME [--f=F] [--json=FILE] a point against the before and MLB, every factored band x F (default 1)
// PRE-SET (written before step 0 was run; the rule's parts and readings are k4e's judge.js, word for word in effect):
//   matched  H3 matched share (formH3) 19.9 +- 1.5 % on seed 1 and on seed 2
//   gap      pooled pair-gap SD, x and z, within +-3 % of MLB 2024's 5.626 / 5.970, seed 1
//   between  the pair gap's between-pitcher part (k4b's pairSpread 'between'), x and z, within +-10 % of MLB 2024's 2.058 / 2.067, seed 1
//   zone     league zone % (the engine's zone box, B3.data.inZone), mean of seeds 1-2, within 0.3 of the before's
//   bb       BB %, mean of seeds 1-3, within 0.38 of the before's
//   chase    chase %, mean of seeds 1-2, within 2.24 of the before's
//   runs     4.45 +- 0.15 a team-game on each of seeds 1-3
//   ledger   no rolled part (rate, context, advance) of a group other than strikeouts and walks + HBP moves more than 0.05 runs a
//            team-game against the before's (ledger on seed 1); the FB group read without class FB HR
//   time     the season's time on seed 1 within +3 % of the before's (alone runs, time.sh; read separately, widened by F)
//   drift (not in the factor, not widened): hr (league HR, mean of seeds 1-3, within the drift guard's band 0.1034 of the before's
//            mean) and fbhr (class FB HR's rate / context / advance within the guard's ledger band and its 0.05 cap)
// THE NOISE CHECK'S READING (Claude's default, C): six cyclic triples of seeds 4-9 relabelled seeds 1-3 (k4d's and k4e's sets). For
// each part, each set's statistic (per-seed values for matched and runs; x and z for gap and between; the set's mean for zone, bb and
// chase; each rolled ledger part for the ledger) is judged against the six sets' own mean of that statistic (per-seed values pooled
// over the positions, so the centre is the seeds 4-9 mean), with the rule's half-width (relative for gap and between). That replaces
// k4e's centres (the before, or MLB) by the unchanged engine's own six-set mean (charter 5.6, 323).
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
function rolled(Ld) {
  const o = JSON.parse(JSON.stringify(Ld.rolled)), h = fbhr(Ld);
  if (h) for (const k of ['rate', 'context', 'advance']) o.FB[k] -= h[k];
  const v = {};
  for (const k of Object.keys(o)) { if (k === 'strikeouts' || /walk/.test(k)) continue; for (const p of ['rate', 'context', 'advance']) v[k + (k === 'FB' ? '(ex HR)' : '') + ' ' + p] = o[k][p]; }
  return v;
}
function stats(P) {
  const g = P.eng[0].scatter.pairs;
  return {
    matched: P.eng.map((e) => 100 * e.groups.formH3.matched),
    gap: [g.pooled.gx, g.pooled.gz], between: [g.between.gx, g.between.gz],
    zone: mean(P.eng.map((e) => e.plate.zone_pct)), bb: mean(P.sea.map((s) => L(s, 'bb_pct'))), chase: mean(P.eng.map((e) => e.plate.chase_pct)),
    runs: P.sea.map((s) => L(s, 'runs')), ledger: P.led ? rolled(P.led) : null,
    hr: P.sea.map((s) => L(s, 'hr')), fb: P.led ? fbhr(P.led) : null,
  };
}
// centres: { matched, gap:[x,z], between:[x,z], zone, bb, chase, runs, ledger:{k:v} }
function parts(S, C, B) {
  const out = {}, put = (k, need, val, drift) => { out[k] = { need, val, drift: !!drift }; };
  put('matched', Math.max(...S.matched.map((x) => Math.abs(x - C.matched) / 1.5)), S.matched.map((x) => x.toFixed(2)).join(' / ') + ' [centre ' + C.matched.toFixed(2) + ']');
  put('gap', Math.max(Math.abs(S.gap[0] / C.gap[0] - 1), Math.abs(S.gap[1] / C.gap[1] - 1)) / 0.03, S.gap.map((x) => x.toFixed(2)).join(' / ') + ' [centre ' + C.gap.map((x) => x.toFixed(2)).join(' / ') + ']');
  put('between', Math.max(Math.abs(S.between[0] / C.between[0] - 1), Math.abs(S.between[1] / C.between[1] - 1)) / 0.10, S.between.map((x) => x.toFixed(2)).join(' / ') + ' [centre ' + C.between.map((x) => x.toFixed(3)).join(' / ') + ']');
  put('zone', Math.abs(S.zone - C.zone) / 0.3, S.zone.toFixed(2) + ' [centre ' + C.zone.toFixed(2) + ']');
  put('bb', Math.abs(S.bb - C.bb) / 0.38, S.bb.toFixed(2) + ' [centre ' + C.bb.toFixed(2) + ']');
  put('chase', Math.abs(S.chase - C.chase) / 2.24, S.chase.toFixed(2) + ' [centre ' + C.chase.toFixed(2) + ']');
  put('runs', Math.max(...S.runs.map((x) => Math.abs(x - C.runs) / 0.15)), S.runs.map((x) => x.toFixed(3)).join(' / ') + ' [centre ' + C.runs.toFixed(3) + ']');
  if (S.ledger && C.ledger) { let w = ['-', 0]; for (const k of Object.keys(S.ledger)) { const d = S.ledger[k] - C.ledger[k]; if (Math.abs(d) > Math.abs(w[1])) w = [k, d]; } put('ledger', Math.abs(w[1]) / 0.05, w[0] + ' ' + (w[1] >= 0 ? '+' : '') + w[1].toFixed(3)); } else put('ledger', NaN, 'missing');
  const hb = mean(B.hr);
  put('hr', Math.abs(mean(S.hr) - hb) / HRBAND, 'mean ' + mean(S.hr).toFixed(3) + ' [before ' + hb.toFixed(3) + ', band ' + HRBAND.toFixed(4) + '; seeds ' + S.hr.map((x) => x.toFixed(3)).join(' / ') + ' against 1.07-1.21]', true);
  if (S.fb && B.fb) { let w = ['-', 0, -1]; for (const k of ['rate', 'context', 'advance']) { const d = S.fb[k] - B.fb[k], nd = Math.abs(d) / fbBand(k); if (nd > w[2]) w = [k, d, nd]; } put('fbhr', w[2], 'FB HR ' + w[0] + ' ' + w[1].toFixed(4) + ' (band ' + fbBand(w[0]).toFixed(4) + ')', true); }
  return out;
}
const mode = process.argv[2], D = process.argv[3];
const loadAt = (dir, n, s, ls) => ({ eng: s.slice(0, 2).map((x) => j(path.join(dir, n(x) + '-s' + x + '.json'))), sea: s.map((x) => j(path.join(dir, n(x) + '-s' + x + '.season.json'))), led: j(path.join(dir, n(ls) + '-l' + ls + '.ledger.json')) });
const B = stats(loadAt(D, () => 'before', [1, 2, 3], 1)), res = {};
if (mode === 'noise') {
  const N = process.argv[4], sets = [[4, 5, 6], [5, 6, 7], [6, 7, 8], [7, 8, 9], [8, 9, 4], [9, 4, 5]];
  const SS = sets.map((s) => stats(loadAt(N, (x) => 'h' + x, s, s[0])));
  const C = { matched: mean(SS.flatMap((s) => s.matched)), gap: [0, 1].map((i) => mean(SS.map((s) => s.gap[i]))), between: [0, 1].map((i) => mean(SS.map((s) => s.between[i]))),
    zone: mean(SS.map((s) => s.zone)), bb: mean(SS.map((s) => s.bb)), chase: mean(SS.map((s) => s.chase)), runs: mean(SS.flatMap((s) => s.runs)), ledger: {} };
  for (const k of Object.keys(SS[0].ledger)) C.ledger[k] = mean(SS.map((s) => s.ledger[k]));
  let worst = 0; const by = {}; res.centre = C; res.sets = [];
  sets.forEach((s, i) => {
    const ps = parts(SS[i], C, B), need = Math.max(...Object.values(ps).filter((p) => !p.drift).map((p) => p.need)); worst = Math.max(worst, need);
    for (const k of Object.keys(ps)) by[k] = Math.max(by[k] || 0, ps[k].need);
    res.sets.push({ set: s, need, parts: ps });
    console.log('set ' + s.join(',') + ': needs F ' + need.toFixed(2) + '   ' + Object.keys(ps).map((k) => k + (ps[k].drift ? '*' : '') + ' ' + ps[k].need.toFixed(2) + ' (' + ps[k].val + ')').join('; '));
  });
  res.by = by; res.F = Math.max(1, worst);
  console.log('largest need by part (* = drift, against the before, not in the factor): ' + Object.keys(by).map((k) => k + ' ' + by[k].toFixed(2)).join(', '));
  console.log('common factor F = ' + res.F.toFixed(2) + (worst <= 1 ? ' (the rule as written passes the noise check: no widening)' : ' (every factored band x F)'));
} else {
  const F = Number(opt.f || 1), S = stats(loadAt(D, () => process.argv[4], [1, 2, 3], 1));
  const C = { matched: 19.9, gap: [MLB.gx, MLB.gz], between: [MLB.bx, MLB.bz], zone: B.zone, bb: B.bb, chase: B.chase, runs: 4.45, ledger: B.ledger };
  const ps = parts(S, C, B), ok = (p) => p.need <= (p.drift ? 1 : F), pass = Object.values(ps).every(ok);
  res.F = F; res.parts = ps; res.pass = pass;
  console.log(process.argv[4] + ' at F ' + F + ': ' + (pass ? 'PASSES (time read separately)' : 'FAILS'));
  for (const k of Object.keys(ps)) console.log('  ' + (ok(ps[k]) ? 'pass ' : 'FAIL ') + (k + (ps[k].drift ? '*' : '')).padEnd(9) + ps[k].val + '   (' + ps[k].need.toFixed(2) + ' of its band)');
}
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(res, null, 1) + '\n');
