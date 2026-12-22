// The architect's check for R2.4a (state.md 414): what one inch of four-seam ride does to whiffs in the engine by itself. Each pitcher's own
// draw (pit.resid.FF.v, from the player's id) is independent of the ratings, so whiffs regressed on it give the inch's own effect; Mastery's
// and Spin's inches are read beside it. node ride.js SEED SCRATCH_DIR OUT.json (one season; js/ unchanged).
'use strict';
const engine = require('../../engine'), fs = require('fs');
const [seed, dir, out] = [Number(process.argv[2]), process.argv[3], process.argv[4]];
const G = {};
function hook(B3) {
  let regular = false;
  const res = B3.pitch.resolve, sim = B3.game.sim;
  B3.game.sim = function (o) { regular = o.type === 'regular'; return sim.apply(this, arguments); };
  B3.pitch.resolve = function (g, p, s) {
    const f = g.teams[1 - g.half], id = f.pitcher, pit = f.inp[id].pit, r = res.apply(this, arguments);
    if (!regular || p.type !== 'FF') return r;
    const o = (pit.resid && pit.resid.FF) || {}, K = B3.tune.moveType('FF');
    const x = G[id] || (G[id] = { id, n: 0, ivb: 0, vaa: 0, v: 0, move: 0, aa: pit.armAngle, ext: pit.ext, spin: pit.spin || 0, qm: (pit.q.FF || 0) - K.spinQ * (pit.spin || 0),
      own: K.ev * (o.v || 0), ownh: K.eh * (o.h || 0), eff: Number.isFinite(o.e) ? B3.tune.effBreak('FF', o)[0] : 0, sw: 0, wh: 0 });
    x.n++; x.ivb += p.vz; x.vaa += p.vaa; x.v += p.speed; x.move += p.move;
    if (s.swing) { x.sw++; if (r.r === 'S') x.wh++; }
    return r;
  };
}
engine.exportSeasons({ seasons: 1, seed, out: dir, say: () => {}, hook });
fs.writeFileSync(out, JSON.stringify(Object.values(G).map((x) => ({ ...x, ivb: x.ivb / x.n, vaa: x.vaa / x.n, v: x.v / x.n, move: x.move / x.n }))));
