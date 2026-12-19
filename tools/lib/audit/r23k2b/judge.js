'use strict';
// R2.3k2b (state.md 330; docs/overhaul/phase2-r23.md 6.3 item 3k): the packet's pre-set rule, the noise check on it (charter 5.6
// with "Level, not noise", state.md 308, and "Spread, not the start's level", state.md 323) and the judge.
//   node judge.js noise RUNS_DIR NOISE_DIR [--json=FILE]    the unchanged head's seeds 4-9 as six seed sets (cyclic triples, each
//                                                            read as seeds 1-3); every part re-centred on the six sets' own mean;
//                                                            prints the common factor F that makes every set pass (6 sets: "at most
//                                                            1 in 10" = none fails); HR and class.FB_HR out of it (drift)
//   node judge.js point RUNS_DIR NAME [--f=F] [--json=FILE]  a point against the before and MLB, every factored band x F (default 1)
// Files in RUNS_DIR (point.sh): NAME-sS.json (k4d's engine.js, a season of league seed S: the tunnel's chase residuals) for S 1-2,
// NAME-sS.season.json (seasontest) for S 1-3, NAME-l1.ledger.json (the run ledger, 3 engine seasons on seed 1), NAME-cS.call.json
// (callsd.js on league seed S) for S 1-2. 'before' is the unchanged head on the same seeds.
// PRE-SET (written before step 0 was run and before any number of the build was seen; the packet's rule, word for word in effect):
//   hit      the matched chase residual (k4d engine.js tunnel.matched: different-type pairs, early path <= 5.213 in at 30 ft, chase
//            and waste pitches, the swing less its type x count x attack-zone stratum's mean, points) within 1.0 of MLB's +4.27, on
//            seed 1 and on seed 2
//   miss     the unmatched chase residual (tunnel.unmatched, > 8.747 in) within 1.0 of MLB's -4.23, on seed 1 and on seed 2
//   call     the catcher choice-excess SD (callsd.js: the league's choice excess at three Game Calling levels for every catcher,
//            its slope per Game Calling z times the league's own catchers' z spread) within 25 % of MLB's 0.80 (0.60-1.00), on seed
//            1 and on seed 2
//   runs     4.3-4.6 a team-game on each of seeds 1-3 (centre 4.45, half-width 0.15)
//   k, bb    K % and BB %, mean of seeds 1-3, within the drift guard's band of the before's mean (3.5 x the base's seed SD x
//            sqrt(2/3): K 0.7165, BB 0.3120 points)
//   ledger   no rolled part (rate, context, advance) of a group other than strikeouts and walks + HBP moves more than 0.05 runs a
//            team-game against the before's (seed 1); the FB group read without class FB HR (as k4f)
//   time     the season's time on seed 1 within +3 % of the before's (alone runs; read separately, widened by F)
//   gametest node tools/gametest.js 1000 7: all checks passed (pass or fail; not a band)
//   worth    Game Calling's paired worth per +10: reported, not gated (owner's choice, 273)
//   drift (not in the factor, not widened; 308): hr (league HR, mean of seeds 1-3, within the guard's band 0.1034 of the before's
//            mean) and fbhr (class FB HR's rate / context / advance within the guard's ledger band and its 0.05 cap)
// THE NOISE CHECK'S READING (Claude's defaults, C, as k4f's): six cyclic triples of seeds 4-9 relabelled 1-3 (k4d's runs, js/
// identical from a32c233). Each set's statistic (per-seed values for hit, miss and runs; the set's mean for k and bb; each rolled
// ledger part) against the six sets' own mean of it, with the rule's half-width. 'call' has no spread on the unchanged engine
// (Game Calling plays nothing there, and callsd.js plays its three levels on the same league and games, so every level reads the
// same and the slope is exactly 0 on every set): it is left out of the factor, said so, and judged as written.
const fs = require('fs'), path = require('path');
const j = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const opt = {}; for (const a of process.argv) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; }
const BASE = j(path.join(__dirname, '../drift/base-r23.json'));
const band = (k) => BASE.league_rule.x * BASE.values['league|league.' + k].sd * Math.sqrt(2 / 3);
const HRBAND = band('hr'), KBAND = band('k_pct'), BBBAND = band('bb_pct');
const LR = BASE.ledger_rule, fbBand = (f) => Math.min(LR.cap, LR.x * BASE.values['ledger|class.FB_HR|' + f].sd * Math.sqrt(2 / LR.run_seeds.length));
const MLB = { hit: 4.27, miss: -4.23, call: 0.80 };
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
  return {
    hit: P.eng.map((e) => e.tunnel.matched), miss: P.eng.map((e) => e.tunnel.unmatched),
    call: P.call && P.call.every(Boolean) ? P.call.map((c) => c.sd) : null,
    runs: P.sea.map((s) => L(s, 'runs')), k: mean(P.sea.map((s) => L(s, 'k_pct'))), bb: mean(P.sea.map((s) => L(s, 'bb_pct'))),
    ledger: P.led ? rolled(P.led) : null, hr: P.sea.map((s) => L(s, 'hr')), fb: P.led ? fbhr(P.led) : null,
  };
}
function parts(S, C, B) {
  const out = {}, put = (k, need, val, drift) => { out[k] = { need, val, drift: !!drift }; };
  const per = (k, hw, d) => put(k, Math.max(...S[k].map((x) => Math.abs(x - C[k]) / hw)), S[k].map((x) => x.toFixed(d)).join(' / ') + ' [centre ' + C[k].toFixed(d) + ' +- ' + hw + ']');
  per('hit', 1.0, 2); per('miss', 1.0, 2);
  if (C.call !== undefined) { if (S.call) per('call', 0.25 * MLB.call, 3); else put('call', NaN, 'missing'); }
  per('runs', 0.15, 3);
  put('k', Math.abs(S.k - C.k) / KBAND, S.k.toFixed(2) + ' [centre ' + C.k.toFixed(2) + ' +- ' + KBAND.toFixed(4) + ']');
  put('bb', Math.abs(S.bb - C.bb) / BBBAND, S.bb.toFixed(2) + ' [centre ' + C.bb.toFixed(2) + ' +- ' + BBBAND.toFixed(4) + ']');
  if (S.ledger && C.ledger) { let w = ['-', 0]; for (const k of Object.keys(S.ledger)) { const d = S.ledger[k] - C.ledger[k]; if (Math.abs(d) > Math.abs(w[1])) w = [k, d]; } put('ledger', Math.abs(w[1]) / 0.05, w[0] + ' ' + (w[1] >= 0 ? '+' : '') + w[1].toFixed(3)); } else put('ledger', NaN, 'missing');
  const hb = mean(B.hr);
  put('hr', Math.abs(mean(S.hr) - hb) / HRBAND, 'mean ' + mean(S.hr).toFixed(3) + ' [before ' + hb.toFixed(3) + ', band ' + HRBAND.toFixed(4) + '; seeds ' + S.hr.map((x) => x.toFixed(3)).join(' / ') + ']', true);
  if (S.fb && B.fb) { let w = ['-', 0, -1]; for (const k of ['rate', 'context', 'advance']) { const d = S.fb[k] - B.fb[k], nd = Math.abs(d) / fbBand(k); if (nd > w[2]) w = [k, d, nd]; } put('fbhr', w[2], 'FB HR ' + w[0] + ' ' + w[1].toFixed(4) + ' (band ' + fbBand(w[0]).toFixed(4) + ')', true); }
  return out;
}
const mode = process.argv[2], D = process.argv[3];
const loadAt = (dir, n, s, ls) => ({ eng: s.slice(0, 2).map((x) => j(path.join(dir, n(x) + '-s' + x + '.json'))), sea: s.map((x) => j(path.join(dir, n(x) + '-s' + x + '.season.json'))),
  led: j(path.join(dir, n(ls) + '-l' + ls + '.ledger.json')), call: s.slice(0, 2).map((x) => j(path.join(dir, n(x) + '-c' + x + '.call.json'))) });
