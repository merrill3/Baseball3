// my own check of the side draw: is the first output of B3.rng.create('home:...') uniform and unlinked between neighbouring states? counts only
globalThis.B3 = {}; require('/root/w/v756lens/js/core/rng.js'); const B3 = globalThis.B3;
const key = (air, inn, half, outs, spot, s0, s1, ids) => 'home:' + [air, inn, half, outs, spot, s0 + '-' + s1, ids.join('-')].join(',');
const g0 = B3.rng.create('v756'); const N = 60000; let u = [], v = [], w = [], x = [];
for (let n = 0; n < N; n++) {
  const air = Math.round(g0.normal(0, 1) * 1000) / 1000, inn = 1 + g0.int(9), half = g0.int(2), outs = g0.int(2), spot = g0.int(9), s0 = g0.int(8), s1 = g0.int(8), ids = [g0.int(2) ? 1000 + g0.int(700) : 0, g0.int(2) ? 1000 + g0.int(700) : 0, 1000 + g0.int(700)];
  u.push(B3.rng.create(key(air, inn, half, outs, spot, s0, s1, ids)).next());
  v.push(B3.rng.create(key(air, inn, half, outs, (spot + 1) % 9, s0, s1, ids)).next());   // the next batter, same state
  w.push(B3.rng.create(key(air, inn, half, 1 - outs, spot, s0, s1, ids)).next());          // the other out count
  x.push(B3.rng.create(key(air, inn, 1 - half, outs, spot, s0, s1, ids)).next());          // the other club, same game
}
const mean = (a) => a.reduce((s, q) => s + q, 0) / a.length, cor = (a, b) => { const ma = mean(a), mb = mean(b); let sab = 0, sa = 0, sb = 0; for (let i = 0; i < a.length; i++) { sab += (a[i] - ma) * (b[i] - mb); sa += (a[i] - ma) ** 2; sb += (b[i] - mb) ** 2; } return sab / Math.sqrt(sa * sb); };
const dec = new Array(10).fill(0); for (const q of u) dec[Math.floor(q * 10)]++;
console.log('draws', N, 'mean', mean(u).toFixed(4), '(0.5 +- ' + (0.2887 / Math.sqrt(N)).toFixed(4) + ')');
console.log('tenths (each should be', N / 10, '+-', Math.round(Math.sqrt(N * 0.09)) + '):', dec.join(' '));
console.log('correlation with the next batter', cor(u, v).toFixed(4), '| the other out count', cor(u, w).toFixed(4), '| the other club', cor(u, x).toFixed(4), '(noise +- ' + (1 / Math.sqrt(N)).toFixed(4) + ')');
// does the side generator move a main stream? make a main generator, save, call create many times, compare
const main = B3.rng.create(7); const before = main.save().join(','); for (let i = 0; i < 1000; i++) B3.rng.create('home:' + i).next(); console.log('main stream state unchanged after 1000 side draws:', before === main.save().join(','));
