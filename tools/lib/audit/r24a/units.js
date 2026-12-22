// R2.4a, MLB's units (fork.md section 2): per pitcher-season-type sums from the caches, foul tips counted apart.
// node units.js OUT.json CACHE [CACHE ...]   (50+ pitches kept; KC pooled into CU; ST kept as its own type)
'use strict';
const cache = require('../cache'), fs = require('fs');
const [out, ...dirs] = process.argv.slice(2), G = new Map();
(async () => {
  for (const dir of dirs) {
    await cache.each(dir, (r) => {
      if (r.ivb === null || r.hb === null || r.release_speed === null || !r.pitch_type) return;
      const t = r.pitch_type === 'KC' ? 'CU' : r.pitch_type, k = r.game_date.slice(0, 4) + '|' + r.pitcher + '|' + t;
      let g = G.get(k);
      if (!g) G.set(k, g = { n: 0, ivb: 0, hb: 0, v: 0, aa: 0, naa: 0, vaa: 0, nvaa: 0, sw: 0, wh: 0, tip: 0 });
      g.n++; g.ivb += r.ivb; g.hb += r.hb; g.v += r.release_speed; // hb is already arm side + for both hands
      if (r.arm_angle !== null) { g.aa += r.arm_angle; g.naa++; }
      if (r.vaa !== null) { g.vaa += r.vaa; g.nvaa++; }
      if (r.swing) { g.sw++; if (r.whiff) { if (/^foul_tip/.test(r.description)) g.tip++; else g.wh++; } }
    }, { cols: ['game_date', 'pitcher', 'pitch_type', 'ivb', 'hb', 'release_speed', 'arm_angle', 'vaa', 'swing', 'whiff', 'description'] });
  }
  const rows = [];
  for (const [k, g] of G) {
    if (g.n < 50) continue;
    const [y, id, t] = k.split('|');
    rows.push({ y: +y, id, t, n: g.n, ivb: g.ivb / g.n, hb: g.hb / g.n, v: g.v / g.n, aa: g.naa ? g.aa / g.naa : null, vaa: g.nvaa ? g.vaa / g.nvaa : null, sw: g.sw, wh: g.wh, tip: g.tip });
  }
  fs.writeFileSync(out, JSON.stringify(rows));
  const s = rows.reduce((a, r) => [a[0] + r.sw, a[1] + r.wh, a[2] + r.tip], [0, 0, 0]);
  console.log(rows.length + ' units; tips ' + (100 * s[2] / s[0]).toFixed(2) + ' % of swings, other whiffs ' + (100 * s[1] / s[0]).toFixed(2));
})();
