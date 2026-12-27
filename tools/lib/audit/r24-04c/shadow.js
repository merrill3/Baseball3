// 4c on paper: a season is played as the levers say, and every swing is thrown again for each shadow arm (PLATOON.hand set to it; its own random numbers, the same draws for every arm). One f32 row an arm and swing.
//   LEVERS='{}' SHADOW=arms.json OUT=file.f32 B3_TWEAK=.../shadow.js node tools/audit.js engine-cache ..   arms.json: [{ hand:{..}, set:{ "TYPE.ST.side":1, .. } }, ..]
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 14;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.SHADOW || B3.sh4c) return; B3.sh4c = 1;
  const A = JSON.parse(fs.readFileSync(process.env.SHADOW, 'utf8')), fd = fs.openSync(process.env.OUT, 'w'), res = B3.pitch.resolve, buf = new Float32Array(W * 8192); let n = 0, c0 = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  const at = (k) => { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; return [o, z]; };
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw), i = T.indexOf(p.type); if (!sw.swing || i < 0 || !g.teams) return o; c0++;
    const w = B3.pitch.who(g), id = +String(g.teams[g.half].lineup[g.teams[g.half].spot]).replace(/\D/g, ''), PL = B3.tune.PLATOON, was = PL.hand, q = Object.create(g);
    A.forEach((a, k) => {
      const old = []; for (const s in a.set || {}) { const [ob, z] = at(s); old.push([ob, z, ob[z]]); ob[z] = a.set[s]; } PL.hand = a.hand;
      q.rng = B3.rng.create('s4c:' + c0); const r = res(q, p, sw), c = r.contact || {};
      PL.hand = was; for (const [ob, z, v] of old) ob[z] = v;
      buf.set([k, i, w.bats === 'L' ? 1 : 0, w.throws === 'L' ? 1 : 0, id, g.balls, Math.min(g.strikes, 2), w.bats === 'R' ? -p.x : p.x, p.z, r.r === 'S' ? 0 : r.r === 'F' ? 1 : 2, c.ev === undefined ? NaN : c.ev, c.la === undefined ? NaN : c.la, c.pull === undefined ? NaN : -c.pull, r.bat], W * n); if (++n === 8192) flush();
    }); return o;
  };
};
