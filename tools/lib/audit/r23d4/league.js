'use strict';
// R2.3d4: an engine cache's league line: runs and HR a team-game, mean launch angle of balls in play (no bunts). node league.js ECACHE
const cache = require('../cache');
(async () => {
  const dir = process.argv[2]; const G = new Set(); let runs = 0, hr = 0, la = 0, n = 0;
  await cache.each(dir, (r) => {
    G.add(r.game_pk); if (r.post_bat_score !== null && r.bat_score !== null) runs += r.post_bat_score - r.bat_score;
    if (r.events === 'home_run') hr++;
    if (r.inplay && !r.bunt && r.launch_angle !== null) { la += r.launch_angle; n++; }
  }, { cols: ['game_pk', 'bat_score', 'post_bat_score', 'events', 'inplay', 'bunt', 'launch_angle'] });
  const tg = 2 * G.size;
  console.log('team-games ' + tg + '; runs ' + (runs / tg).toFixed(3) + ', HR ' + (hr / tg).toFixed(3) + ' a team-game; mean LA ' + (la / n).toFixed(2) + ' (' + n + ' balls in play)');
})();
