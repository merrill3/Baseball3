// R2.3j3b (docs/overhaul/phase2-r23.md 6.3 item 1h): the one fitted lever. SWING.depthLoss = C3's + t x (E1's - C3's), knot by knot.
// C3's and E1's tables have different knots, so both curves (straight lines between knots, flat past the ends: pitch.js knots) are
// read on the union of their knots and blended there; at t = 0 that is C3's curve exactly and at t = 1 E1's (Claude's default).
//   node blend.js T [--round=4]   prints the table as JSON;   require('./blend').table(t, round)
'use strict';
const C3 = { at: [-1.73, 25.62, 29.3, 32.78, 37.1, 67.59], mul: [1.2439, 0.9208, 0.992, 0.9876, 1.0794, 1.0552] }; // r23j3c/out/set/C3.json
const E1 = { at: [-1.73, 18, 25.75, 29.95, 34.25, 40, 67.59], mul: [1.261, 1.025, 0.9686, 1.003, 1.023, 1.019, 0.998] }; // r23j3d/out/set/E1-dloss-mlb.json

function knots(xs, ys, x) {
  if (x <= xs[0]) return ys[0];
  for (let i = 1; i < xs.length; i++) if (x <= xs[i]) return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]);
  return ys[ys.length - 1];
}

function table(t, round) {
  if (t === 1) return { at: E1.at.slice(), mul: E1.mul.slice() };
  if (t === 0) return { at: C3.at.slice(), mul: C3.mul.slice() };
  const at = Array.from(new Set(C3.at.concat(E1.at))).sort((a, b) => a - b);
  const f = round === undefined ? 4 : round, k = Math.pow(10, f);
  const mul = at.map((x) => { const c = knots(C3.at, C3.mul, x), e = knots(E1.at, E1.mul, x); return Math.round((c + t * (e - c)) * k) / k; });
  return { at: at, mul: mul };
}

module.exports = { table: table, C3: C3, E1: E1 };
if (require.main === module) {
  const t = parseFloat(process.argv[2]);
  const r = process.argv.find((s) => s.startsWith('--round='));
  console.log(JSON.stringify(table(t, r ? parseInt(r.slice(8), 10) : undefined)));
}
