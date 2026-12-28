// 7b2g1g part 4: do our left-handers throw slower? Generated leagues: the fastball's mph by hand and job, and what the engine's own pit.velo says.   node hands.js [seeds]
const B3 = require('../../load').loadCore(), n = +process.argv[2] || 6, o = {}; const ms = (x) => { const m = x.reduce((a, b) => a + b, 0) / x.length; return [m, Math.sqrt(x.reduce((a, b) => a + (b - m) ** 2, 0) / x.length)]; };
for (let s = 1; s <= n; s++) { const rng = B3.rng.create('league:' + s), ctx = B3.players.context(); for (let i = 0; i < 30; i++) { const q = B3.players.squad(rng, ctx); for (const k of ['starters', 'relievers']) for (const p of q[k]) { (o[k + ' ' + p.throws] = o[k + ' ' + p.throws] || []).push(p); } } }
module.exports = o; if (require.main === module) for (const k in o) { const v = ms(o[k].map((p) => p.ratings.velocity)); console.log(k, o[k].length, 'Velocity mean', v[0].toFixed(2), 'sd', v[1].toFixed(2)); }

if (require.main === module) for (const h of ['L', 'R']) { const v = ms([].concat(...['starters', 'relievers'].map((k) => o[k + ' ' + h])).map((p) => B3.ratings.inputs(p).pit.velo)); console.log('fastball mph,', h, v[0].toFixed(2), 'sd', v[1].toFixed(2)); }
