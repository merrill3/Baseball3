// B3_TWEAK: every swing of a season swung again with the same dice under the arm's exit-speed numbers and with one number changed at a time (V); balls in play go to $REC as float32: type, feet inside, height, mph, timing ms, launch, degrees pulled, batter, then exit speed as it is and under each change. Draws nothing from the game.
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), V = [['SWING.along.lose', 0.1], ['SWING.hit.top', -0.02], ['SWING.hit.off', 0.05], ['SWING.along.hand.size', 0.05], ['SWING.hit.edge.over', 0.02], ['SWING.along.end.0', -1]];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); const f = process.env.REC; if (!f || B3.rec10d) return; B3.rec10d = 1; const fd = fs.openSync(f, 'w'), res = B3.pitch.resolve, w = 9 + V.length; let n = 0, k = 0; const buf = new Float32Array(w * 4096), flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * w * 4)); n = 0; }; process.on('exit', flush);
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw); if (!sw.swing || T.indexOf(p.type) < 0 || !g.teams) return o; const q = Object.create(g), s = 'ev' + k++, go = () => { q.rng = B3.rng.create(s); return res(q, p, sw); }, a = go(); if (a.r !== 'X') return o;
    const W = B3.pitch.who(g), t = g.teams[g.half], x = [T.indexOf(p.type), W.bats === 'R' ? -p.x : p.x, p.z, p.speed, sw.timing, a.contact.la, -a.contact.pull, +String(t.lineup[t.spot]).replace(/\D/g, ''), a.contact.ev];
    for (const [path, d] of V) { const ks = path.split('.'), z = ks.pop(); let b = B3.tune; for (const y of ks) b = b[y]; const was = b[z]; b[z] = was + d; const c = go(); b[z] = was; x.push(c.contact ? c.contact.ev : NaN); }
    buf.set(x, w * n); if (++n === 4096) flush(); return o;
  };
};
