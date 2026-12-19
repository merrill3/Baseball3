// R2.3j3b3 report part (read, not gated): BABIP ((H - HR) / (AB - K - HR + SF)) on caches.  node babip.js LABEL=DIR,DIR ...
'use strict';
const cache = require('../cache');
(async () => {
  for (const a of process.argv.slice(2)) {
    const [label, ds] = a.split('='); let h = 0, hr = 0, ab = 0, k = 0, sf = 0;
    for (const d of ds.split(',')) await cache.each(d, (r) => {
      const e = r.events; if (!e) return;
      if (/^(walk|intent_walk|hit_by_pitch|catcher_interf|sac_bunt|sac_bunt_double_play|truncated_pa)$/.test(e)) return;
      if (/^sac_fly/.test(e)) { sf++; return; }
      ab++; if (/^(single|double|triple|home_run)$/.test(e)) h++; if (e === 'home_run') hr++; if (/^strikeout/.test(e)) k++;
    }, { cols: ['events'] });
    console.log(label.padEnd(14) + ' BABIP ' + ((h - hr) / (ab - k - hr + sf)).toFixed(3));
  }
})();
