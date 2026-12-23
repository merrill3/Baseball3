// The guards' widths, from step 3's stored seasons 161-184 (its build is today's engine), before any season of this step (fork.md 5):
// 3 standard errors at six seasons of the larger of paired noise (SD of build less head there) and unpaired (root 2 x the SD over today's 24).
// node bands.js   writes bands.json
'use strict';
const L = require('../rule/lib.js'), fs = require('fs'), path = require('path'), d = path.join(__dirname, '../r24-03/out/seasons'), S = L.seeds('161-184'), H = L.loadSeasons(d, 'jhead', S), B = L.loadSeasons(d, 'jbuild', S), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], o = {};
const R = [['line/league.bb_pct', 0.3025], ['line/whiff', 0.98483], ['line/babip', 0.00572], ['arsenal/k_sd', 0.3], ['line/league.starter_ip_per_start', 0.1], ['arsenal/busiest', 3], ['line/league.runs', 0], ['line/league.hr', 0], ['line/league.k_pct', 0]];
for (const r of ['', '|SP', '|RP']) for (const t of T) R.push([`types/${t}${r}/whiff`, 0.5]);
for (const [r, min] of R) { const h = H.map((j) => L.value(j, r)), b = B.map((j) => L.value(j, r)), p = L.sd(b.map((x, i) => x - h[i])), u = Math.SQRT2 * L.sd(b); o[r] = { paired: +p.toPrecision(4), unpaired: +u.toPrecision(4), width: +Math.max(min, 3 * Math.max(p, u) / Math.sqrt(6)).toPrecision(4) }; }
fs.writeFileSync(path.join(__dirname, 'bands.json'), JSON.stringify(o, null, 1).replace(/\{\n\s+/g, '{ ').replace(/,\n\s{3}/g, ', ').replace(/\n\s+\}/g, ' }') + '\n'); console.log(fs.readFileSync(path.join(__dirname, 'bands.json'), 'utf8'));
