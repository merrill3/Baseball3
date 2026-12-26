// The kept swings (capture.js) replayed under other numbers, each at three levels of Contact (10 points down, own, 10 up) with the same draws: the gates by arithmetic, in seconds.
//   node bench.js COPY CAP.bin NAME=ARM.json ..      (NAME= alone: the game as it is)     fair: B3.ball's own flight; caught foul flies count as fouls
'use strict'; const [C, cap, ...arms] = process.argv.slice(2), v8 = require('v8'), fs = require('fs'), B3 = require(C + '/tools/lib/load').loadCore(), R = v8.deserialize(fs.readFileSync(cap)), T0 = JSON.stringify(B3.tune);
const q = (a, p) => a[Math.min(a.length - 1, Math.floor(p * a.length))], f = (x, d) => (x >= 0 ? '+' : '') + x.toFixed(d === undefined ? 2 : d), TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
for (const a of arms) {
  const i = a.indexOf('='), name = a.slice(0, i), L = a.slice(i + 1) ? JSON.parse(fs.readFileSync(a.slice(i + 1))) : {}, B = JSON.parse(T0);
  for (const k in B) if (typeof B[k] === 'object' && B[k]) for (const j in B[k]) B3.tune[k][j] = B[k][j];
  for (const k in L) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; if (!o) throw new Error(k); o[z] = L[k]; }
  if (B3.tune.moveClear) B3.tune.moveClear();
  const S = [0, 1, 2].map(() => ({ w: 0, ip: 0, hr: 0, lev: 0, soft: 0, up: 0, low: 0, ev: [], la: [], ty: {}, own: new Map() }));
  R.forEach((s, n) => {
    for (let v = 0; v < 3; v++) {
      const g = { half: 0, strikes: s.k, balls: s.bl, airZ: s.air, teams: [{ lineup: ['b'], spot: 0, inp: { b: s.b[v] } }, { pitcher: 'p', live: { p: { pitches: s.live.pitches, day: s.live.day, seen: { b: s.live.seen } } }, inp: { p: s.p, c: s.c }, byPos: { C: 'c' } }] };
      g.rng = B3.rng.create('t' + n); const tm = B3.pitch.cpuTiming(g, s.pitch); g.rng = B3.rng.create('s' + n);
      const o = B3.pitch.resolve(g, s.pitch, { swing: true, timing: tm }), Q = S[v]; let la, ev;
      if (o.r === 'S') { Q.w++; continue; }
      if (o.contact) { la = o.contact.la; ev = o.contact.ev; } else { la = o.la; ev = o.ev; }
      const fl = o.r === 'X' ? B3.ball.flight(o.contact, s.park) : null;
      if (fl && fl.fair) { Q.ip++; if (fl.hr) Q.hr++; Q.ev.push(ev); Q.la.push(la); if (v === 1) { const t = Q.ty[s.pitch.type] = Q.ty[s.pitch.type] || [0, 0, 0]; t[0]++; t[1] += ev; t[2] += la; const h = Q.own.get(s.id) || []; h.push([o.bat, ev]); Q.own.set(s.id, h); } }
      else if (la >= -20 && la <= 50) { Q.lev++; if (ev < 80) Q.soft++; } else if (la > 50) Q.up++; else Q.low++;
    }
  });
  const N = R.length / 100, D = (k) => (S[2][k] - S[0][k]) / N, c = 5 / -D('w'), M = (x) => x.reduce((u, y) => u + y, 0) / x.length; for (const x of S) x.ev.sort((u, y) => u - y);
  let xy = 0, xx = 0; for (const h of S[1].own.values()) { const mb = M(h.map((z) => z[0])), me = M(h.map((z) => z[1])); for (const z of h) { xy += (z[0] - mb) * (z[1] - me); xx += (z[0] - mb) * (z[0] - mb); } }
  const o = S[1], sh = (lo, hi) => (100 * o.la.filter((x) => x >= lo && x < hi).length / o.la.length).toFixed(1);
  console.log(`${name}: 20 pts = ${f(D('w'))} misses | per 5 fewer: in play ${(20 * c * D('ip')).toFixed(0)} %, level ${f(c * D('lev'))} (soft ${f(c * D('soft'))}), steep ${f(c * (D('up') + D('low')))} (up ${f(c * D('up'))}) | EV mean ${f(c * (M(S[2].ev) - M(S[0].ev)))}, 5 25 50 75 95: ${[.05, .25, .5, .75, .95].map((p) => f(c * (q(S[2].ev, p) - q(S[0].ev, p)))).join(' ')} | hard swing ${(xy / xx).toFixed(2)}`);
  console.log(`   level: misses ${(o.w / N).toFixed(2)} in play ${(o.ip / N).toFixed(2)} level fouls ${(o.lev / N).toFixed(2)} (soft ${(o.soft / N).toFixed(2)}) over 50 ${(o.up / N).toFixed(2)} under -20 ${(o.low / N).toFixed(2)} | homers ${(100 * o.hr / o.ip).toFixed(2)} of 100 fair (Contact ${f(100 * (S[2].hr / S[2].ip - S[0].hr / S[0].ip))}) | EV ${M(o.ev).toFixed(2)} (${[.05, .1, .25, .5, .75, .9, .95, .99].map((p) => q(o.ev, p).toFixed(1)).join(' ')}) | launch ${M(o.la).toFixed(1)}: <-10 ${sh(-90, -10)}, 0 ${sh(-10, 0)}, 10 ${sh(0, 10)}, 20 ${sh(10, 20)}, 30 ${sh(20, 30)}, 40 ${sh(30, 40)}, 50 ${sh(40, 50)}, up ${sh(50, 91)} | ${TY.map((t) => t + ' ' + (o.ty[t][1] / o.ty[t][0]).toFixed(1) + '/' + (o.ty[t][2] / o.ty[t][0]).toFixed(1)).join(' ')}`);
}
