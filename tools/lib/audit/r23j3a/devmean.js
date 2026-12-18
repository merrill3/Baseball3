// R2.3j3a round 2: the league's mean throw deviation by type (PITCH.devMean): the scatter draw's size (inches) over every pitch of
// one engine season (seed 1). devRead is set to 1e-12 only so the pitch carries its dev (the read moves by under 1e-11).
// node devmean.js OUT_JSON. Measuring only.
'use strict';
const fs = require('fs');
const engine = require('../engine');
const S = {};
const hook = (B3) => {
  B3.tune.PITCH.devRead = 1e-12;
  const th = B3.pitch.throw;
  B3.pitch.throw = function () { const p = th.apply(this, arguments); if (p.dev !== undefined) { const s = S[p.type] = S[p.type] || [0, 0]; s[0] += p.dev; s[1]++; } return p; };
  return null;
};
engine.exportSeasons({ seasons: 1, seed: '1', out: '/tmp/claude-0/s/992544798209/scratchpad/ec/devmean', hook });
const M = {}; for (const t in S) M[t] = Math.round(S[t][0] / S[t][1] * 1000) / 1000;
console.log(JSON.stringify(M), JSON.stringify(Object.fromEntries(Object.entries(S).map(([t, s]) => [t, s[1]]))));
fs.writeFileSync(process.argv[2], JSON.stringify(M) + '\n');
