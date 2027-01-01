// 7b2g4b (731): the bench. Calls the engine's own steer (B3.steer731, see731.sh) with `joined`'s own SWING.steer on rows of inputs; nothing of the rule is written here. Needs the copy.
// node bench.js IN.f32 OUT.f32 DRAWS ARMS.json   IN: ad inside u la ev L lost path wild tlt (tlt: 1 or this ball's own factor for the turn) a row. OUT, for each arm in turn: the place aimed at (degrees to pull, where fielded), DRAWS a ball; then the same off the bat for arm 0 only.
// A draw past the lines (45) is drawn again, 60 times at most, if REDRAW is 1: a ball that was fair must be fair here. ARMS: [{name, set:{steer's own keys}}]
const fs = require('fs'), path = '/root/w/rpt', [, , IN, OUT, K0, AR] = process.argv, K = +K0, { loadCore } = require(path + '/tools/lib/load'); process.chdir(path);
const B3 = loadCore(); require(path + '/tools/lib/audit/r24arch/tweak.js')(B3);
const b0 = fs.readFileSync(IN), d = new Float32Array(b0.buffer, b0.byteOffset, b0.length / 4), W = 10, n = d.length / W, arms = JSON.parse(fs.readFileSync(AR)), S = B3.tune.SWING.steer, re = process.env.REDRAW === '1';
let aimed = 0; B3.tap731 = (m, y, p) => { aimed = p; };
const fd = fs.openSync(OUT, 'w'), off = new Float32Array(n * K);
arms.forEach((a, ai) => {
  const r = B3.rng.create(731), out = new Float32Array(n * K), C0 = Object.assign({}, S, a.set || {}), t0 = C0.topped;
  for (let i = 0; i < n; i++) {
    const o = i * W, C = a.tilt ? Object.assign({}, C0, { topped: t0 * d[o + 9], under: C0.under - t0 + t0 * d[o + 9] }) : C0;
    const b = { ad: d[o], inside: d[o + 1], u: d[o + 2], la: d[o + 3], ev: d[o + 4], L: d[o + 5] === 1, lost: d[o + 6], path: d[o + 7], wild: d[o + 8] * (a.wild === undefined ? 1 : a.wild) };
    for (let k = 0; k < K; k++) { let q, t = 0; do q = B3.steer731(C, r, b); while (re && Math.abs(aimed) > 45 && ++t < 60); out[i * K + k] = aimed; if (!ai) off[i * K + k] = q; }
  }
  fs.writeSync(fd, Buffer.from(out.buffer));
});
fs.writeSync(fd, Buffer.from(off.buffer)); fs.closeSync(fd);
