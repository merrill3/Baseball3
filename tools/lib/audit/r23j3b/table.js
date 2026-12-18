// R2.3j3b: the report's tables from the outputs (out/before, out/sweep/tT.*). node table.js. Reads only.
'use strict';
const fs = require('fs'), path = require('path');
const O = path.join(__dirname, 'out');
const J = (p) => { try { return JSON.parse(fs.readFileSync(path.join(O, p), 'utf8')); } catch (e) { return null; } };
const pts = [['before', 'before/season', 'before/measure.json'], ['t=0', 'sweep/t0.season', 'sweep/t0.measure.json'],
  ['t=0.5', 'sweep/t0.5.season', 'sweep/t0.5.measure.json'], ['t=1', 'sweep/t1.season', 'sweep/t1.measure.json']];
const yr = { 1: '2027', 2: '2028', 3: '2029' };
const f = (x, d) => (x === undefined || x === null || !Number.isFinite(x) ? '–' : x.toFixed(d));
console.log('| point | seed | runs | HR | K % | mean LA | GIDP | pop-ups | 95+ FB | oppo FB HR % | 95+ FB pulled % | SP IP / start | SP pitches / start | busiest RP IP (UL / DL) | season s |');
console.log('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|');
for (const [name, sp, mp] of pts) {
  const M = J(mp);
  for (const s of [1, 2, 3]) {
    const S = J(sp + s + '.json'); if (!S) continue;
    const X = S.line, L = { runs: X['league.runs'], hr: X['league.hr'], k_pct: X['league.k_pct'], starter_ip_per_start: X['league.starter_ip_per_start'], starter_pitches_per_start: X['league.starter_pitches_per_start'] }, R = { "UL Busiest reliever's innings": X["real.UL Busiest reliever's innings"], "DL Busiest reliever's innings": X["real.DL Busiest reliever's innings"] }, m = M ? M[yr[s]] : null;
    console.log('| ' + name + ' | ' + s + ' | ' + f(L.runs, 3) + ' | ' + f(L.hr, 3) + ' | ' + f(L.k_pct, 2) + ' | ' + f(m && m.meanLA, 2) + ' | ' + f(m && m.gidp, 3) + ' | ' +
      f(m && m.popups, 2) + ' | ' + f(m && m.hardFB, 2) + ' | ' + f(m && m.oppFBHR, 2) + ' | ' + f(m && m.hardFBPull, 1) + ' | ' + f(L.starter_ip_per_start, 2) + ' | ' +
      f(L.starter_pitches_per_start, 1) + ' | ' + f(R["UL Busiest reliever's innings"], 1) + ' / ' + f(R["DL Busiest reliever's innings"], 1) + ' | ' + f(X['league.seconds'], 0) + ' |');
  }
}
console.log('\nwhiffs a swing by type (seeds 1-3 pooled; MLB 2024-26 from measure.js on cache v2):');
const T = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], mlb = J('mlb/measure.json');
console.log('| point | ' + T.join(' | ') + ' | largest gap |'); console.log('|---|' + T.map(() => '---|').join('') + '---|');
for (const [name, , mp] of [['MLB', null, 'mlb/measure.json']].concat(pts)) {
  const M = J(mp); if (!M) continue; const w = M.all.whiff;
  const gap = Math.max.apply(null, T.map((t) => Math.abs(w[t] - mlb.all.whiff[t])));
  console.log('| ' + name + ' | ' + T.map((t) => f(w[t], 1)).join(' | ') + ' | ' + (name === 'MLB' ? '' : f(gap, 2)) + ' |');
}
