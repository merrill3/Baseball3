// Head and build side by side on stored seasons: node read.js DIR HEAD BUILD SEEDS   (paired difference, 95 % half-width by t)
'use strict';
const L = require('../rule/lib.js'), fs = require('fs'), path = require('path'), [d, h, b, sd] = process.argv.slice(2), S = L.seeds(sd), H = L.loadSeasons(d, h, S), B = L.loadSeasons(d, b, S), n = S.length;
const card = JSON.parse(fs.readFileSync(path.join(__dirname, '../rule/mlb-card.json'))).seasons, m3 = (k, f) => L.mean(['2024', '2025', '2026'].map((y) => card[y][k][f]));
const tq = { 5: 2.571, 11: 2.201, 23: 2.069 }[n - 1] || 2.2, T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const row = (name, f, mlb, dg = 2) => { const x = H.map(f), y = B.map(f), e = x.map((v, i) => y[i] - v); console.log(name.padEnd(22), L.mean(x).toFixed(dg).padStart(8), L.mean(y).toFixed(dg).padStart(8), ((L.mean(e) >= 0 ? '+' : '') + L.mean(e).toFixed(dg)).padStart(8) + ' +- ' + (tq * L.sd(e) / Math.sqrt(n)).toFixed(dg), mlb === undefined ? '' : '  MLB ' + mlb); };
console.log('seasons ' + L.ranges(S) + ', n ' + n + '\n' + ''.padEnd(22) + h.padStart(9) + b.padStart(9));
for (const [k, g] of [['runs', 3], ['hr', 3], ['k_pct', 2], ['bb_pct', 2], ['starter_ip_per_start', 2], ['starter_ip_share', 1], ['era_sd_starters', 2]]) row(k, (j) => j.line['league.' + k], undefined, g);
row('babip', (j) => j.line.babip, undefined, 4); row('whiff', (j) => j.line.whiff); row('busiest', (j) => j.arsenal.busiest); row('k_sd', (j) => j.arsenal.k_sd);
const MR = { SP: [38.9, 25.3, 17.1, 11, 5.5, 2], RP: [46, 29.4, 15.1, 6.9, 2.2, .2] }, MW = { SP: [.3, 1.2, -.4, -.9, -1.5], RP: [.4, .7, 0, -.9, -2.5] };
for (const r of ['SP', 'RP']) { row(r + ' K %', (j) => j.arsenal[r].k_pct); row(r + ' K % spread', (j) => j.arsenal[r].k_sd); row(r + ' size', (j) => j.arsenal[r].size, r === 'SP' ? 4.91 : 3.83);
  for (let k = 0; k < 4; k++) row(r + ' share #' + (k + 1), (j) => j.arsenal[r].rank[k], MR[r][k], 1); for (let k = 0; k < 5; k++) if (B[0].arsenal[r].byrank_n[k] > 800 ) row(r + ' whiff #' + (k + 1) + ' (n ' + Math.round(L.mean(B.map((j) => j.arsenal[r].byrank_n[k]))) + ')', (j) => j.arsenal[r].byrank[k], MW[r][k] + ' (last season\'s rank)'); }
for (const c of ['', '|SP', '|RP']) for (const t of T) row(t + c + ' whiff', (j) => j.types[t + c].whiff, m3(t + c, 'whiff').toFixed(1));
for (const c of ['', '|SP', '|RP']) for (const t of T) row(t + c + ' use', (j) => j.types[t + c].usage, m3(t + c, 'usage').toFixed(1), 1);
row('ST platoon', (j) => j.types['ST|same'].whiff - j.types['ST|opp'].whiff, '4.61-8.35'); for (const t of ['SL', 'ST']) row(t + ' rv', (j) => j.types[t].rv100, undefined, 3); for (const t of T) row(t + ' speed', (j) => j.move[t].v, undefined, 1); row('ST ride', (j) => j.move.ST.ivb); row('ST side', (j) => j.move.ST.hb);
