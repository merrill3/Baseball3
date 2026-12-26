// B3_TWEAK (after r24-04b10f/recev.js): every ball in play of a season swung again with the same dice under one exit-speed number changed at a time (V), and with the hitter's `square` x 1.15; to $REC10H as float32:
// type, feet inside, height, mph, timing ms, launch, degrees pulled, batter, game, the hitter's usual mph over the league's, Barrel's square, this swing's mph, exit speed as it is, then under each change. Draws nothing from the game.
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), V = [['SWING.hit.top', 0.02], ['SWING.along.hand.size', -0.05], ['SWING.along.lose', 0.1], ['SWING.hit.off', 0.1], ['SWING.hit.edge.over', 0.02], ['SWING.along.end.0', 1], ['SWING.along.hand.from', -1.5], ['SWING.hit.edge.lose', 0.1]];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); const f = process.env.REC10H; if (!f || B3.rec10h) return; B3.rec10h = 1; const fd = fs.openSync(f, 'w'), res = B3.pitch.resolve, w = 14 + V.length, buf = new Float32Array(w * 4096), games = new WeakMap(); let n = 0, k = 0, gn = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * w * 4)); n = 0; }; process.on('exit', flush);
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw); if (!sw.swing || T.indexOf(p.type) < 0 || !g.teams) return o; if (!games.has(g.teams)) games.set(g.teams, ++gn);
    const q = Object.create(g), s = 'ev' + k++, go = () => { q.rng = B3.rng.create(s); return res(q, p, sw); }, a = go(); if (a.r !== 'X') return o;
    const W = B3.pitch.who(g), h = W.b.bat, t = g.teams[g.half], x = [T.indexOf(p.type), W.bats === 'R' ? -p.x : p.x, p.z, p.speed, sw.timing, a.contact.la, -a.contact.pull, +String(t.lineup[t.spot]).replace(/\D/g, ''), games.get(g.teams), h.batSpeed - B3.tune.BAT.batSpeed, h.square, a.bat, a.contact.ev];
    const e = (c) => (c.contact ? c.contact.ev : NaN), was0 = h.square; h.square = was0 * 1.15; x.push(e(go())); h.square = was0;
    for (const [path, d] of V) { const ks = path.split('.'), z = ks.pop(); let b = B3.tune; for (const y of ks) b = b[y]; const was = b[z]; b[z] = was + d; x.push(e(go())); b[z] = was; }
    buf.set(x, w * n); if (++n === 4096) flush(); return o;
  };
};
