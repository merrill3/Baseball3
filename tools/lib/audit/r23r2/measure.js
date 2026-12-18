// R2.3r2, the errors measured on seeded seasons (phase2-r23.md 6.3 item 1g; state.md 300). Plays the regular season of each
// seed in the sandbox (loadCore, the same league and season seasontest.js plays) and reads every game's log:
// - ROE: pa.res 'E' (the batter reaches on the error);
// - advance-only errors: pa.err (R2.3r2: a hit or a ground-ball out that keeps its code, runners one base more), split by
//   where (a hit, or the relay on a force play);
// - total errors = ROE + advance-only, and errors by the charged fielder's position (the ROE's pa.fl, the err's pos);
// - runs, earned runs (pa.sc[].er), the earned share and unearned runs a team-game.
// Usage: node tools/lib/audit/r23r2/measure.js [--seeds=1,2,3] [--out=FILE]   (B3_TWEAK applies, as in every tool)
'use strict';
const fs = require('fs');
const { loadCore } = require('../../load');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const seeds = arg('seeds', '1,2,3').split(',');
const out = arg('out', null);
const HIT = { '1B': 1, '2B': 1, '3B': 1, HR: 1 };
const res = { seeds: seeds, tweak: process.env.B3_TWEAK || null, seasons: [] };
for (const seed of seeds) {
  const B3 = loadCore();
  const L = B3.league.create(seed), S = B3.season.create(L, { user: null });
  const t = { games: 0, roe: 0, advHit: 0, advRelay: 0, runs: 0, er: 0, byPos: {}, advRuns: 0, rbi: 0 };
  const sim = B3.game.sim;
  B3.game.sim = function (o) {
    const g = sim.apply(this, arguments);
    if (o.type !== 'regular') return g;
    t.games++;
    for (const e of g.log) {
      if (e.e !== 'pa') continue;
      if (e.res === 'E') { t.roe++; t.byPos[e.fl] = (t.byPos[e.fl] || 0) + 1; }
      if (e.err) {
        if (HIT[e.res]) t.advHit++; else t.advRelay++;
        t.byPos[e.err.pos] = (t.byPos[e.err.pos] || 0) + 1;
      }
      for (const s of e.sc) { t.runs++; if (s.er) t.er++; }
      t.rbi += e.rbi;
    }
    return g;
  };
  B3.season.sim(L, S);
  const tg = 2 * t.games;
  const per = (x) => +(x / tg).toFixed(4);
  const adv = t.advHit + t.advRelay;
  const byPos = {};
  for (const k of Object.keys(t.byPos).sort()) byPos[k] = per(t.byPos[k]);
  const r = { seed: seed, games: t.games, team_games: tg, roe_tg: per(t.roe), adv_tg: per(adv), adv_hit_tg: per(t.advHit),
    adv_relay_tg: per(t.advRelay), errors_tg: per(t.roe + adv), runs_tg: per(t.runs), earned_share: +(t.er / t.runs).toFixed(4),
    unearned_tg: per(t.runs - t.er), rbi_tg: per(t.rbi), errors_by_pos_tg: byPos };
  res.seasons.push(r);
  console.log('seed ' + seed + ': ROE ' + r.roe_tg + ', advance-only ' + r.adv_tg + ' (hits ' + r.adv_hit_tg + ', relays ' + r.adv_relay_tg +
    '), errors ' + r.errors_tg + ', runs ' + r.runs_tg + ', earned share ' + r.earned_share + ', unearned ' + r.unearned_tg + ' a team-game');
}
if (out) {
  fs.mkdirSync(require('path').dirname(out), { recursive: true });
  fs.writeFileSync(out, JSON.stringify(res, null, 1) + '\n');
}
