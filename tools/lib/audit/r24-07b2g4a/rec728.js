// 7b2g4a (728): rec48's recorders (where each grounder was had) and OUT.bat, one f32 row of 24 for every ball our bats touched and sent off (since the second play also those glanced back, 23). Draws nothing.   B3_TWEAK=rec728.js OUT=file.f32 LEVERS=.. (in the copy)
// 0 game 1 hitter 2 R 3 type 4 mph 5 inside 6 z 7 bat mph 8 climb 9 ad 10 meets 11 depth 12 launch the climb didn't give 13 la 14 ev 15 pull off the bat 16 the code's tilt by height 17 hitter's bat speed 18 result: 0 foul behind, 1 foul, 2 fair 19 pull where fielded 20 code 21 high park 22 bunt 23 glanced back
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 24;
module.exports = function (B3) {
  require('../r24-07b2f48/rec48.js')(B3); if (!process.env.OUT || B3.rec728) return; B3.rec728 = 1;
  const fd = fs.openSync(process.env.OUT + '.bat', 'w'), buf = new Float32Array(W * 8192), games = new WeakMap(); let n = 0, last = null, ng = 0, curr = null;
  const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }, put = () => { if (last) { buf.set(last, W * n); if (++n === 8192) flush(); last = null; } };
  process.on('exit', () => { put(); flush(); });
  const high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.see728 = (e) => { put(); last = [-1, -1, e.R ? 1 : 0, T.indexOf(e.type), e.mph, e.ins, e.z, e.bat, e.climb, e.ad, e.meets, e.depth, e.lift, e.la, e.ev, e.pull, e.tilt, e.hz, 0, NaN, -1, 0, 0, e.back || 0]; };
  const was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) {
    const t = g.teams[g.half], id = +String(t.lineup[t.spot]).replace(/\D/g, ''), o = was(g, c, st); if (!games.has(g)) games.set(g, ng++);
    if (last && !c.bunt) { last[0] = games.get(g); last[1] = id; last[18] = o.foul ? 1 : 2; if (!o.foul) { last[19] = o.sp * (c.L ? 1 : -1); last[20] = ['1B', '2B', '3B', 'HR'].indexOf(o.code) + 1; } last[21] = high.has(g.park) ? 1 : 0; put(); }
    return o;
  };
};
