// Does the spread of the "where" error (wide) change how far off centre a TOUCHED ball is met? Replicates pitch.js place() with the engine's own words.
const { loadCore } = require('/home/user/Baseball3/tools/lib/load');
const B3 = loadCore(); const L = B3.league, H = B3.tune.SWING.hit, S = B3.tune.SWING;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
let seed = 12345; const u = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return (seed + 0.5) / 4294967296; };
const nrm = () => L.qnorm(u());
function place(off, mean, sd, reach, more, wider, usual) {
  const up = mean > 0, F = (v) => (up ? L.pnorm(-(v - mean) / sd) : L.pnorm((v - mean) / sd));
  const a = F(-reach), b = F(reach), m = H.c1 * usual + more, s = H.s * wider;
  const A = L.pnorm((-H.R - m) / s), Z = L.pnorm((H.R - m) / s), q = Math.abs(b - a) < 1e-9 ? 0.5 : clamp((F(off) - a) / (b - a), 0, 1);
  let v = m + s * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9));
  const D = H.draw; if (D && Math.abs(v) > D.from) { const k = Math.pow(1 / D.mid, D.pow), t = Math.min(1, (Math.abs(v) - D.from) / (H.R - D.from)); v = (v < 0 ? -1 : 1) * (D.from + (H.R - D.from) * k * t / (1 + (k - 1) * t)); }
  return clamp(-v / H.R, -0.9995, 0.9995);
}
console.log('hit.s', H.s, 'c1', H.c1, 'R', H.R, 'draw', JSON.stringify(H.draw), 'radius', S.radius, 'keep', JSON.stringify(H.keep));
const K = H.keep;
for (const mult of [0.7, 1, 1.3, 1.6]) {
  const mean = -0.3, wide = 1.6 * mult, reach = S.radius * 0.8; let n = 0, miss = 0, sx = 0, sxx = 0, gl = 0, far = 0;
  for (let i = 0; i < 400000; i++) { const off = mean + wide * nrm(); n++; if (Math.abs(off) > reach) { miss++; continue; }
    const x = place(off, mean, wide, reach, 0.3, 1, mean); sx += x * H.R; sxx += x * x * H.R * H.R; if (Math.abs(x * H.R) > 1) far++;
    gl += 1 - 1 / (1 + Math.pow(Math.abs((x * H.R - K[0]) / K[1]), K[2])); }
  const t = n - miss, mu = sx / t;
  console.log('wide x' + mult, 'missed of 100:', (100 * miss / n).toFixed(1), '| touched: mean inches off centre', mu.toFixed(3), 'sd', Math.sqrt(sxx / t - mu * mu).toFixed(3), 'past 1 inch of 100', (100 * far / t).toFixed(1), 'glance chance of 100', (100 * gl / t).toFixed(1));
}
