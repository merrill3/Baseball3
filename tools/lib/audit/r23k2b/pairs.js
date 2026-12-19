'use strict';
// R2.3k2b (state.md 330): the tunnel's chase and whiff by distance group and by ordered pitch pair, on a season of league seed S.
// Every second+ pitch of a PA (its previous pitch typed) is grouped as k1 / H3: same type, matched (early path within 5.213 in at
// 30 ft), middle, unmatched (past 8.747 in), on the engine's own early path (pitch.ep; the audit's form30, the same formula). Chase:
// a swing at an attack-zone chase or waste pitch, less its type x count x attack-zone stratum's mean (k1's residual). Whiff: a miss
// per swing (every zone), less its stratum's mean. Points. Usage: node pairs.js [--seed=1] [--json=FILE] (B3_TWEAK applies).
const fs = require('fs');
const { loadCore } = require('../../load');
const Z = require('../zones');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 }, pad = 1.45 / 12, CUT = [5.213, 8.747], GN = ['same', 'matched', 'middle', 'unmatched'];
const B3 = loadCore(), seed = arg('seed', '1'), rec = [], t0 = Date.now();
const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve;
B3.pitch.throw = function (g, a) {
  const pv = B3.pitch.prevPitch(g), out = throw0(g, a);
  g.__k2p = { t: a.type, pt: pv ? pv.type : null, d: out.tun ? out.tun.d : -1, cc: g.balls * 3 + g.strikes };
  return out;
};
B3.pitch.resolve = function (g, pitch, swing) {
  const r = resolve0(g, pitch, swing), o = g.__k2p;
  if (o) { o.zn = ZN[Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad)]; o.sw = swing && swing.swing ? 1 : 0; o.wh = o.sw && r && r.r === 'S' ? 1 : 0; rec.push(o); g.__k2p = null; }
  return r;
};
const L = B3.league.create(seed), S = B3.season.create(L, {}); B3.season.sim(L, S);
const key = (o) => o.t + '|' + o.cc + '|' + o.zn, ch = new Map(), wh = new Map();
for (const o of rec) {
  if (o.zn >= 3) { const a = ch.get(key(o)) || [0, 0]; a[0]++; a[1] += o.sw; ch.set(key(o), a); }
  if (o.sw) { const a = wh.get(key(o)) || [0, 0]; a[0]++; a[1] += o.wh; wh.set(key(o), a); }
}
const blank = () => ({ n: 0, cn: 0, cr: 0, cs: 0, wn: 0, wr: 0, ws: 0 });
const groups = GN.map(blank), pairs = new Map();
for (const o of rec) {
  if (!o.pt || o.d < 0) continue;
  const gi = o.pt === o.t ? 0 : o.d <= CUT[0] ? 1 : o.d > CUT[1] ? 3 : 2, pk = o.pt + '>' + o.t;
  const add = (A) => {
    A.n++;
    if (o.zn >= 3) { const s = ch.get(key(o)); A.cn++; A.cs += o.sw; A.cr += o.sw - s[1] / s[0]; }
    if (o.sw) { const s = wh.get(key(o)); A.wn++; A.ws += o.wh; A.wr += o.wh - s[1] / s[0]; }
  };
  add(groups[gi]);
  if (gi === 0) continue;
  if (!pairs.has(pk)) pairs.set(pk, { g: GN.map(blank), all: blank() });
  const v = pairs.get(pk); add(v.g[gi]); add(v.all);
}
const out = (A, tot) => ({ share: tot ? sig(A.n / tot) : undefined, n: A.n, chase_pct: sig(100 * A.cs / A.cn), chase_pts: sig(100 * A.cr / A.cn), whiff_pct: sig(100 * A.ws / A.wn), whiff_pts: sig(100 * A.wr / A.wn) });
const tot = groups.reduce((s, A) => s + A.n, 0), res = { seed, knobs: { tunnelHit: B3.tune.PITCH.tunnelHit, tunnelMiss: B3.tune.PITCH.tunnelMiss, tunnelNorm: B3.tune.PITCH.tunnelNorm, callW: B3.tune.PITCH.callW }, groups: {}, pairs: {} };
GN.forEach((g, i) => { res.groups[g] = out(groups[i], tot); });
for (const [k, v] of [...pairs.entries()].sort((a, b) => b[1].all.n - a[1].all.n)) {
  if (v.all.n < 3000) continue;
  res.pairs[k] = { all: out(v.all), matched: out(v.g[1]), middle: out(v.g[2]), unmatched: out(v.g[3]) };
}
res.runtime_s = Math.round((Date.now() - t0) / 1000);
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
console.log(JSON.stringify(res.groups));
