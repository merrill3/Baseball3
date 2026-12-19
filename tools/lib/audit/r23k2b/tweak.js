'use strict';
// R2.3k2b (state.md 330): a probe's settings, B3_K2B="tunnelHit,tunnelMiss,tunnelNorm[,callW]" (empty parts keep tune.js's), for the
// fit (B3_TWEAK=this file). With B3_K2B_NORM=FILE it also sums, over every pitch the tunnel may act on that reached the look (off the
// plate, a previous pitch in the PA), the chase chance P before the factor and P x the raw factor, and writes the ratio (the realized
// tunnelNorm: what keeps the league's chase) to FILE when the process exits. Reading P needs the term on, so a probe for the norm
// runs with tunnelNorm a hair off 1 when it is 1 (1 + 1e-9: every eligible pitch computes P; the draws it adds are ~1e-9).
const fs = require('fs');
module.exports = function (B3) {
  const P = B3.tune.PITCH, v = (process.env.B3_K2B || '').split(',');
  const num = (i) => (v[i] !== undefined && v[i] !== '' ? Number(v[i]) : null);
  if (num(0) !== null) P.tunnelHit = num(0);
  if (num(1) !== null) P.tunnelMiss = num(1);
  if (num(2) !== null) P.tunnelNorm = num(2);
  if (num(3) !== null) P.callW = num(3);
  const nf = process.env.B3_K2B_NORM;
  if (!nf) return;
  if (P.tunnelNorm === 1) P.tunnelNorm = 1 + 1e-9;
  const acc = { n: 0, sp: 0, spr: 0, byGroup: {} }, sw0 = B3.manager.cpu.swing;
  B3.manager.cpu.swing = function (d, g) {
    const pt = g.pitch; pt.chP = undefined;
    const out = sw0(d, g);
    if (pt.chP !== undefined && pt.tun) {
      const raw = B3.pitch.tunnelRaw(pt), gr = pt.tun.same ? 'same' : pt.tun.d <= P.tunnelCut[0] * 12 ? 'matched' : pt.tun.d > P.tunnelCut[1] * 12 ? 'unmatched' : 'middle';
      acc.n++; acc.sp += pt.chP; acc.spr += pt.chP * raw;
      const b = acc.byGroup[gr] || (acc.byGroup[gr] = { n: 0, sp: 0, spr: 0 }); b.n++; b.sp += pt.chP; b.spr += pt.chP * raw;
    }
    return out;
  };
  process.on('exit', () => { fs.writeFileSync(nf, JSON.stringify({ settings: { hit: P.tunnelHit, miss: P.tunnelMiss, norm: P.tunnelNorm, callW: P.callW }, n: acc.n, norm: acc.spr / acc.sp, meanP: acc.sp / acc.n, byGroup: acc.byGroup }, null, 1) + '\n'); });
};
