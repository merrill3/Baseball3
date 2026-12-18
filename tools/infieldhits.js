// Infield hits per team-game, the engine's season against MLB's (R2.3f2; docs/overhaul/phase2-r23.md section 2, state.md 212).
// It checks nothing and changes no file under js/.
// Usage: node tools/infieldhits.js --cache=V2        MLB 2024-2026 from audit-cache-v2: singles whose Statcast hit point (hc_x,
//                                                     hc_y) lies within 150 ft of home (2.5 ft a unit; Claude's default, R2.3f1's
//                                                     cut: the cache has no hit_location), every park, bunts in
//        node tools/infieldhits.js --seed=S         one seasontest league season (B3.league.create(S), B3.season.sim): singles
//                                                     fielded by the pitcher, the catcher or an infielder (the log's fielder)
//        [--lever=name:f[+name:f]]                  with --seed: tools/infield.js's tune levers (R2.3f3: onRunFree, pXfer) applied
'use strict';
const { loadCore } = require('./lib/load');
const cache = require('./lib/audit/cache');
const INF = ['P', 'C', '1B', '2B', '3B', 'SS'];

async function mlb(dir) {
  const by = {};
  await cache.each(dir, (r) => {
    const y = String(r.game_date).slice(0, 4);
    const Y = by[y] || (by[y] = { games: new Set(), s1: 0, ifh: 0 });
    Y.games.add(r.game_date + ':' + r.home_team);
    if (r.events !== 'single' || r.hc_x === null) return;
    Y.s1++;
    if (Math.hypot(r.hc_x - 125.42, 198.27 - r.hc_y) * 2.5 < 150) Y.ifh++;
  }, { years: [2024, 2025, 2026], cols: ['game_date', 'home_team', 'events', 'hc_x', 'hc_y'] });
  for (const y of Object.keys(by).sort()) {
    const Y = by[y], tg = Y.games.size * 2;
    console.log('MLB ' + y + ': ' + Y.games.size + ' games; singles ' + (Y.s1 / tg).toFixed(3) + ' a team-game, infield hits ' +
      (Y.ifh / tg).toFixed(3) + ' (' + (100 * Y.ifh / Y.s1).toFixed(1) + '% of singles)');
  }
}

function season(seed, lever) {
  const B3 = loadCore();
  if (lever) for (const x of lever.split('+')) require('./infield').LEVERS[x.split(':')[0]].tune(B3, +x.split(':')[1]);
  const c = { games: 0, s1: 0, ifh: 0 };
  const sim = B3.game.sim;
  B3.game.sim = function () {
    const g = sim.apply(this, arguments);
    c.games++;
    for (const e of g.log) if (e.e === 'pa' && e.res === '1B') { c.s1++; if (INF.indexOf(e.fl) >= 0) c.ifh++; }
    return g;
  };
  const L = B3.league.create(seed), S = B3.season.create(L, {});
  B3.season.sim(L, S);
  const tg = c.games * 2;
  console.log('Engine, league seed ' + seed + (lever ? ' (' + lever + ')' : '') + ': ' + c.games + ' games; singles ' + (c.s1 / tg).toFixed(3) + ' a team-game, infield hits ' +
    (c.ifh / tg).toFixed(3) + ' (' + (100 * c.ifh / c.s1).toFixed(1) + '% of singles)');
}

const opt = (k) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : null; };
if (opt('cache')) mlb(opt('cache'));
else if (opt('seed')) season(opt('seed'), opt('lever'));
else { console.log('usage: node tools/infieldhits.js --cache=V2 | --seed=S'); process.exit(2); }
