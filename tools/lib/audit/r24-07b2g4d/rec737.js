// 7b2g4d (737): OUT.f32, a row of 41 for every ball our bats touched: route (1 glanced 2 backward 3 beaten down 4 uncaught foul 5 dropped foul fly 6 fair 7 foul fly caught), game, hitter, high park, innings so far; then see737.sh's 35. OUT.json: the counts by the game's own log. Draws nothing.   B3_TWEAK=rec737.js OUT=file LEVERS=.. (in the copy)
const fs = require('fs'), W = 41;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec737) return; B3.rec737 = 1;
  const fd = fs.openSync(process.env.OUT + '.f32', 'w'), buf = new Float32Array(W * 8192), games = new WeakMap(), C = { games: 0, pitches: 0, swings: 0, r: {}, bunt: {}, tip: 0, half: 0, routes: {}, types: {} }; let n = 0, last = null, ng = 0;
  const id = (g) => { if (!games.has(g)) { games.set(g, ng++); C.games++; } return games.get(g); };
  const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; };
  process.on('exit', () => { flush(); fs.writeFileSync(process.env.OUT + '.json', JSON.stringify(C)); });
  const high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.see737 = (route, a) => { last = [route, 0, 0, 0, 0, 0, ...a]; };
  const was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (last && !c.bunt) { last[0] = o.foul ? (o.err ? 5 : 4) : Math.abs(o.sp) > 45 ? 7 : 6; last[5] = o.foul ? NaN : o.sp * (c.L ? 1 : -1); } return o; };
  B3.log737 = (g, ev, a) => { const k = id(g); C.pitches++; if (!g.halfPitches || g.halfPitches === 1) C.half++;
    if (a.swing) { C.swings++; C.r[ev.r] = (C.r[ev.r] || 0) + 1; } else if (a.bunt || 'FXS'.includes(ev.r)) C.bunt[ev.r] = (C.bunt[ev.r] || 0) + 1;
    if (last) { const r = last[0]; C.routes[r] = (C.routes[r] || 0) + 1; if ((ev.r === 'F') !== (r < 6)) C.tip++; last[1] = k; last[2] = +String(ev.b).replace(/\D/g, ''); last[3] = high.has(g.park) ? 1 : 0; last[4] = g.inning; buf.set(last, W * n); if (++n === 8192) flush(); last = null; } };
};
