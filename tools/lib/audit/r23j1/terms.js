// R2.3j1: the engine's fly balls (25-50 deg) split by the term of the pull formula that sent them the opposite way.
//   node terms.js OUT/terms.tsv
// pull (B3.pitch.resolve; above 0 toward the opposite field) = pullAt0 + path (-pathPull x path) + tm (sprayPerMs x timing)
// + inside (-insidePull x inside) + lift (sprayLA x lift, under the ball) + top (sprayTop x lift, over it) + ang (sprayAng x LA) + noise.
// Opposite = more than 15 deg the other way (r23d4/flydir.js). Claude's defaults: a ball's term is the one adding the most toward
// the opposite field (pullAt0 aside); "without X" = the share still opposite with that term's part set to 0.
'use strict';
const fs = require('fs');
const f = process.argv[2];
const L = fs.readFileSync(f, 'utf8').trim().split('\n');
const H = L[0].split('\t'), rows = L.slice(1).map((l) => { const v = l.split('\t'), o = {}; H.forEach((k, i) => { o[k] = k === 'stand' || k === 'res' ? v[i] : Number(v[i]); }); return o; });
const fly = rows.filter((o) => o.la >= 25 && o.la <= 50);
const T = ['path', 'tm', 'inside', 'lift', 'top', 'ang', 'noise'];
for (const o of fly) o.noise = o.pull - o.base - o.path - o.tm - o.inside - o.lift - o.top - o.ang;
const oppo = fly.filter((o) => o.pull > 15);
const mean = (a, g) => a.reduce((s, o) => s + g(o), 0) / a.length;
const pct = (x) => (100 * x).toFixed(1);
console.log('fly balls (25-50 deg) ' + fly.length + '; opposite ' + pct(oppo.length / fly.length) + ' %, EV ' + mean(oppo, (o) => o.ev).toFixed(1) + ', 100+ mph ' + pct(oppo.filter((o) => o.ev >= 100).length / oppo.length) + ' %, HR ' + pct(oppo.filter((o) => o.res === 'HR').length / oppo.length) + ' %');
console.log('mean term (deg toward the opposite field): all fly balls / opposite ones');
for (const k of ['base'].concat(T)) console.log('  ' + k.padEnd(7) + mean(fly, (o) => o[k]).toFixed(2).padStart(8) + mean(oppo, (o) => o[k]).toFixed(2).padStart(8));
const by = {};
for (const o of oppo) { let best = null; for (const k of T) if (best === null || o[k] > o[best]) best = k; (by[best] = by[best] || []).push(o); }
console.log('the term that sent them (largest push the other way): share of the opposite fly balls, their EV, 100+ mph share, HR rate, read share, mean timing (ms)');
for (const k of T) { const a = by[k] || []; if (!a.length) { console.log('  ' + k.padEnd(7) + '   0'); continue; }
  console.log('  ' + k.padEnd(7) + pct(a.length / oppo.length).padStart(6) + ' %   EV ' + mean(a, (o) => o.ev).toFixed(1) + '   100+ ' + pct(a.filter((o) => o.ev >= 100).length / a.length) + ' %   HR ' + pct(a.filter((o) => o.res === 'HR').length / a.length) + ' %   read ' + pct(mean(a, (o) => o.read)) + ' %   timing ' + mean(a, (o) => o.timing).toFixed(1)); }
console.log('still opposite without the term (share of all fly balls; today ' + pct(oppo.length / fly.length) + ' %):');
for (const k of T) console.log('  without ' + k.padEnd(7) + pct(fly.filter((o) => o.pull - o[k] > 15).length / fly.length) + ' %');
// exit speed against timing, all fly balls and opposite ones
console.log('opposite fly balls by timing (ms; above 0 late): share, EV');
for (const [lo, hi] of [[-200, -20], [-20, -5], [-5, 5], [5, 20], [20, 200]]) { const a = oppo.filter((o) => o.timing >= lo && o.timing < hi), b = fly.filter((o) => o.timing >= lo && o.timing < hi);
  console.log('  ' + (lo + '..' + hi).padEnd(10) + pct(a.length / oppo.length).padStart(6) + ' %  EV ' + (a.length ? mean(a, (o) => o.ev).toFixed(1) : '-') + '   (oppo share of the bin ' + pct(a.length / Math.max(1, b.length)) + ' %)'); }
console.log('unread pitches: share of all fly balls ' + pct(mean(fly, (o) => 1 - o.read)) + ' %, of opposite ones ' + pct(mean(oppo, (o) => 1 - o.read)) + ' %; EV of unread / read fly balls ' + mean(fly.filter((o) => !o.read), (o) => o.ev).toFixed(1) + ' / ' + mean(fly.filter((o) => o.read), (o) => o.ev).toFixed(1));
