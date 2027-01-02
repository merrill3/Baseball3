// 7b2g4g (752): 737's recorder (OUT.f32, its rows of 41 for touched balls, unchanged) and beside it OUT.sw.f32, 46 a row for EVERY swing: the 41 (route 0: missed), balls, strikes before the pitch, missed by timing alone, the push, the touched row's number. Draws nothing.   B3_TWEAK=rec752.js OUT=file LEVERS=.. (in the copy)
const fs = require('fs'), W = 41, V = 46;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec752) return; B3.rec752 = 1;
  const fd = fs.openSync(process.env.OUT + '.f32', 'w'), fs2 = fs.openSync(process.env.OUT + '.sw.f32', 'w'), buf = new Float32Array(W * 8192), sb = new Float32Array(V * 8192), games = new WeakMap(), C = { games: 0, pitches: 0, swings: 0, r: {}, bunt: {}, tip: 0, half: 0, routes: {}, unmatched: 0 }; let n = 0, m = 0, last = null, late = 0, ng = 0, nt = 0;
  const id = (g) => { if (!games.has(g)) { games.set(g, ng++); C.games++; } return games.get(g); };
  const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }, flush2 = () => { fs.writeSync(fs2, Buffer.from(sb.buffer, 0, m * V * 4)); m = 0; };
  process.on('exit', () => { flush(); flush2(); fs.writeFileSync(process.env.OUT + '.json', JSON.stringify(C)); });
  const high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.see737 = (route, a) => { last = [route, 0, 0, 0, 0, 0, ...a]; late = 0; };
  B3.miss752 = (a, t) => { last = [0, 0, 0, 0, 0, NaN, ...a]; late = t; };
  const was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (last && last[0] && !c.bunt) { last[0] = o.foul ? (o.err ? 5 : 4) : Math.abs(o.sp) > 45 ? 7 : 6; last[5] = o.foul ? NaN : o.sp * (c.L ? 1 : -1); } return o; };
  B3.log737 = (g, ev, a) => { const k = id(g); C.pitches++; if (!g.halfPitches || g.halfPitches === 1) C.half++;
    if (a.swing) { C.swings++; C.r[ev.r] = (C.r[ev.r] || 0) + 1; if (!last) C.unmatched++; } else if (a.bunt || 'FXS'.includes(ev.r)) C.bunt[ev.r] = (C.bunt[ev.r] || 0) + 1;
    if (last) { const r = last[0], c = ev.c.split('-'); C.routes[r] = (C.routes[r] || 0) + 1; if (r ? (ev.r === 'F') !== (r < 6) : ev.r !== 'S') C.tip++; last[1] = k; last[2] = +String(ev.b).replace(/\D/g, ''); last[3] = high.has(g.park) ? 1 : 0; last[4] = g.inning;
      sb.set(last, V * m); sb.set([+c[0], +c[1], late, B3.push752, r ? nt : NaN], V * m + W); if (++m === 8192) flush2();
      if (r) { nt++; buf.set(last, W * n); if (++n === 8192) flush(); } last = null; } };
};
