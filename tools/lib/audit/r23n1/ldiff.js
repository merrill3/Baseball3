'use strict';
// R2.3n1: the ledger parts of lever points against the base, in ledger units (runs a team-game; runledger.js's JSON).
//   node tools/lib/audit/r23n1/ldiff.js out/ledger-base.json out/ledger-X.json [...]
const fs = require('fs');
const [base, ...pts] = process.argv.slice(2).map((f) => ({ f, j: JSON.parse(fs.readFileSync(f, 'utf8')) }));
const parts = (j) => {
  const o = { runs: j.runs.eng_re, running: j.running.part, rate: j.totals.rate, context: j.totals.ctx, advance: j.totals.adv };
  for (const k in j.rolled) o[k + ' (sum)'] = j.rolled[k].rate + j.rolled[k].context + j.rolled[k].advance;
  for (const c of j.classes) if (/^(GB|LD) (DP|1B|2B|out|E)$/.test(c.cls)) { o[c.cls + ' n/tg'] = c.eng_per_tg; o[c.cls + ' adv'] = c.advance; }
  for (const g of j.groups) o['conv ' + g.group] = g.conversion;
  return o;
};
const B = parts(base.j);
const names = pts.map((p) => p.f.replace(/.*ledger-|\.json/g, ''));
console.log('part'.padEnd(44) + 'base'.padStart(9) + names.map((n) => n.padStart(12)).join(''));
for (const k of Object.keys(B)) {
  const v = pts.map((p) => parts(p.j)[k]);
  console.log(k.padEnd(44) + B[k].toFixed(3).padStart(9) + v.map((x) => ((x - B[k] >= 0 ? '+' : '') + (x - B[k]).toFixed(3)).padStart(12)).join(''));
}
