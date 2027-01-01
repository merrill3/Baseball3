// 7b2g4b (731): one f32 row of 31 for every ball our bats sent off (728's 24 columns, then 24 path 25 wild 26 lost 27 the rule's middle 28 its bell's draw 29 the place it aimed at 30 stray branch). Draws nothing.   B3_TWEAK=rec731.js OUT=file LEVERS=.. (in the copy)
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 31;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec731) return; B3.rec731 = 1;
  const fd = fs.openSync(process.env.OUT, 'w'), buf = new Float32Array(W * 8192), games = new WeakMap(); let n = 0, last = null, ng = 0, tap = [0, 0, 0, 0];
  const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }, put = () => { if (last) { buf.set(last, W * n); if (++n === 8192) flush(); last = null; } };
  process.on('exit', () => { put(); flush(); });
  const high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.tap731 = (...a) => { tap = a; };
  B3.see728 = (e) => { put(); if (e.back) return; last = [-1, -1, e.R ? 1 : 0, T.indexOf(e.type), e.mph, e.ins, e.z, e.bat, e.climb, e.ad, e.meets, e.depth, e.lift, e.la, e.ev, e.pull, e.tilt, e.hz, 0, NaN, -1, 0, 0, 0, e.path, e.wild, e.lost, ...tap]; };
  const was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) {
    const t = g.teams[g.half], id = +String(t.lineup[t.spot]).replace(/\D/g, ''), o = was(g, c, st); if (!games.has(g)) games.set(g, ng++);
    if (last && !c.bunt) { last[0] = games.get(g); last[1] = id; last[18] = o.foul ? 1 : 2; if (!o.foul) { last[19] = o.sp * (c.L ? 1 : -1); last[20] = ['1B', '2B', '3B', 'HR'].indexOf(o.code) + 1; } last[21] = high.has(g.park) ? 1 : 0; put(); }
    return o;
  };
};
