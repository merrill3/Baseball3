// The joint refit's draws (R2.3c2 step 2, tools/carryfit.js): with no spread a ball's flight is flightfit.js's plain flight;
// with a spread its home run is a probability that falls smoothly as the fence moves out, and the quadrature's mean and spread
// match the draws' own (sampled) ones.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const F = require('../flightfit');
const CF = require('../carryfit');

function ballAt(ev, la, fence) { return { ev, la, pull: 0, fence, wallH: 8 }; }

module.exports = function (t) {
  t.test('no spread is the plain flight; a spread makes the home run a share near the fence', () => {
    const B3 = loadCore(), P = Object.assign({}, B3.tune.BALL, { live: 1 });
    const b = ballAt(100, 20, 1e9), plain = F.airFlight(b, P);
    const z = CF.spread(b, P, { spin: 0, air: 0 }, CF.GH3, CF.GH3);
    assert.ok(Math.abs(z.r - plain.r) < 1e-9 && z.v < 1e-9, 'no spread: ' + z.r + ' vs ' + plain.r);
    const sig = { spin: 0.4, air: 0.03 }, fences = [-30, -15, 0, 15, 30].map((d) => plain.r + d);
    const p = fences.map((f) => CF.spread(ballAt(100, 20, f), P, sig, CF.GH5, CF.GH3).hr);
    for (let i = 1; i < p.length; i++) assert.ok(p[i] <= p[i - 1] + 1e-12, 'falls as the fence moves out: ' + p.join(', '));
    assert.ok(p[2] > 0.1 && p[2] < 0.9, 'a share at the plain carry (one ball over 15 nodes is coarse; many balls make it smooth): ' + p[2]);
    assert.ok(p[0] > p[2] + 0.2 && p[4] < p[2] - 0.2, 'more and less likely 30 ft either side: ' + p.join(', '));
  });
  t.test('the quadrature spread matches sampled draws', () => {
    const B3 = loadCore(), P = Object.assign({}, B3.tune.BALL, { live: 1 }), b = ballAt(102, 30, 1e9), sig = { spin: 0.35, air: 0.03 };
    const q = CF.spread(b, P, sig, CF.GH5, CF.GH3);
    let s = 1, n = 6000, m = 0, m2 = 0;
    const u = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    const nz = () => Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u());
    for (let i = 0; i < n; i++) { const r = F.airFlight(b, P, 1 + sig.air * nz(), Math.max(0, 1 + sig.spin * nz())).r; m += r; m2 += r * r; }
    m /= n; const sd = Math.sqrt(m2 / n - m * m);
    assert.ok(Math.abs(q.r - m) < 1.5, 'mean ' + q.r.toFixed(1) + ' vs sampled ' + m.toFixed(1));
    assert.ok(Math.abs(Math.sqrt(q.v) - sd) / sd < 0.06, 'SD ' + Math.sqrt(q.v).toFixed(1) + ' vs sampled ' + sd.toFixed(1));
  });
};
