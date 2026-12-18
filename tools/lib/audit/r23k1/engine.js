'use strict';
// R2.3k1 item (d): the tunnel term's run value per unit, on today's engine, with the test hook (hook.js, loaded by B3_TWEAK) in paired
// replays (tools/lib/value.js: the same plate appearances, the same random numbers; the hook draws none of its own). Measuring only.
// Usage: node tools/lib/audit/r23k1/engine.js [--games=2000] [--seed=1] [--k=1] [--json=FILE]
// Steps (Claude's defaults): (1) k = 0 with the hook logging: the engine's planned-path distances of different-type pairs, their
//   lowest tercile as the cut (H3's rule), and the engine's own H3-style lifts (the second pitch's chase and whiff against its type x
//   count x attack-zone stratum, same / matched / middle / unmatched), beside MLB's (H3: chase 1.065 / 1.180 / 1.033 / 0.770, whiff
//   1.057 / 0.965 / 0.974 / 0.969). (2) k = K/2 and K: runs a team-game against k = 0 (paired; the standard error from the per-PA
//   differences), K %, BB %, chase, whiff a swing. Runs per unit of k = the slope through the two points.
process.env.B3_TWEAK = process.env.B3_TWEAK || require('path').join(__dirname, 'hook.js');
const fs = require('fs');
const { loadCore } = require('../../load');
const V = require('../../value');
const H = require('./hook').state;

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);

function lifts(log, cuts) {
  const grp = (r) => (r.grp === 0 ? 0 : r.d <= cuts[0] ? 1 : r.d > cuts[1] ? 3 : 2), st = (r) => (r.t * 12 + r.cc) * 5 + r.zone;
  const L = log.filter((r) => r.t >= 0 && r.zone !== undefined);
  const S = new Map(); for (const r of L) { const k = st(r); const a = S.get(k) || [0, 0, 0, 0]; if (r.zone >= 3) { a[0]++; a[1] += r.sw; } if (r.sw) { a[2]++; a[3] += r.wh; } S.set(k, a); }
  const G = [0, 1, 2, 3].map(() => [0, 0, 0, 0, 0, 0, 0, 0]); // chase obs, exp, n out, whiff obs, exp, n sw, n, unread
  for (const r of L) { const g = G[grp(r)], a = S.get(st(r)); g[6]++; g[7] += 1 - r.read; if (r.zone >= 3) { g[0] += r.sw; g[1] += a[1] / a[0]; g[2]++; } if (r.sw) { g[3] += r.wh; g[4] += a[3] / a[2]; g[5]++; } }
  return ['same', 'matched', 'middle', 'unmatched'].map((n, i) => { const g = G[i]; return { group: n, n: g[6], share: sig(g[6] / L.length), unread_pct: sig(100 * g[7] / g[6]), chase_pct: sig(100 * g[0] / g[2]), chase_lift: sig(g[0] / g[1]), whiff_pct: sig(100 * g[3] / g[5]), whiff_lift: sig(g[3] / g[4]) }; });
}

function main() {
  const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1'), K = Number(arg('k', '1')), out = arg('json', null), t0 = Date.now();
  const B3 = loadCore();
  H.k = 0; H.cut = 0;
  const s = V.sample(B3, games, 'k1:' + seed);
  H.log = []; H.n = 0; H.matched = 0;
  const base = V.measure(B3, s, null, { keep: true });
  const diff = H.log.filter((r) => r.grp === 9).map((r) => r.d).sort((a, b) => a - b);
  const cuts = [diff[Math.floor(diff.length / 3)], diff[Math.floor(2 * diff.length / 3)]];
  const res = { games, seed, pas: base.n, paPerTeamGame: sig(s.paPerTeamGame), cuts_in: cuts.map(sig), different_pairs: diff.length, pairs: H.log.length, lifts: lifts(H.log, cuts) };
  H.log = null; H.cut = cuts[0];
  const rate = (m, a, b) => 100 * m.counts[a] / m.counts[b];
  res.points = [];
  for (const k of [K / 2, K]) {
    H.k = k; H.n = 0; H.matched = 0;
    const m = V.measure(B3, s, null, { keep: true });
    let sd = 0, mean = 0; const n = m.vals.length; for (let i = 0; i < n; i++) mean += m.vals[i] - base.vals[i]; mean /= n; for (let i = 0; i < n; i++) sd += (m.vals[i] - base.vals[i] - mean) ** 2; sd = Math.sqrt(sd / (n - 1));
    const runs = V.runs(s, base, m), se = sd / Math.sqrt(n) * s.paPerTeamGame;
    res.points.push({ k, matched_share_of_pitches: sig(H.matched / m.counts.pitches), runs_per_team_game: sig(runs), se: sig(se), runs_per_unit: sig(runs / k),
      dK_pts: sig(rate(m, 'K', 'pa') - rate(base, 'K', 'pa')), dBB_pts: sig(rate(m, 'BB', 'pa') - rate(base, 'BB', 'pa')), dChase_pts: sig(rate(m, 'ozsw', 'oz') - rate(base, 'ozsw', 'oz')),
      dWhiff_pts: sig(rate(m, 'whiff', 'sw') - rate(base, 'whiff', 'sw')), dEV: sig(m.counts.ev / m.counts.bip - base.counts.ev / base.counts.bip) });
  }
  H.k = 0;
  res.slope_runs_per_unit = res.points[1].runs_per_team_game / K; // runs a team-game per unit of k: the hitting side gains, so a pitcher's term is the negative
  res.k_per10_at_floor = sig(0.05 / Math.abs(res.slope_runs_per_unit));
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
  console.log(JSON.stringify(res, null, 1));
}
main();
