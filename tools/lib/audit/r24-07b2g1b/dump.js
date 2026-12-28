// 7b2g1b: our hitters as the engine has them, each with how often he swung, and samples of what a pitch carries beyond MLB's files (move, shape, dvaa) by type, for bench.js.   OUT=file.json LEVERS=.. B3_TWEAK=dump.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.dmp) return; B3.dmp = 1; const H = {}, S = {}, res = B3.pitch.resolve; let n = 0;
  B3.pitch.resolve = function (g, p, s) { if (s.swing) { const w = B3.pitch.who(g), t = g.teams[g.half], id = t.lineup[t.spot]; (H[id] = H[id] || { n: 0, bat: w.b.bat }).n++; if (n++ % 23 === 0) (S[p.type] = S[p.type] || []).push([p.move, p.shape || 0, p.dvaa, w.p.pit.soft, w.seen]); } return res(g, p, s); };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, JSON.stringify({ hit: Object.values(H), pit: S, soft: B3.tune.PIT.soft })));
};
