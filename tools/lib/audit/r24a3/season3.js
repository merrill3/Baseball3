// R2.4a's measuring pass: r24a2/season.js with the changeup's two tenths apart, and (KEEP=1) logged changeups for the replay (fork.md sections 3 and 4).
// LEVERS=... BLIND=1 KEEP=1 SALT=... node season3.js REPO_ROOT SEED OUT.json   (BLIND: tweak3.js)
'use strict';
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[2]), out = process.argv[4];
const P = require(path.join(root, 'tools/pitchladder.js')), play = P.play;
let rows;
P.play = (o) => { process.env.B3_TWEAK = path.join(__dirname, 'tweak3.js'); const r = play(o); rows = r.rows; return r; };
require('../r24a2/season.js');
const J = JSON.parse(fs.readFileSync(path.join(root, 'tools/lib/audit/r21f-targets.json'), 'utf8')), RV = J.rv['2025'], K = J.line.CH, U = {};
const ch = rows.filter((r) => r.type === 'CH'), mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
for (const r of ch) (U[r.pid] = U[r.pid] || []).push(r);
const dec = Array.from({ length: 10 }, () => ({ n: 0, v: 0, sw: 0, oz: 0, ozsw: 0, hard: 0, d: 0, res: {} }));
for (const g of Object.values(U)) {
  if (g.length < J.minHanger) continue;
  const mv = mean(g.map((r) => r.ivb)), mh = mean(g.map((r) => r.hb)), d = g.map((r) => (r.ivb - mv) * K.dv + (r.hb - mh) * K.dh);
  d.map((x, i) => i).sort((i, j) => d[i] - d[j]).forEach((i, rk) => {
    const D = dec[Math.min(9, Math.floor(10 * rk / d.length))], r = g[i], v = RV[r.c] ? RV[r.c][r.res] : NaN;
    if (!Number.isFinite(v)) return;
    D.n++; D.v += v; D.d += d[i]; D.sw += r.swing; if (r.zone === 2) { D.oz++; D.ozsw += r.swing; } if (r.ev >= 95) D.hard++;
    const q = D.res[r.res] || (D.res[r.res] = [0, 0]); q[0]++; q[1] += v;
  });
}
const o = JSON.parse(fs.readFileSync(out, 'utf8'));
o.ch = dec;
if (process.env.KEEP) {
  o.log = ch.filter((r, i) => i % 8 === 0 && RV[r.c]).map((r) => [r.c, +r.px.toFixed(3), +r.z.toFixed(3), r.stand, r.throws]);
  o.bip = ch.filter((r) => r.inplay && Number.isFinite(r.ev) && Number.isFinite(r.la)).map((r) => [Math.round(r.ev), Math.round(r.la), r.res]);
}
fs.writeFileSync(out, JSON.stringify(o));
