// B3_TWEAK: a season under LEVERS; every ball in play swung again with the same dice under the arm $OTHER as a whole; to $PAIR as float32: kind, launch, exit speed, degrees pulled; then result (0 miss 1 foul 2 fair), launch and exit speed under the other. The check of fit.py's straight-line sums. Draws nothing from the game.
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' ');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); const f = process.env.PAIR; if (!f || B3.pair10h) return; B3.pair10h = 1; const L = JSON.parse(fs.readFileSync(process.env.OTHER)), res = B3.pitch.resolve, X = []; let k = 0; process.on('exit', () => fs.writeFileSync(f, Buffer.from(Float32Array.from(X).buffer)));
  const N = []; for (const p in L) if (/barrel|hit\.|along/.test(p)) { const ks = p.split('.'), z = ks.pop(); let b = B3.tune; for (const y of ks) b = b[y]; N.push([b, z, L[p]]); }
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw); if (!sw.swing || T.indexOf(p.type) < 0 || !g.teams) return o; const q = Object.create(g), s = 'ev' + k++, go = () => { q.rng = B3.rng.create(s); return res(q, p, sw); }, a = go(); if (a.r !== 'X') return o;
    const was = N.map(([b, z, v]) => { const w = b[z]; b[z] = v; return w; }), c = go(); N.forEach(([b, z], i) => { b[z] = was[i]; });
    X.push(T.indexOf(p.type), a.contact.la, a.contact.ev, a.contact.pull, c.r === 'S' ? 0 : c.r === 'F' ? 1 : 2, c.contact ? c.contact.la : NaN, c.contact ? c.contact.ev : NaN); return o;
  };
};
