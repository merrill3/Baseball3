// R2.4c1 "read and report (not gated)": (1) grounders (LA < 10) and fly balls (25 <= LA < 50) by exit speed (5 mph) x direction
// (pull / center / opposite at 15 deg; MLB's hc angle, the engine's fielded angle), % of that type's balls in the speed bin;
// (2) home runs by launch angle (5 deg) x exit speed (5 mph) cell: HR % of the cell's balls in play and HR a team-game.
//   node cells.js OUTFILE CACHE...   (MLB's cache v2, or engine caches with run.js's fielded-*.tsv)
'use strict';
const fs = require('fs'), path = require('path');
const cache = require('../cache');
const fin = Number.isFinite;
const [outFile, ...dirs] = process.argv.slice(2);
(async () => {
  const o = { games: 0, dir: {}, hr: {} };
  for (const dir of dirs) {
    const man = cache.manifest(dir), engine = man.source === 'engine';
    const FA = new Map();
    if (engine) for (const f of fs.readdirSync(dir).filter((x) => /^fielded-\d+\.tsv$/.test(x))) for (const l of fs.readFileSync(path.join(dir, f), 'utf8').split('\n').slice(1)) { if (!l) continue; const [a, b, c, d] = l.split('\t'); FA.set(a + '|' + b + '|' + c, d === '' ? null : +d); }
    const games = new Set();
    await cache.each(dir, (r) => {
      games.add(r.game_pk);
      if (r.type !== 'X' || r.bunt || /bunt/.test(r.events || '') || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
      const la = r.launch_angle, ev = r.launch_speed;
      const hb = Math.max(0, Math.min(23, Math.floor((la + 10) / 5))) * 5 - 10, eb = Math.max(40, Math.min(115, Math.floor(ev / 5) * 5));
      const k = hb + '|' + eb, c = o.hr[k] = o.hr[k] || [0, 0]; c[0]++; if (r.events === 'home_run') c[1]++;
      let a = engine ? FA.get(r.game_pk + '|' + r.at_bat_number + '|' + r.pitch_number) : (fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : null);
      if (a === null || a === undefined || Math.abs(a) > 45) return;
      const p = r.stand === 'L' ? a : -a, d = p > 15 ? 0 : p < -15 ? 2 : 1;
      const t = la < 10 ? 'GB' : la >= 25 && la < 50 ? 'FB' : null; if (!t) return;
      const kk = t + '|' + Math.max(50, Math.min(110, Math.floor(ev / 5) * 5)), z = o.dir[kk] = o.dir[kk] || [0, 0, 0]; z[d]++;
    }, { cols: ['game_pk', 'at_bat_number', 'pitch_number', 'type', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y'] });
    o.games += games.size;
  }
  fs.writeFileSync(outFile, JSON.stringify(o) + '\n');
  console.log('done', outFile, o.games);
})();
