'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s, fix (a); state.md 349, 353; report 350): the win expectancy and the leverage index, built
// from audit-cache-v2's own half-innings. One table for both sides (the engine's entries are read off the MLB table).
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - SOURCE: the cache has no score column, so mlb.js rebuilds each game's score from the base-out states (b1's way: runs on a
//   step = runners + outs + 1 if the plate appearance ended - the next step's runners + outs). A run on a half-inning's last play
//   is lost; that is only a walk-off's winning runs (a half ending on its third out can't score on the third out, bar a timing
//   play), so the margins BEFORE every plate appearance stand, and the game's winner is the rebuilt score's, or the home team
//   when the game ended in a walk-off. mlb.js checks the rebuilt runs of every half against Savant's delta_run_exp (its sum over a
//   half is the runs minus the start's run expectancy) and prints the agreement by inning: that is the margin-error report.
// - STATE: at a plate appearance's first pitch: inning (10 = the 10th and later), half (0 top, 1 bottom), outs, bases (bit 1 = on
//   first, 2 = second, 4 = third), the home team's lead (home minus away). Reliever entry is read at his first batter's first pitch.
// - RE(outs, bases): the mean runs scored from that state to the half's end, over every half that ended on a third out (rebuilt
//   runs, this cache, 3 seasons pooled). It is only the base-out term of the win expectancy.
// - WIN EXPECTANCY: for each inning (1-9, 10+) and half, the home win rate as a smooth function of x = (home lead) + s * RE(outs,
//   bases), s = +1 with the home team batting (bottom), -1 with the away team batting (top): a Gaussian-kernel average of the
//   outcomes over x (every plate-appearance start; bandwidth 0.25 runs; a 0.05-run grid, linear between), and where fewer than 40
//   plate appearances' kernel weight is near x (the far tails) a logistic fit of the same data (iteratively reweighted least
//   squares) takes over. A logistic alone was tried first and misfit the late innings (the bottom of the 8th-9th, trailing by 1:
//   observed .29 / .20, fitted .37 / .27), so the kernel is the table. Chosen over a raw inning x outs x bases x margin cell table
//   because that is 10 k cells over 0.55 M states and its cell noise (a win rate off by 0.03-0.05 in thin cells) would inflate the
//   leverage's |change in WE| in the quiet states; checked against the raw cells (mlb.js: observed vs table home-win rate by
//   inning 7-9 and lead, outs 0 and bases empty) and the report prints that table.
// - LEVERAGE INDEX (Tango's: the expected |change in WE| of the next plate appearance, over the average): the next plate
//   appearance's outcomes are the cache's own, by (outs, bases): (outs after, bases after, runs scored), pooled over every inning and
//   lead (the final plate appearance of a walk-off is left out: its runs are unseen). From a state s, LI(s) = sum over outcomes of
//   P(outcome | outs, bases) x |WE(next state) - WE(s)|, the next state following the rules (a third out passes the half; the game
//   ends after the top of the 9th+ with the home team ahead, after the bottom of the 9th+ with the home team ahead, and on any run
//   that puts the home team ahead in the bottom of the 9th+; an extra inning starts with a runner on second), divided by the mean of
//   that quantity over every plate appearance in the cache (so the average plate appearance is 1.00). Leverage is symmetric in the
//   two teams, so one number reads for the team at bat and the team in the field.
const RUNS_CAP = 4;
const nIn = (inn) => Math.min(inn, 10);

function fitLogit(xs, ys) {
  let a = 0.3, b = 0;
  for (let it = 0; it < 30; it++) {
    let s0 = 0, sx = 0, sxx = 0, g0 = 0, g1 = 0;
    for (let i = 0; i < xs.length; i++) {
      const z = a * xs[i] + b, p = 1 / (1 + Math.exp(-z)), w = Math.max(p * (1 - p), 1e-6);
      g0 += ys[i] - p; g1 += (ys[i] - p) * xs[i];
      s0 += w; sx += w * xs[i]; sxx += w * xs[i] * xs[i];
    }
    const det = s0 * sxx - sx * sx;
    const db = (sxx * g0 - sx * g1) / det, da = (s0 * g1 - sx * g0) / det;
    a += da; b += db;
    if (Math.abs(da) + Math.abs(db) < 1e-9) break;
  }
  return [a, b];
}

