'use strict';
// R2.3d4: fly balls (LA 25-50) by direction (pulled < -15 deg for a righty, center within 15, opposite > 15): share, mean EV,
// share 95+ mph and HR share; HR share for 95+ mph flies only. node flydir.js CACHE
const cache = require('../cache');
(async () => {
  const dir = process.argv[2]; const has = cache.manifest(dir).columns.some((c) => c.name === 'spray');
  const S = { pull: [], center: [], oppo: [] };
  await cache.each(dir, (r) => {
    if (!r.inplay || r.bunt || r.launch_angle === null || r.launch_speed === null || r.launch_angle < 25 || r.launch_angle > 50) return;
    const sp = r.hc_x !== null && r.hc_y !== null ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has && r.spray !== null ? r.spray : null;
    if (sp === null) return; const p = r.stand === 'L' ? sp : -sp; // degrees toward the pull side
    S[p > 15 ? 'pull' : p < -15 ? 'oppo' : 'center'].push([r.launch_speed, r.events === 'home_run' ? 1 : 0]);
  }, { cols: ['inplay', 'bunt', 'launch_angle', 'launch_speed', 'hc_x', 'hc_y', 'stand', 'events'].concat(has ? ['spray'] : []) });
  const N = S.pull.length + S.center.length + S.oppo.length;
  for (const k in S) {
    const a = S[k], h = a.filter((x) => x[0] >= 95);
    console.log(k.padEnd(7) + (100 * a.length / N).toFixed(1).padStart(5) + ' % of flies; EV ' + (a.reduce((s, x) => s + x[0], 0) / a.length).toFixed(1) + ', 95+ ' + (100 * h.length / a.length).toFixed(1) + ' %, HR ' + (100 * a.reduce((s, x) => s + x[1], 0) / a.length).toFixed(1) + ' %; HR on 95+ ' + (100 * h.reduce((s, x) => s + x[1], 0) / h.length).toFixed(1) + ' %');
  }
})();
