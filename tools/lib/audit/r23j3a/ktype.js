// R2.3j3a: K % (strikeouts a plate appearance) and, by pitch type, whiffs a swing and the share of strikeouts ended on it.
// node ktype.js CACHE. Measuring only (Claude's default: MLB's types folded as r23j1/perpitch.js; bunts counted as swings, as the cache).
'use strict';
const cache = require('../cache');
const FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS', ST: 'SL' };
(async () => {
  const S = {}; let pa = 0, k = 0;
  await cache.each(process.argv[2], (r) => {
    const t = FOLD[r.pitch_type] || r.pitch_type; const s = S[t] = S[t] || { sw: 0, wh: 0, k: 0, n: 0 };
    s.n++; if (r.swing) { s.sw++; if (r.whiff) s.wh++; }
    if (r.events) { pa++; if (r.events === 'strikeout' || r.events === 'strikeout_double_play') { k++; s.k++; } }
  }, { cols: ['pitch_type', 'swing', 'whiff', 'events'] });
  console.log('K % ' + (100 * k / pa).toFixed(1) + ' (' + pa + ' PA)');
  for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) if (S[t]) console.log('  ' + t + ': whiffs a swing ' + (100 * S[t].wh / S[t].sw).toFixed(1) + ' %, pitches ' + (100 * S[t].n / Object.values(S).reduce((a, x) => a + x.n, 0)).toFixed(1) + ' %, K ended on it ' + (100 * S[t].k / k).toFixed(1) + ' %');
})();
