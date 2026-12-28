// 7b2g2: every swing of a played season asked again, with one thing swapped for another pitch's or hitter's of the same season (same type), the timing drawn again too; the game's own luck is put back after, so the season doesn't move. Prints misses of 100 by type.
//   LEVERS=.. B3_TWEAK=swap.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR   -> stderr
const TY = 'FF SI FC SL ST CU CH FS'.split(' ');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.swp) return; B3.swp = 1; const R = B3.rng.create(99), P = {}, H = { L: [], R: [] }, A = {}, res = B3.pitch.resolve; let pn = 0;
  const NM = ['played', 'again', 'move', 'shape', 'dvaa', 'move+shape+dvaa', 'hitter', 'pitcher velo', 'fade, day', 'fresh (seen 0)', 'place of another', 'hitter+move..'], add = (t, i, m) => { const a = A[t] = A[t] || NM.map(() => [0, 0]); a[i][0] += m; a[i][1]++; };
  const pick = (a) => a[Math.floor(R.next() * a.length)], keep = (a, x, m) => { if (a.length < m) a.push(x); else a[Math.floor(R.next() * m)] = x; };
  B3.pitch.resolve = function (g, p, s) {
    if (!s.swing || s.ask) return res(g, p, s); const luck = g.rng.save(), t = p.type, w = B3.pitch.who(g), sd = w.bats, inp = w.b, bat0 = inp.bat, Q = P[t] = P[t] || [];
    if (Q.length > 200 && H[sd].length > 200) {
      const ask = (i, q, b) => { g.rng.load(B3.rng.create('s' + pn + ':' + i).save()); if (b) inp.bat = b; const o = res(g, q, { swing: true, ask: 1, timing: B3.pitch.cpuTiming(g, q) }); inp.bat = bat0; add(t, i, o.r === 'S' ? 100 : 0); }, o = pick(Q), h = pick(H[sd]);
      ask(1, p); ask(2, Object.assign({}, p, { move: o.move })); ask(3, Object.assign({}, p, { shape: o.shape })); ask(4, Object.assign({}, p, { dvaa: o.dvaa })); ask(5, Object.assign({}, p, { move: o.move, shape: o.shape, dvaa: o.dvaa })); ask(6, p, h);
      const pit = w.p.pit, v0 = pit.velo; pit.velo = o.velo; ask(7, p); pit.velo = v0; const lv = w.live, d0 = lv && lv.day; if (lv) lv.day = 0; ask(8, Object.assign({}, p, { fade: 0 })); if (lv) lv.day = d0;
      const sn = lv && lv.seen; if (lv) lv.seen = {}; ask(9, p); if (lv) lv.seen = sn; ask(10, Object.assign({}, p, { x: o.sd === sd ? o.x : -o.x, z: o.z })); ask(11, Object.assign({}, p, { move: o.move, shape: o.shape, dvaa: o.dvaa }), h);
    }
    keep(Q, { move: p.move, shape: p.shape, dvaa: p.dvaa, velo: w.p.pit.velo, x: p.x, z: p.z, sd: sd }, 4000); keep(H[sd], bat0, 4000); pn++; g.rng.load(luck); const o = res(g, p, s); if (Q.length > 201) add(t, 0, o.r === 'S' ? 100 : 0); return o;
  };
  process.on('exit', () => { let s = '\n' + 'swapped'.padEnd(18) + TY.map((x) => x.padStart(7)).join('') + '\n'; NM.forEach((n, i) => { s += n.padEnd(18) + TY.map((t) => (A[t][i][0] / A[t][i][1]).toFixed(2).padStart(7)).join('') + '\n'; }); console.error(s); });
};
