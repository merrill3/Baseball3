'use strict';
// R2.3k2b (state.md 330): Game Calling on the engine.
//   node callsd.js [--seed=1] [--levels=26,50,74] [--json=FILE]   the catchers' choice-excess spread on a season of league seed S.
//       Every catcher's Game Calling is set to each level in turn (the same league and the same games: one child process a level),
//       and the league's choice excess is read at each: the matched share of second+ pitches (a different type, early path within
//       5.213 in at 30 ft, k1's cut) less that of the same pitches after a random earlier pitch of the same pitcher (shuffled, R2.3k1's
//       way). Its slope per Game Calling z (12.2 points) times the SD of the league's own catchers' z (their stored ratings) is the
//       catchers' choice-excess SD, against MLB's 0.80 points (k1, pitcher-adjusted true SD). Claude's defaults (C).
//   node callsd.js league [--seed=1]   B3.pitch.arsenalMatch over the league's pitchers (its starters and relievers): the mean is
//       PITCH.callLeague, measured once on league seed 1.
// A B3_TWEAK in the environment applies first (tools/lib/load), so a probe's settings reach every child.
const fs = require('fs'), path = require('path'), cp = require('child_process');
const { loadCore } = require('../../load');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);
const CUT = 5.213, SD = 12.2;
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
const sdv = (a) => { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };

function catchers(L) { const out = []; for (const t of L.teams) for (const k of Object.keys(t.org)) for (const p of t.org[k]) if (p.pos === 'C' && p.ratings && p.ratings.gameCalling !== undefined) out.push(p); return out; }

function one(seed, level) {
  const B3 = loadCore(), L = B3.league.create(seed), rows = new Map();
  if (level !== null) for (const p of catchers(L)) p.ratings.gameCalling = level;
  const throw0 = B3.pitch.throw;
  B3.pitch.throw = function (g, a) {
    const out = throw0(g, a), pid = (1 - g.half) + ':' + g.teams[1 - g.half].pitcher;
    let r = rows.get(pid); if (!r) { r = []; rows.set(pid, r); }
    r.push([a.type, out.ep[0], out.ep[1], out.tun ? (out.tun.same ? -2 : out.tun.d) : -1]);
    return out;
  };
  const S = B3.season.create(L, {}); B3.season.sim(L, S);
  // The excess (R2.3k2's, a fixed shuffle stream so the levels share it).
  const rng = B3.rng.create('k2b-callsd:' + seed); let n = 0, obs = 0, sh = 0;
  for (const R of rows.values()) {
    const prevs = []; for (let i = 1; i < R.length; i++) if (R[i][3] !== -1) prevs.push(R[i - 1]);
    for (let i = 1; i < R.length; i++) {
      const r = R[i]; if (r[3] === -1) continue;
      n++; if (r[3] >= 0 && r[3] <= CUT) obs++;
      const p = prevs[Math.floor(rng.next() * prevs.length)];
      if (p[0] !== r[0] && 12 * Math.hypot(r[1] - p[1], r[2] - p[2]) <= CUT) sh++;
    }
  }
  return { level, n, matched_pct: 100 * obs / n, shuffled_pct: 100 * sh / n, excess_pts: 100 * (obs - sh) / n };
}

function main() {
  const seed = arg('seed', '1'), t0 = Date.now();
  if (process.argv.includes('--one')) { process.stdout.write(JSON.stringify(one(seed, Number(arg('level', '50'))))); return; }
  if (process.argv[2] === 'league') {
    const B3 = loadCore(), L = B3.league.create(seed), v = [];
    for (const t of L.teams) for (const p of t.org.starters.concat(t.org.relievers)) { const inp = B3.ratings.inputs(p); inp.throws = p.throws || 'R'; v.push(B3.pitch.arsenalMatch(inp, p.pitches)); }
    v.sort((a, b) => a - b);
    const res = { seed, pitchers: v.length, mean: sig(mean(v)), median: sig(v[v.length >> 1]), sd: sig(sdv(v)), p10: sig(v[Math.floor(0.1 * v.length)]), p90: sig(v[Math.floor(0.9 * v.length)]) };
    console.log(JSON.stringify(res));
    if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
    return;
  }
  const levels = arg('levels', '26,50,74').split(',').map(Number);
  const B3 = loadCore(), z = catchers(B3.league.create(seed)).map((p) => (p.ratings.gameCalling - 50) / SD), sdZ = sdv(z);
  const outs = levels.map((v) => JSON.parse(cp.execFileSync(process.execPath, [__filename, '--one', '--seed=' + seed, '--level=' + v], { env: process.env, maxBuffer: 1 << 24 }).toString()));
  const xs = levels.map((v) => (v - 50) / SD), ys = outs.map((o) => o.excess_pts), mx = mean(xs), my = mean(ys);
  const slope = xs.reduce((a, x, i) => a + (x - mx) * (ys[i] - my), 0) / xs.reduce((a, x) => a + (x - mx) ** 2, 0);
  const res = { seed, levels: outs.map((o) => Object.fromEntries(Object.entries(o).map(([k, x]) => [k, sig(x)]))), slope_pts_per_z: sig(slope), catchers: z.length, sdZ: sig(sdZ), sd: sig(slope * sdZ),
    knobs: { callW: B3.tune.PITCH.callW, callLeague: B3.tune.PITCH.callLeague, tunnelHit: B3.tune.PITCH.tunnelHit, tunnelMiss: B3.tune.PITCH.tunnelMiss, tunnelNorm: B3.tune.PITCH.tunnelNorm }, runtime_s: Math.round((Date.now() - t0) / 1000) };
  console.log(JSON.stringify(res));
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
}
main();