const B = stats(loadAt(D, () => 'before', [1, 2, 3], 1)), res = {};
if (mode === 'noise') {
  const N = process.argv[4], sets = [[4, 5, 6], [5, 6, 7], [6, 7, 8], [7, 8, 9], [8, 9, 4], [9, 4, 5]];
  const SS = sets.map((s) => stats(loadAt(N, (x) => 'h' + x, s, s[0])));
  const C = { hit: mean(SS.flatMap((s) => s.hit)), miss: mean(SS.flatMap((s) => s.miss)), runs: mean(SS.flatMap((s) => s.runs)), k: mean(SS.map((s) => s.k)), bb: mean(SS.map((s) => s.bb)), ledger: {} };
  for (const k of Object.keys(SS[0].ledger)) C.ledger[k] = mean(SS.map((s) => s.ledger[k]));
  let worst = 0; const by = {}; res.centre = C; res.sets = [];
  sets.forEach((s, i) => {
    const ps = parts(SS[i], C, B), need = Math.max(...Object.values(ps).filter((p) => !p.drift).map((p) => p.need)); worst = Math.max(worst, need);
    for (const k of Object.keys(ps)) by[k] = Math.max(by[k] || 0, ps[k].need);
    res.sets.push({ set: s, need, parts: ps });
    console.log('set ' + s.join(',') + ': needs F ' + need.toFixed(2) + '   ' + Object.keys(ps).map((k) => k + (ps[k].drift ? '*' : '') + ' ' + ps[k].need.toFixed(2) + ' (' + ps[k].val + ')').join('; '));
  });
  res.by = by; res.F = Math.max(1, worst);
  console.log('largest need by part (* = drift, against the before, not in the factor; call: no spread on the unchanged engine, not in it): ' + Object.keys(by).map((k) => k + ' ' + by[k].toFixed(2)).join(', '));
  console.log('common factor F = ' + res.F.toFixed(2) + (worst <= 1 ? ' (the rule as written passes the noise check: no widening)' : ' (every factored band x F)'));
} else {
  const F = Number(opt.f || 1), S = stats(loadAt(D, () => process.argv[4], [1, 2, 3], 1));
  const C = { hit: MLB.hit, miss: MLB.miss, call: MLB.call, runs: 4.45, k: B.k, bb: B.bb, ledger: B.ledger };
  const ps = parts(S, C, B), ok = (p) => p.need <= (p.drift ? 1 : F), pass = Object.values(ps).every(ok);
  res.F = F; res.parts = ps; res.pass = pass;
  console.log(process.argv[4] + ' at F ' + F + ': ' + (pass ? 'PASSES (time and gametest read separately)' : 'FAILS'));
  for (const k of Object.keys(ps)) console.log('  ' + (ok(ps[k]) ? 'pass ' : 'FAIL ') + (k + (ps[k].drift ? '*' : '')).padEnd(9) + ps[k].val + '   (' + ps[k].need.toFixed(2) + ' of its band)');
}
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(res, null, 1) + '\n');
