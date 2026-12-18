// R2.3r1, the engine's side of the errors: seeded seasons played in the sandbox (loadCore; js/ untouched), every
// regular-season game's log read. Pre-registered with mlb.js (same packet), written before any engine number was read:
// - ROE (pa.res 'E') a team-game, by fielder (pa.fl) x batted-ball kind (pa.bb), with chances (every ball in play by the
//   same fielder and kind) so ROE per chance sits beside MLB's spray-inferred table.
// - Errors in total: the engine has only ROE errors (every error puts the batter on), so E = ROE; read here, not assumed.
// - Runs and earned runs from pa.sc (er flag), and the unearned runs split by whether an ROE batter scored, the placed
//   runner scored, or other (the 9.16 reconstruction): MLB's earned share .911-.923 is DESIGN.md's cited figure.
// - Running between pitches: 'sb' / 'cs' / 'adv' events a team-game (the engine has no WP, PB or balk).
// Usage: node tools/lib/audit/r23r1/engine.js [--seeds=1,2,3] [--out=FILE]
'use strict';
const fs = require('fs');
const { loadCore } = require('../../load');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const seeds = arg('seeds', '1,2,3').split(',');
const out = arg('out', __dirname + '/out/engine.json');
const res = { seeds, seasons: [] };
for (const seed of seeds) {
  const B3 = loadCore();
  const L = B3.league.create(seed), S = B3.season.create(L, { user: null });
  const t = { games: 0, pa: 0, roe: 0, bip: 0, roeBy: {}, chBy: {}, runs: 0, er: 0, uer: { roeBatter: 0, placed: 0, other: 0 }, sb: 0, cs: 0, adv: 0, roeBatterRan: 0, placed: 0 };
  const sim = B3.game.sim;
  B3.game.sim = function (o) {
    const g = sim.apply(this, arguments);
    if (o.type !== 'regular') return g;
    t.games++;
    const roeB = new Set(), placedR = new Set();
    let inn = -1, half = -1;
    for (const e of g.log) {
      if (e.i !== inn || e.h !== half) { inn = e.i; half = e.h; roeB.clear(); placedR.clear(); }
      if (e.e === 'placed') { placedR.add(e.r); t.placed++; }
      else if (e.e === 'sb') t.sb++; else if (e.e === 'cs') t.cs++; else if (e.e === 'adv') t.adv++;
      else if (e.e === 'pa') {
        t.pa++;
        if (e.bb) { const k = e.fl + '|' + e.bb; t.chBy[k] = (t.chBy[k] || 0) + 1; t.bip++; }
        if (e.res === 'E') { t.roe++; const k = e.fl + '|' + e.bb; t.roeBy[k] = (t.roeBy[k] || 0) + 1; roeB.add(e.b); }
        for (const s of e.sc) {
          t.runs++; if (s.er) t.er++;
          else if (roeB.has(s.r)) t.uer.roeBatter++; else if (placedR.has(s.r)) t.uer.placed++; else t.uer.other++;
          if (roeB.has(s.r)) t.roeBatterRan++;
        }
      }
    }
    return g;
  };
  B3.season.sim(L, S);
  const tg = 2 * t.games;
  const per = (x) => +(x / tg).toFixed(4);
  const byF = {};
  for (const k of Object.keys(t.chBy).sort()) byF[k] = { ch: t.chBy[k], roe: t.roeBy[k] || 0, per_chance: +((t.roeBy[k] || 0) / t.chBy[k]).toFixed(4) };
  res.seasons.push({ seed, games: t.games, team_games: tg, roe_tg: per(t.roe), e_tg: per(t.roe), roe_per_bip: +(t.roe / t.bip).toFixed(4),
    runs_tg: per(t.runs), earned_share: +(t.er / t.runs).toFixed(4), unearned_tg: { roe_batter: per(t.uer.roeBatter), placed: per(t.uer.placed), other: per(t.uer.other) },
    sb_tg: per(t.sb), cs_tg: per(t.cs), adv_tg: per(t.adv), placed_tg: per(t.placed), by_fielder_kind: byF });
  console.log('seed ' + seed + ': ROE ' + per(t.roe) + ' a team-game, earned share ' + (t.er / t.runs).toFixed(4) + ', R ' + per(t.runs));
}
fs.mkdirSync(require('path').dirname(out), { recursive: true });
fs.writeFileSync(out, JSON.stringify(res, null, 1) + '\n');
