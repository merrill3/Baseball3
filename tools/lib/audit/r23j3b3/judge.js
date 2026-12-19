// R2.3j3b3: the judgement. The pre-set rule (rule.js) widened by step 0's factor (out/noise/noise.json), on one judged triple.
//   node judge.js AFTER START HEAD "19 20 21" [--runs=RUNS_DIR] [--json=FILE]
// AFTER / START / HEAD: run.sh outputs on the triple (measure.json, ledger<seed>.json): the fitted point, this packet's start (j3b2's
// closest point; the levels' before) and the merged head (the ledger's before, 1l (iii)). RUNS_DIR: a measure.json of the point on
// seeds 25-30 (the owner's run gate; HR read beside it). Exit 1 when a part fails.
'use strict';
const fs = require('fs'), path = require('path');
const R = require('./rule');
const M = require('../r23j3b2/measure');
const { ledgerParts } = require('../drift/drift');
const args = process.argv.slice(2), opt = {}, files = [];
for (const a of args) { const m = /^--([^=]+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; else files.push(a); }
const [ad, sd, hd, sl] = files, seeds = sl.split(/\s+/);
const rd = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const N = rd(path.join(__dirname, 'out/noise/noise.json')), f = N.f;
const meas = (d) => rd(path.join(d, 'measure.json'));
const A = meas(ad), S = meas(sd), H = meas(hd);
// bloops, terciles cut per season (fix (c))
const bloopsOf = (X) => { const by = {}; for (const a of X.hs) (by[a[0]] = by[a[0]] || []).push({ year: a[0], la: a[1], ev90: a[2], pa: a[3], wb: a[4], wr: a[5], w: a[4] + a[5], bl: a[6], blh: a[7], wf: a[8], wfh: a[9] });
  const o = {}; for (const y in by) o[y] = M.hitterSide(by[y]).bloops[y]; return o; };
const BA = bloopsOf(A), BS = bloopsOf(S), BH = bloopsOf(H);
const val = (X, BX, p, s) => (p.hitter ? BX['s' + s] : p.get(X.seasons['s' + s]));
const fx = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const fails = [], out = { f, seeds, rows: [], levels: [], ledger: null };
const L = [];
L.push('R2.3j3b3 judgement on seeds ' + seeds.join(', ') + ': the rule widened by step 0\'s f = ' + f + ' (spread only)\n');
L.push('| part | band (as written) | ' + seeds.map((s) => 's' + s).join(' | ') + ' | start ' + seeds.join(' / ') + ' | head ' + seeds.join(' / ') + ' | verdict | as written |');
L.push('|---|---|' + seeds.map(() => '---|').join('') + '---|---|---|---|');
for (const p of R.PARTS) {
  const [lo, hi] = R.band(p, f), d = p.id === 'meanLA' || p.id === 'kPct' || p.id === 'oppFBHR' ? 2 : 3;
  const v = seeds.map((s) => val(A, BA, p, s)), vs = seeds.map((s) => val(S, BS, p, s)), vh = seeds.map((s) => val(H, BH, p, s));
  const ok = v.every((x) => R.pass(p, x, f)), okW = v.every((x) => R.pass(p, x, 1));
  if (!ok) fails.push(p.id);
  out.rows.push({ id: p.id, band: [lo, hi], vals: v, start: vs, head: vh, pass: ok, passWritten: okW });
  L.push('| ' + p.name + ' | ' + fx(lo, d) + '–' + fx(hi, d) + ' (' + p.lo + '–' + p.hi + ') | ' + v.map((x) => fx(x, d)).join(' | ') + ' | ' + vs.map((x) => fx(x, d)).join(' / ') + ' | ' + vh.map((x) => fx(x, d)).join(' / ') + ' | ' + (ok ? 'pass' : '**fail**') + ' | ' + (okW ? 'pass' : 'fail') + ' |');
}
{
  const p = R.POOLED[0], [lo, hi] = R.band(p, f), v = A.hitters.bipSlope, ok = R.pass(p, v, f);
  if (!ok) fails.push(p.id);
  out.rows.push({ id: p.id, band: [lo, hi], vals: [v], start: [S.hitters.bipSlope], head: [H.hitters.bipSlope], pass: ok, passWritten: R.pass(p, v, 1) });
  L.push('| ' + p.name + ' (pooled) | ' + fx(lo, 2) + ' to ' + fx(hi, 2) + ' (' + p.lo + ' to ' + p.hi + ') | ' + fx(v, 2) + seeds.slice(1).map(() => ' | ').join('') + ' | ' + fx(S.hitters.bipSlope, 2) + ' | ' + fx(H.hitters.bipSlope, 2) + ' | ' + (ok ? 'pass' : '**fail**') + ' | ' + (R.pass(p, v, 1) ? 'pass' : 'fail') + ' |');
}
// levels: whiffs as drift against the start
L.push('\nlevels (fix (f)): whiffs a swing by type, the triple\'s mean against the start\'s on the same seeds (band from step 0: 3.5 x SD x sqrt(2/3))');
for (const p of R.LEVELS) {
  const lv = N.levels.find((x) => x.id === p.id);
  const ma = seeds.reduce((a, s) => a + p.get(A.seasons['s' + s]), 0) / seeds.length, ms = seeds.reduce((a, s) => a + p.get(S.seasons['s' + s]), 0) / seeds.length;
  const ok = Math.abs(ma - ms) <= lv.band + 1e-9;
  if (!ok) fails.push(p.id);
  out.levels.push({ id: p.id, after: ma, start: ms, d: ma - ms, band: lv.band, mlb: p.mlb, pass: ok });
  L.push('  ' + p.id.padEnd(9) + ' ' + fx(ms, 2) + ' -> ' + fx(ma, 2) + ' (' + (ma - ms >= 0 ? '+' : '') + fx(ma - ms, 2) + '; band ' + fx(lv.band, 2) + '; MLB ' + fx(p.mlb, 2) + ')  ' + (ok ? 'pass' : 'FAIL'));
}
// HR as drift against the start (read)
const mean = (X, g) => seeds.reduce((a, s) => a + g(X.seasons['s' + s]), 0) / seeds.length;
const hrA = mean(A, (o) => o.hr), hrS = mean(S, (o) => o.hr);
L.push('\nHR read as drift against the start (fix (g); read, not gated): ' + fx(hrS, 3) + ' -> ' + fx(hrA, 3) + ' (' + fx(hrA - hrS, 3) + '; band ' + fx(N.hrDrift, 3) + ')' + (Math.abs(hrA - hrS) > N.hrDrift ? ' past the band' : ' inside'));
out.hrDrift = { after: hrA, start: hrS, band: N.hrDrift };
L.push('runs on these seeds (read; the gate is on 25-30): ' + seeds.map((s) => fx(A.seasons['s' + s].runs, 3)).join(' / ') + ' (start ' + seeds.map((s) => fx(S.seasons['s' + s].runs, 3)).join(' / ') + ')');
// the ledger against the head
const led = (d) => R.meanParts(seeds.map((s) => ledgerParts(rd(path.join(d, 'ledger' + s + '.json')))));
const LH = led(hd), LA = led(ad), LS = led(sd), bar = R.LEDGER_BAR * f;
const moved = R.ledgerMisses(LH, LA, f), off = moved.filter((x) => !x.allowed);
const movedW = R.ledgerMisses(LH, LA, 1), offW = movedW.filter((x) => !x.allowed);
if (off.length) fails.push('ledger');
L.push('\nthe ledger (seeds pooled, against the head on the same seeds): parts past the widened bar ' + fx(bar, 4) + ' (as written 0.05: ' + movedW.length + ' past, ' + offW.length + ' off the list)');
for (const x of moved) L.push('  ' + (x.allowed ? (x.named ? 'named, toward MLB ' : 'on the list        ') : (x.named ? 'NAMED, AWAY       ' : 'OFF THE LIST      ')) + x.k.padEnd(28) + fx(x.before, 3).padStart(8) + ' -> ' + fx(x.after, 3).padStart(8) + '  (' + (x.d >= 0 ? '+' : '') + fx(x.d, 3) + ')' + (x.allowed ? '' : '  FAIL'));
const four = R.namedToward(LH, LA), away = four.filter((x) => !x.toward);
if (away.length) fails.push('ledger-named(' + away.map((x) => x.k.replace('class.', '').replace('|rate', '')).join(',') + ')');
L.push('  fix (e), as written: the four named classes must each move toward MLB (rate, against the head; head -> start -> point):');
for (const x of four) L.push('    ' + x.k.padEnd(20) + fx(x.before, 3) + ' -> ' + fx(LS[x.k], 3) + ' -> ' + fx(x.after, 3) + '  ' + (x.toward ? 'toward' : 'AWAY: FAIL'));
out.named = four;
L.push('  against the start (read): ' + R.ledgerMisses(LS, LA, 1).map((x) => x.k + ' ' + (x.d >= 0 ? '+' : '') + fx(x.d, 3)).join(', '));
out.ledger = { bar, moved, off: off.map((x) => x.k), offWritten: offW.map((x) => x.k) };
// runs on 25-30
if (opt.runs) {
  const RR = rd(path.join(opt.runs, 'measure.json')), ks = Object.keys(RR.seasons).sort((a, b) => +a.slice(1) - +b.slice(1));
  const rm = ks.reduce((a, k) => a + RR.seasons[k].runs, 0) / ks.length, hm = ks.reduce((a, k) => a + RR.seasons[k].hr, 0) / ks.length;
  const ok = rm >= R.RUNS.lo && rm <= R.RUNS.hi;
  if (!ok) fails.push('runs');
  out.runs = { seeds: ks, runs: ks.map((k) => RR.seasons[k].runs), mean: rm, hr: ks.map((k) => RR.seasons[k].hr), hrMean: hm, pass: ok };
  L.push('\nthe run level (owner\'s gate): runs on ' + ks.join(', ') + ': ' + ks.map((k) => fx(RR.seasons[k].runs, 3)).join(' / ') + '; mean ' + fx(rm, 3) + ' [4.3-4.6 absolute] ' + (ok ? 'pass' : '**FAIL**'));
  L.push('HR beside it: ' + ks.map((k) => fx(RR.seasons[k].hr, 3)).join(' / ') + '; mean ' + fx(hm, 3) + ' (read)');
} else L.push('\nthe run level: not given (--runs)');
L.push('\nverdict: ' + (fails.length ? 'FAIL (' + fails.join(', ') + ')' : 'every part passes'));
out.fails = fails;
console.log(L.join('\n'));
if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(out, null, 1) + '\n');
process.exitCode = fails.length ? 1 : 0;