// games: [{ pa: [{ inn, half, outs, bases, m, next }], homeWin, walkoff }]; pa.next = the next plate appearance in the same half
// as { outs, bases, runs } (runs by the batting team), or null when the PA ended the half (third out) or the game.
function build(games) {
  // RE
  const re = { n: new Array(24).fill(0), r: new Array(24).fill(0) };
  for (const g of games) for (const h of g.halves) if (h.full) for (const p of h.pa) { const k = p.outs * 8 + p.bases; re.n[k]++; re.r[k] += h.runs - p.runsBefore; }
  const RE = re.n.map((n, k) => (n ? re.r[k] / n : 0));
  // WE fits
  const pts = {};
  for (const g of games) { if (g.homeWin === null) continue; for (const h of g.halves) for (const p of h.pa) {
    const k = nIn(p.inn) + ':' + p.half, o = pts[k] = pts[k] || { x: [], y: [] };
    o.x.push(p.m + (p.half ? 1 : -1) * RE[p.outs * 8 + p.bases]); o.y.push(g.homeWin ? 1 : 0);
  } }
  const fit = {}, grid = {};
  const X0 = -14, DX = 0.05, NG = Math.round(28 / DX) + 1, H = 0.25, KR = Math.ceil(4 * H / DX);
  for (const k in pts) {
    fit[k] = fitLogit(pts[k].x, pts[k].y);
    const cn = new Float64Array(NG), cw = new Float64Array(NG);
    pts[k].x.forEach((x, i) => { const j = Math.round((x - X0) / DX); if (j >= 0 && j < NG) { cn[j]++; cw[j] += pts[k].y[i]; } });
    const v = new Float64Array(NG);
    for (let j = 0; j < NG; j++) {
      let sn = 0, sw = 0;
      for (let d = -KR; d <= KR; d++) { const q = j + d; if (q < 0 || q >= NG) continue; const w = Math.exp(-0.5 * (d * DX / H) * (d * DX / H)); sn += w * cn[q]; sw += w * cw[q]; }
      v[j] = sn >= 40 ? sw / sn : -1;
    }
    grid[k] = Array.from(v, (z) => +z.toFixed(5));
  }
  // outcomes by (outs, bases)
  const oc = [];
  for (let k = 0; k < 24; k++) oc.push({});
  for (const g of games) for (const h of g.halves) for (let i = 0; i < h.pa.length; i++) {
    const p = h.pa[i], last = i === h.pa.length - 1;
    if (last && g.walkoff && h.final) continue;
    const key = last ? '3:0:0' : h.pa[i + 1].outs + ':' + h.pa[i + 1].bases + ':' + Math.min(RUNS_CAP, h.pa[i + 1].runsBefore - p.runsBefore);
    const o = oc[p.outs * 8 + p.bases]; o[key] = (o[key] || 0) + 1;
  }
  const T = oc.map((o) => { const n = Object.values(o).reduce((s, x) => s + x, 0); return Object.keys(o).map((k) => { const [o2, b2, r] = k.split(':').map(Number); return { o: o2, b: b2, r, p: o[k] / n }; }); });
  const table = { RE, fit, grid, T, lbar: 1, x0: X0, dx: DX };
  // the average |change| over every plate appearance
  let s = 0, n = 0;
  for (const g of games) for (const h of g.halves) for (const p of h.pa) { s += rawLI(table, p.inn, p.half, p.outs, p.bases, p.m); n++; }
  table.lbar = s / n;
  return table;
}

function we(t, inn, half, outs, bases, m) {
  const k = nIn(inn) + ':' + half, f = t.fit[k], x = m + (half ? 1 : -1) * t.RE[outs * 8 + bases];
  const u = (x - t.x0) / t.dx, j = Math.floor(u), g = t.grid[k];
  if (j >= 0 && j + 1 < g.length && g[j] >= 0 && g[j + 1] >= 0) return g[j] + (g[j + 1] - g[j]) * (u - j);
  return 1 / (1 + Math.exp(-(f[0] * x + f[1])));
}

// the win expectancy of the state the half's end or a plate appearance leads to
function weAfter(t, inn, half, outs, bases, m) {
  if (outs >= 3) { // the half is over
    if (half === 0) return inn >= 9 && m > 0 ? 1 : we(t, inn, 1, 0, inn >= 10 ? 2 : 0, m);
    if (inn >= 9 && m !== 0) return m > 0 ? 1 : 0;
    return we(t, inn + 1, 0, 0, inn + 1 >= 10 ? 2 : 0, m);
  }
  if (half === 1 && inn >= 9 && m > 0) return 1; // a walk-off
  return we(t, inn, half, outs, bases, m);
}

function rawLI(t, inn, half, outs, bases, m) {
  const w0 = we(t, inn, half, outs, bases, m);
  let s = 0;
  for (const o of t.T[outs * 8 + bases]) s += o.p * Math.abs(weAfter(t, inn, half, o.o, o.b, m + (half ? 1 : -1) * o.r) - w0);
  return s;
}
function LI(t, inn, half, outs, bases, m) { return rawLI(t, inn, half, outs, bases, m) / t.lbar; }

module.exports = { build, we, LI, nIn };
