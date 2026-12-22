// R2.4m: per pitcher-season-type means from the MLB cache. node units.js OUT.json CACHE [CACHE ...]
// Units of >= 50 pitches with ivb, hb and velocity. KC is pooled into CU (the spin-direction board's CU holds both).
'use strict';
const cache = require('../cache'), fs = require('fs');
const [out, ...dirs] = process.argv.slice(2);
const G = new Map();
(async () => {
  for (const dir of dirs) {
    await cache.each(dir, (r) => {
      if (r.ivb === null || r.hb === null || r.release_speed === null || !r.pitch_type) return;
      const t = r.pitch_type === 'KC' ? 'CU' : r.pitch_type, y = r.game_date.slice(0, 4), k = y + '|' + r.pitcher + '|' + t;
      let g = G.get(k);
      if (!g) G.set(k, g = { n: 0, ivb: 0, hb: 0, v: 0, aa: 0, naa: 0, vaa: 0, nvaa: 0, sw: 0, wh: 0 });
      g.n++; g.ivb += r.ivb; g.hb += r.hb; g.v += r.release_speed; // the cache's hb is already arm side + for both hands
      if (r.arm_angle !== null) { g.aa += r.arm_angle; g.naa++; }
      if (r.vaa !== null) { g.vaa += r.vaa; g.nvaa++; }
      if (r.swing) { g.sw++; g.wh += r.whiff; }
    }, { cols: ['game_date', 'pitcher', 'pitch_type', 'ivb', 'hb', 'release_speed', 'arm_angle', 'vaa', 'swing', 'whiff'] });
  }
  const o = {};
  for (const [k, g] of G) {
    if (g.n < 50) continue;
    o[k] = { n: g.n, ivb: g.ivb / g.n, hb: g.hb / g.n, v: g.v / g.n, aa: g.naa ? g.aa / g.naa : null, vaa: g.nvaa ? g.vaa / g.nvaa : null, sw: g.sw, wh: g.wh };
  }
  fs.writeFileSync(out, JSON.stringify(o));
  console.log(Object.keys(o).length + ' units');
})();
