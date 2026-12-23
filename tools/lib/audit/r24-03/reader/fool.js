// Does the rule stop a bad build?   node fool.js DIR_BUILD DIR_BAD ARM [SCALE_TO_RP_WHIFF_POINTS]
// ARM's six seasons (122-127) less the build's give every line's shift; the shift, scaled if asked so relievers' whiffs (all types) move by
// that much, is added to the build's 24 stored seasons (104-127) and judged at 12 and 24 seasons, two-stage, by rule.json as frozen.
'use strict';
const path = require('path'), L = require('../../rule/lib.js'), rule = JSON.parse(require('fs').readFileSync(path.join(__dirname, '../rule.json')));
const [dir, bad, arm, to] = process.argv.slice(2), six = L.seeds('122-127'), all = L.seeds('104-127');
const H6 = L.loadSeasons(dir, 'head', six), B6 = L.loadSeasons(dir, 'build', six), X6 = L.loadSeasons(bad, arm, six), C6 = L.columns(rule, B6, X6);
const rp = (J) => L.mean(J.map((j) => j.types['all|RP'].whiff)), sp = (J) => L.mean(J.map((j) => j.types['all|SP'].whiff)), d = (f) => (f(X6) - f(B6));
const k = to ? +to / d(rp) : 1, shift = {}; for (const id in C6) shift[id] = k * (L.mean(C6[id].b) - L.mean(C6[id].h));
console.log(arm, 'as played: whiffs a 100 swings, relievers', d(rp).toFixed(2), 'starters', d(sp).toFixed(2), '; scaled by', k.toFixed(2));
for (const r of ['SP', 'RP']) console.log('  K % ' + r, L.mean(H6.map((j) => j.arsenal[r].k_pct)).toFixed(2), 'head', L.mean(B6.map((j) => j.arsenal[r].k_pct)).toFixed(2), 'build', L.mean(X6.map((j) => j.arsenal[r].k_pct)).toFixed(2), arm, '; size', L.mean(B6.map((j) => j.arsenal[r].size)).toFixed(2), L.mean(X6.map((j) => j.arsenal[r].size)).toFixed(2));
console.log('  as played, six seasons, missed:', L.verdict(rule, H6, X6).filter((v) => !v.ok).map((v) => v.id + ' ' + v.b.toFixed(v.digits) + ' [' + v.lo.toFixed(v.digits) + ', ' + v.hi.toFixed(v.digits) + ']').join('; ') || 'none');
const C = L.columns(rule, L.loadSeasons(dir, 'head', all), L.loadSeasons(dir, 'build', all));
for (const m of [12, 24]) { const r = L.chance(rule, C, L.draw(24, m, 6000, true, L.rng(3)), m, null, shift); console.log('  a judge of ' + m + ': passes ' + r.all.toFixed(1) + ' %; weakest lines ' + Object.entries(r.alone).sort((a, b) => a[1] - b[1]).slice(0, 7).map((x) => x[0].slice(0) + ' ' + x[1].toFixed(0)).join(', ')); }
