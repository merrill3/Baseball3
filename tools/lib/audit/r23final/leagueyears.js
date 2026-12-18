'use strict';
// R2.3's final review, the stopping rule: the league line per MLB season from cache v2 (PA-ending events), and the same from an
// engine cache per season, so a gap can be read against MLB's own 2024-26 spread. node leagueyears.js CACHE [CACHE...]
const cache = require('../cache');
(async () => {
  for (const dir of process.argv.slice(2)) {
    const Y = {};
    await cache.each(dir, (r) => {
      if (!r.events || r.events === 'truncated_pa') return;
      const y = String(r.game_date).slice(0, 4), t = Y[y] || (Y[y] = { g: new Set(), PA: 0, AB: 0, H: 0, HR: 0, K: 0, BB: 0, HBP: 0, SF: 0, TB: 0, IBB: 0 });
      const e = r.events; t.g.add(r.game_pk); t.PA++;
      if (/^strikeout/.test(e)) t.K++;
      if (e === 'walk') t.BB++; if (e === 'intent_walk') { t.BB++; t.IBB++; } if (e === 'hit_by_pitch') t.HBP++;
      if (/^sac_fly/.test(e)) t.SF++;
      const tb = { single: 1, double: 2, triple: 3, home_run: 4 }[e] || 0; if (tb) t.H++; t.TB += tb; if (e === 'home_run') t.HR++;
      if (!/walk|hit_by_pitch|sac_|catcher_interf/.test(e)) t.AB++;
    }, { cols: ['game_pk', 'game_date', 'events'] });
    console.log(dir);
    for (const y of Object.keys(Y).sort()) {
      const t = Y[y], tg = t.g.size * 2;
      console.log('  ' + y + ': AVG ' + (t.H / t.AB).toFixed(3) + ', OBP ' + ((t.H + t.BB + t.HBP) / (t.AB + t.BB + t.HBP + t.SF)).toFixed(3) + ', SLG ' + (t.TB / t.AB).toFixed(3) +
        ', K% ' + (100 * t.K / t.PA).toFixed(2) + ', BB% ' + (100 * t.BB / t.PA).toFixed(2) + ' (unintentional ' + (100 * (t.BB - t.IBB) / t.PA).toFixed(2) + '), HR a team-game ' + (t.HR / tg).toFixed(3) + ', PA a team-game ' + (t.PA / tg).toFixed(2));
    }
  }
})();
