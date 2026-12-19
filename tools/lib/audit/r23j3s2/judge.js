// R2.3j3s2: the re-check's judgement (rule.md, committed before any judged seed). Exit 1 when a gated part fails.
//   node judge.js --runs=DIR25_30 --lvl=DIR22_27 --after=DIR22_24 --before=DIR22_24 --head=DIR22_24 [--json=FILE]
// --runs: measure.json (r23j3b2/measure.js) on seeds 25-30; --lvl: m22..m27.json (r23r6/measure.js); --after / --before / --head:
// measure.json and ledger<seed>.json on seeds 22-24 of the combined engine, j3b3's point (the whiffs' before) and the head.
'use strict';
const fs = require('fs'), path = require('path');
const R = require('../r23j3b3/rule');
const M = require('../r23j3b2/measure');
const { ledgerParts } = require('../drift/drift');
const opt = {}; for (const a of process.argv.slice(2)) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; }
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const N = rd(path.join(__dirname, '../r23j3b3/out/noise/noise.json'));
const fx = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const fails = [], L = [], out = {};
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
// 1. runs
if (opt.runs) {
  const RR = rd(path.join(opt.runs, 'measure.json')), ks = Object.keys(RR.seasons).sort((a, b) => +a.slice(1) - +b.slice(1));
  const rm = mean(ks.map((k) => RR.seasons[k].runs)), hm = mean(ks.map((k) => RR.seasons[k].hr)), ok = rm >= 4.3 && rm <= 4.6;
  if (!ok) fails.push('runs');
  out.runs = { seeds: ks, runs: ks.map((k) => RR.seasons[k].runs), mean: rm, hr: ks.map((k) => RR.seasons[k].hr), hrMean: hm, pass: ok };
  L.push('1. runs, seeds ' + ks.join(', ') + ': ' + ks.map((k) => fx(RR.seasons[k].runs, 3)).join(' / ') + '; mean ' + fx(rm, 3) + ' [4.3-4.6] ' + (ok ? 'pass' : 'FAIL'));
  L.push('   HR beside it: ' + ks.map((k) => fx(RR.seasons[k].hr, 3)).join(' / ') + '; mean ' + fx(hm, 3) + ' (read)');
}
// 2. level parts
if (opt.lvl) {
  const ss = [22, 23, 24, 25, 26, 27].map((k) => rd(path.join(opt.lvl, 'm' + k + '.json')).seasons[0]);
  const es = mean(ss.map((s) => s.earned_share_team_exact)), te = mean(ss.map((s) => s.errors_tg));
  const pooled = ss.reduce((a, s) => a + s.counts.earned_team, 0) / ss.reduce((a, s) => a + s.counts.runs, 0);
  const okE = es >= 0.9035 && es <= 0.9265, okT = te >= 0.4063 && te <= 0.4637;
  if (!okE) fails.push('earned share'); if (!okT) fails.push('total errors');
  out.levels = { earned: ss.map((s) => s.earned_share_team_exact), earnedMean: es, earnedPooled: pooled, errors: ss.map((s) => s.errors_tg), errorsMean: te, passE: okE, passT: okT,
    pitchers: ss.map((s) => s.earned_share_pitchers), runs: ss.map((s) => s.runs_tg), unearned: ss.map((s) => s.runs_tg * (1 - s.earned_share_team_exact)) };
  L.push('2. earned share (team), seeds 22-27: ' + ss.map((s) => fx(s.earned_share_team_exact, 4)).join(' / ') + '; mean ' + fx(es, 4) + ' [.9035-.9265] ' + (okE ? 'pass' : 'FAIL') + ' (pooled count ' + fx(pooled, 4) + ', read)');
  L.push('   total errors: ' + ss.map((s) => fx(s.errors_tg, 3)).join(' / ') + '; mean ' + fx(te, 4) + ' [0.4063-0.4637] ' + (okT ? 'pass' : 'FAIL'));
  L.push('   (read) pitchers\' earned share ' + ss.map((s) => fx(s.earned_share_pitchers, 4)).join(' / ') + '; runs ' + ss.map((s) => fx(s.runs_tg, 3)).join(' / '));
}
// 3. j3b3's parts
if (opt.after) {
  const seeds = ['22', '23', '24'];
  const meas = (d) => rd(path.join(d, 'measure.json'));
  const A = meas(opt.after), B = meas(opt.before), H = meas(opt.head);
  const bloopsOf = (X) => { const by = {}; for (const a of X.hs) (by[a[0]] = by[a[0]] || []).push({ year: a[0], la: a[1], ev90: a[2], pa: a[3], wb: a[4], wr: a[5], w: a[4] + a[5], bl: a[6], blh: a[7], wf: a[8], wfh: a[9] });
    const o = {}; for (const y in by) o[y] = M.hitterSide(by[y]).bloops[y]; return o; };
  const BAN = { hr: [1.049, 1.231], meanLA: [12.49, 14.31], oppFBHR: [1.75, 8.25], kPct: [21.85, 23.15], gidp: [0.608, 0.712], popups: [2.14, 3.18], hardFB: [1.93, 2.97], doubles: [1.518, 1.712], triples: [0.101, 0.179, 'read'], bloops: [0.630, 0.708, 'read'] };
  const BA = bloopsOf(A), BB = bloopsOf(B), BH = bloopsOf(H);
  L.push('3. j3b3\'s parts, seeds 22 / 23 / 24 (j3b3\'s point before | head, read)');
  out.parts = [];
  for (const p of R.PARTS) {
    const b = BAN[p.id], d = ['meanLA', 'kPct', 'oppFBHR'].indexOf(p.id) >= 0 ? 2 : 3;
    const val = (X, BX, s) => (p.hitter ? BX['s' + s] : p.get(X.seasons['s' + s]));
    const v = seeds.map((s) => val(A, BA, s)), vb = seeds.map((s) => val(B, BB, s)), vh = seeds.map((s) => val(H, BH, s));
    const ok = v.every((x) => x >= b[0] - 1e-9 && x <= b[1] + 1e-9), gated = b[2] !== 'read';
    if (gated && !ok) fails.push(p.id);
    out.parts.push({ id: p.id, band: b.slice(0, 2), gated, vals: v, before: vb, head: vh, pass: ok });
    L.push('   ' + p.name.padEnd(32) + fx(b[0], d) + '-' + fx(b[1], d) + '  ' + v.map((x) => fx(x, d)).join(' / ') + '  ' + (gated ? (ok ? 'pass' : 'FAIL') : (ok ? 'read: inside' : 'read: outside')) + '  (' + vb.map((x) => fx(x, d)).join(' / ') + ' | ' + vh.map((x) => fx(x, d)).join(' / ') + ')');
  }
  { const v = A.hitters.bipSlope, ok = v >= -1.41 && v <= 1.20; if (!ok) fails.push('bipSlope');
    out.bipSlope = { v, before: B.hitters.bipSlope, head: H.hitters.bipSlope, pass: ok };
    L.push('   Lift\'s in-play slope (pooled)      -1.41 to +1.20  ' + fx(v, 2) + '  ' + (ok ? 'pass' : 'FAIL') + '  (' + fx(B.hitters.bipSlope, 2) + ' | ' + fx(H.hitters.bipSlope, 2) + ')'); }
  L.push('   whiffs a swing by type, drift against j3b3\'s point (triple means; j3b3\'s step-0 bands; head read):');
  out.whiffs = [];
  for (const p of R.LEVELS) {
    const lv = N.levels.find((x) => x.id === p.id), m = (X) => mean(seeds.map((s) => p.get(X.seasons['s' + s])));
    const a = m(A), b = m(B), h = m(H), ok = Math.abs(a - b) <= lv.band + 1e-9;
    if (!ok) fails.push(p.id);
    out.whiffs.push({ id: p.id, after: a, before: b, head: h, band: lv.band, mlb: p.mlb, pass: ok });
    L.push('     ' + p.id.padEnd(9) + fx(b, 2) + ' -> ' + fx(a, 2) + ' (' + (a - b >= 0 ? '+' : '') + fx(a - b, 2) + '; band ' + fx(lv.band, 2) + '; MLB ' + fx(p.mlb, 2) + '; head ' + fx(h, 2) + ')  ' + (ok ? 'pass' : 'FAIL'));
  }
  // 4. ledger, read
  const led = (d) => R.meanParts(seeds.map((s) => ledgerParts(rd(path.join(d, 'ledger' + s + '.json')))));
  const LH = led(opt.head), LA = led(opt.after), LB = led(opt.before);
  const four = R.namedToward(LH, LA);
  L.push('4. read: the ledger\'s fix (e), rate against the head (head -> j3b3\'s point -> combined):');
  for (const x of four) L.push('     ' + x.k.padEnd(20) + fx(x.before, 3) + ' -> ' + fx(LB[x.k], 3) + ' -> ' + fx(x.after, 3) + '  ' + (x.toward ? 'toward' : 'away'));
  const moved = R.ledgerMisses(LH, LA, 1.3).filter((x) => !x.allowed);
  L.push('   off the list past 0.065 against the head: ' + (moved.length ? moved.map((x) => x.k + ' ' + (x.d >= 0 ? '+' : '') + fx(x.d, 3)).join(', ') : 'none'));
  L.push('   against j3b3\'s point past 0.05: ' + (R.ledgerMisses(LB, LA, 1).map((x) => x.k + ' ' + (x.d >= 0 ? '+' : '') + fx(x.d, 3)).join(', ') || 'none'));
  out.ledger = { four, offList: moved.map((x) => x.k) };
  L.push('   runs on 22-24 (read): ' + seeds.map((s) => fx(A.seasons['s' + s].runs, 3)).join(' / ') + '  GIDP/DP read above');
}
L.push('\nverdict (the Node parts above): ' + (fails.length ? 'FAIL (' + fails.join(', ') + ')' : 'every gated part passes'));
out.fails = fails;
console.log(L.join('\n'));
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(out, null, 1) + '\n');
process.exitCode = fails.length ? 1 : 0;
