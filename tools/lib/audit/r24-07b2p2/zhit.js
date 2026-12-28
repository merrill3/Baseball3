// 7b2p2 (555): the hitters' hidden draws for d1's leagues and for the fixed deal, for launch55.py.   node zhit.js SEED .. > z.json
const { loadCore } = require('../../load.js'), B3 = loadCore(), o = {}; B3.tune.RATE.deal = true;
for (const s of ['fixed', ...process.argv.slice(2)]) { const deal = s === 'fixed' ? undefined : B3.players.dealOf(s), m = o[s] = {}; for (let i = 1; i <= 1400; i++) { const p = { id: 'p' + i }; if (deal) p.deal = deal; const t = B3.ratings.timingOf(p); m[i] = [B3.ratings.idZ(p, 'loft'), B3.ratings.idZ(p, 'highLow'), t.l, t.c, B3.ratings.idZ(p, 'steady')].map((x) => +x.toFixed(4)); } }
console.log(JSON.stringify(o));
