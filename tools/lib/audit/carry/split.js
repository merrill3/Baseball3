// The carry spread's parts (R2.3c2 step 1; docs/overhaul/phase2-r23.md section 2, R2.3c2; state.md 200, "The carry spread"):
// a residual (real distance less the engine's) split into a park part, a game part (the balls of one game share it: the
// day's air) and a ball part (the rest: how the ball was struck, and hit_distance_sc's own measuring noise, which is named
// here as part of the ball part, not removed). Pure functions; tools/carrysplit.js reads the balls and prints the result.
//
// The model (Claude's default): u = park + game + ball, nested (games within parks), each part a zero-mean random effect,
// after the residual's systematic part (its mean in a fine exit speed x launch angle x direction bin, the model's form error,
// not a spread) is taken out. The sizes are moment (ANOVA) estimates for an unbalanced nested design (Searle, Casella and
// McCulloch 1992, section 5.4): the ball part from within-game deviations, the game part from game means within parks, the
// park part from park means, each with the coefficients that unequal game and park sizes need.
'use strict';

// Fine bins for the systematic part (Claude's defaults): exit speed 2 mph, launch angle 2 degrees, direction 10 degrees.
const BIN = { ev: 2, la: 2, pull: 10 };
const binOf = (b) => Math.floor(b.ev / BIN.ev) + ':' + Math.floor(b.la / BIN.la) + ':' + Math.floor((b.pull + 45) / BIN.pull);

// Each ball's residual u (b.u set) with its bin's mean taken out; a bin with fewer than minBin balls is left out. Each kept
// residual is scaled by sqrt(n / (n - 1)) so taking out the bin's own mean leaves its variance unbiased. -> kept balls.
function demean(balls, minBin) {
  minBin = minBin || 8;
  const bins = new Map();
  for (const b of balls) { const k = binOf(b); const c = bins.get(k) || { n: 0, s: 0 }; c.n++; c.s += b.e; bins.set(k, c); }
  const out = [];
  for (const b of balls) {
    const c = bins.get(binOf(b));
    if (c.n < minBin) continue;
    b.u = (b.e - c.s / c.n) * Math.sqrt(c.n / (c.n - 1));
    out.push(b);
  }
  return out;
}

// The nested ANOVA: balls with .u, .park, .game. -> { ball, game, park } variances (ft^2, floored at 0), and the counts.
function nested(balls, val) {
  val = val || ((b) => b.u);
  const parks = new Map();
  let N = 0, S = 0;
  for (const b of balls) {
    const x = val(b);
    let p = parks.get(b.park); if (!p) { p = { n: 0, s: 0, games: new Map() }; parks.set(b.park, p); }
    let g = p.games.get(b.game); if (!g) { g = { n: 0, s: 0, ss: 0 }; p.games.set(b.game, g); }
    g.n++; g.s += x; g.ss += x * x; p.n++; p.s += x; N++; S += x;
  }
  const mean = S / N;
  let G = 0, P = 0, SSw = 0, SSg = 0, SSp = 0, sumNg2 = 0, k1 = 0, sumNp2 = 0;
  for (const p of parks.values()) {
    P++;
    const mp = p.s / p.n;
    let ng2 = 0;
    for (const g of p.games.values()) {
      G++;
      const mg = g.s / g.n;
      SSw += g.ss - g.n * mg * mg;
      SSg += g.n * (mg - mp) * (mg - mp);
      ng2 += g.n * g.n;
    }
    SSp += p.n * (mp - mean) * (mp - mean);
    sumNg2 += ng2; k1 += ng2 / p.n; sumNp2 += p.n * p.n;
  }
  // E[SSw] = (N - G) vb; E[SSg] = (G - P) vb + (N - k1) vg; E[SSp] = (P - 1) vb + (k1 - sumNg2 / N) vg + (N - sumNp2 / N) vp.
  const vb = SSw / (N - G);
  const vg = (SSg - (G - P) * vb) / (N - k1);
  const vp = (SSp - (P - 1) * vb - (k1 - sumNg2 / N) * vg) / (N - sumNp2 / N);
  return { ball: vb, game: Math.max(0, vg), park: Math.max(0, vp), rawGame: vg, rawPark: vp, n: N, games: G, parks: P, mean: mean };
}

// A one-way random effect (for the batter's share, as info): groups by key(b) with at least minN balls. -> variance (ft^2).
function oneWay(balls, key, val, minN) {
  const gs = new Map();
  for (const b of balls) { const k = key(b); let g = gs.get(k); if (!g) { g = { n: 0, s: 0, ss: 0 }; gs.set(k, g); } const x = val(b); g.n++; g.s += x; g.ss += x * x; }
  let N = 0, S = 0, SSw = 0, SSb = 0, K = 0, n2 = 0;
  const kept = [...gs.values()].filter((g) => g.n >= (minN || 2));
  for (const g of kept) { N += g.n; S += g.s; K++; n2 += g.n * g.n; }
  const m = S / N;
  for (const g of kept) { const mg = g.s / g.n; SSw += g.ss - g.n * mg * mg; SSb += g.n * (mg - m) * (mg - m); }
  const vw = SSw / (N - K), vb = (SSb - (K - 1) * vw) / (N - n2 / N);
  return { between: Math.max(0, vb), rawBetween: vb, within: vw, groups: K, n: N };
}

module.exports = { BIN, binOf, demean, nested, oneWay };
