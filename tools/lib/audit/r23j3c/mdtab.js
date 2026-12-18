// R2.3j3c: the report's lever table (markdown). node mdtab.js PTSDIR LIFTDIR REF POINT... ; ledger counts a team-game, the mix's count
// part in runs (runledger.js), runs, HR, K, mean LA, the opposite fly balls' HR and 100+ shares, Lift's slope and paired worth (mean of seeds run).
'use strict';
const fs = require('fs'), path = require('path');
const [dir, ldir, ref, ...pts] = process.argv.slice(2);
const short = { 'hard grounders (90+, <10)': 'hardGB', 'liners (10-25 deg)': 'LD', 'soft grounders (<90 mph, <10 deg)': 'softGB', 'pop-ups (50+ deg)': 'PU',
  'fly balls 25-50 deg, <95 mph': 'softFB', 'fly balls 25-50 deg, 95+ mph': 'hardFB' };
const rd = (p, e) => fs.readFileSync(path.join(dir, p + e), 'utf8');
const g = (t, re) => { const m = t.match(re); return m ? +m[1] : NaN; };
const row = (p) => { const j = JSON.parse(rd(p, '.ledger.json')), n = {}, c = {}; for (const r of j.groups) { n[short[r.group]] = r.eng_per_tg; c[short[r.group]] = r.count; }
  const t = rd(p, '.txt'), k = rd(p, '.ktype.txt');
  const w = [1, 2].map((s) => { try { return JSON.parse(fs.readFileSync(path.join(ldir, `${p}.s${s}.json`), 'utf8')).worth; } catch (e) { return null; } }).filter((x) => x !== null);
  return { n, cnt: Object.values(c).reduce((a, b) => a + b, 0), runs: j.runs.eng_score_cols, hr: g(t, /HR ([\d.]+) a team-game/), k: g(k, /K % ([\d.]+)/),
    la: g(t, /mean LA ([\d.]+)/), ohr: g(t, /oppo .*HR ([\d.]+) %;/), o100: g(t, /opposite EV [\d.]+, 100\+ ([\d.]+) %/), oshare: g(t, /oppo\s+([\d.]+) % of flies/),
    slope: g(t, /wOBA per SD of mean LA [-\d.]+ \(about ([-\d.]+)/), worth: w.length ? (w.reduce((a, b) => a + b, 0) / w.length).toFixed(2) + (w.length < 2 ? ' (s1)' : '') : 'not run' }; };
const f2 = (x) => x.toFixed(2), f3 = (x) => x.toFixed(3), sg = (x) => (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(2);
console.log('| point | pop-ups | 95+ fly | soft fly | liners | grounders | mix (runs) | runs | HR | K % | LA | opp fly % | opp HR % | opp 100+ % | Lift slope | Lift worth |');
console.log('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|');
const R = row(ref);
for (const p of [ref, ...pts]) { const r = row(p), d = (k) => p === ref ? '' : ' (' + sg(r.n[k] - R.n[k]) + ')';
  console.log(`| ${p} | ${f2(r.n.PU)}${d('PU')} | ${f2(r.n.hardFB)}${d('hardFB')} | ${f2(r.n.softFB)}${d('softFB')} | ${f2(r.n.LD)}${d('LD')} | ${f2(r.n.softGB + r.n.hardGB)}${p === ref ? '' : ' (' + sg(r.n.softGB + r.n.hardGB - R.n.softGB - R.n.hardGB) + ')'} | ${sg(r.cnt)} | ${f3(r.runs)} | ${f3(r.hr)} | ${r.k} | ${f2(r.la)} | ${r.oshare} | ${r.ohr} | ${r.o100} | ${r.slope} | ${r.worth} |`); }
