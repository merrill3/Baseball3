'use strict';
// R2.3k4f (state.md 326; phase2-r23.md 6.3 item 3j): typeSpot's count factors, per type, written to out/count-factors.json.
// PRE-SET (Claude's defaults, written before the factors were computed): factor[type][group] = MLB's type gap in the group over its
// even-and-ahead gap (k4m's 'ea': even + ahead pooled), each the 2024-26 mean of k4m's per-year raw distance (tools/lib/audit/r23k4m/
// out/mlb.json gap.byType; the same means as tables.md's "(a) MLB by type"); groups [0-0, even, ahead, behind] as pitch.js's
// countGroup. Every type k4m measured gets its own factors (SI FC SL ST CU CH FS); the pooled four (0.56 / 1.13 / 0.80 / 0.53) are
// printed beside them as a check. Both axes take the same factor (the packet: "each type's typeSpot offset x a count factor").
const fs = require('fs'), path = require('path');
const M = require(path.join(__dirname, '../r23k4m/out/mlb.json')), Y = ['2024', '2025', '2026'], G = ['0-0', 'even', 'ahead', 'behind'];
const mean = (f) => Y.reduce((a, y) => a + f(M.years[y]), 0) / Y.length;
const out = {}, r3 = (x) => Math.round(x * 1000) / 1000;
for (const t of Object.keys(M.years['2024'].gap.byType)) {
  const ea = mean((m) => m.gap.byType[t].ea.raw);
  out[t] = G.map((g) => r3(mean((m) => m.gap.byType[t][g].raw) / ea));
}
const pea = mean((m) => m.gap.groups.ea.raw), pooled = G.map((g) => r3(mean((m) => m.gap.groups[g].raw) / pea));
fs.writeFileSync(path.join(__dirname, 'out/count-factors.json'), JSON.stringify({ byType: out, pooled }, null, 1) + '\n');
console.log('type  0-0    even   ahead  behind'); for (const t of Object.keys(out)) console.log(t.padEnd(5), out[t].map((x) => x.toFixed(3)).join('  '));
console.log('pooled', pooled.join(' '));
