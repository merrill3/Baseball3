'use strict';
// R2.3k1b: the readers mlb.js and engine.js share (release by type, the arsenal-only share, the sequence).
const C = require('./common');

// Release by type within a pitcher: each pitcher-type's mean release (x', z, ext) less the pitcher's fastball's (FF, else SI), in.
function releaseByType(S) {
  const acc = new Map();
  for (let i = 0; i < S.n; i++) { const k = S.pit[i] * 8 + S.t[i]; let o = acc.get(k); if (!o) { o = [0, 0, 0, 0]; acc.set(k, o); } o[0]++; o[1] += S.rx[i]; o[2] += S.rz[i]; o[3] += S.ext[i]; }
  const out = {};
  for (let t = 0; t < 8; t++) {
    let n = 0, sx = 0, sz = 0, se = 0, qx = 0, qz = 0;
    for (const [k, o] of acc) {
      if (k % 8 !== t || o[0] < 30) continue;
      const p = Math.floor(k / 8), fb = acc.get(p * 8) && acc.get(p * 8)[0] >= 30 ? acc.get(p * 8) : acc.get(p * 8 + 1) && acc.get(p * 8 + 1)[0] >= 30 ? acc.get(p * 8 + 1) : null;
      if (!fb || fb === o) continue;
      const dx = 12 * (o[1] / o[0] - fb[1] / fb[0]), dz = 12 * (o[2] / o[0] - fb[2] / fb[0]), de = 12 * (o[3] / o[0] - fb[3] / fb[0]);
      n++; sx += dx; sz += dz; se += de; qx += dx * dx; qz += dz * dz;
    }
    if (n) out[C.TY[t]] = { pitchers: n, dx_in: C.sig(sx / n), dz_in: C.sig(sz / n), dext_in: C.sig(se / n), sd_dx: C.sig(Math.sqrt(qx / n - (sx / n) ** 2)), sd_dz: C.sig(Math.sqrt(qz / n - (sz / n) ** 2)) };
  }
  // Pitch to pitch: the release's own scatter within a pitcher-type (in), the mean of SDs.
  const acc2 = new Map();
  for (let i = 0; i < S.n; i++) { const k = S.pit[i] * 8 + S.t[i], o = acc.get(k); if (o[0] < 30) continue; let q = acc2.get(k); if (!q) { q = [0, 0, 0]; acc2.set(k, q); } q[0]++; q[1] += (12 * (S.rx[i] - o[1] / o[0])) ** 2; q[2] += (12 * (S.rz[i] - o[2] / o[0])) ** 2; }
  let a = 0, bx = 0, bz = 0; for (const q of acc2.values()) { a++; bx += Math.sqrt(q[1] / q[0]); bz += Math.sqrt(q[2] / q[0]); }
  out.scatter_in = { x: C.sig(bx / a), z: C.sig(bz / a) };
  return out;
}

// The arsenal-only share (k1's choice excess the other way round): each second pitch's matched indicator against a random first
// pitch of the same pitcher (shuffled, 2 draws), on the given definition.
function shuffled(S, P, d, seed) {
  let s = seed >>> 0; const rnd = (n) => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return Math.floor((s / 4294967296) * n); };
  const by = new Map(); for (const i of P) { const p = S.pit[i]; if (!by.has(p)) by.set(p, []); by.get(p).push(i); }
  let n = 0, m = 0, sd = 0;
  for (const L of by.values()) for (const i of L) for (let k = 0; k < 2; k++) {
    const j = L[rnd(L.length)] - 1; n++;
    if (S.t[j] === S.t[i]) { sd++; continue; }
    if (C.dist(S, d, i, j) <= C.CUT[0]) m++;
  }
  return { matched: C.sig(m / n), same: C.sig(sd / n) };
}

// The type mix and the transition (P(second | first)), and speed gaps by pair.
function sequence(S, P) {
  const mix = new Float64Array(8), tr = Array.from({ length: 8 }, () => new Float64Array(8)); let n = 0;
  for (let i = 0; i < S.n; i++) mix[S.t[i]]++;
  for (const i of P) { tr[S.t[i - 1]][S.t[i]]++; n++; }
  const out = { mix: {}, same_share: 0, transition: {} };
  for (let a = 0; a < 8; a++) { out.mix[C.TY[a]] = C.sig(mix[a] / S.n); const ra = tr[a].reduce((x, y) => x + y, 0); out.same_share += tr[a][a]; out.transition[C.TY[a]] = Object.fromEntries(C.TY.map((t, b) => [t, C.sig(tr[a][b] / ra)])); }
  out.same_share = C.sig(out.same_share / n);
  return out;
}

module.exports = { releaseByType, shuffled, sequence };
