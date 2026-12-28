// 7b2g1m: the builder's proof. MLB's swings (the bench's input file) through the engine's OWN B3.pitch.cpuTiming and resolve with arms/m9.json on, through the game's own B3.tune.inputs, on the bench's own luck, so that a right build gives the bench's swings one by one.
//   node proof.js IN.f32 OUT.f32 ARM.json SEED DUMP.json      run from a checkout (or copy) that holds the build; same columns as r24-07b2g1b/bench.js
const fs = require('fs'), path = require('path'), [I, O, AF, SEED, DF] = process.argv.slice(2), R = process.cwd(), B3 = require(R + '/tools/lib/load.js').loadCore(), D = JSON.parse(fs.readFileSync(DF)), TY = 'FF SI FC SL ST CU CH FS'.split(' '), W = 16, V = 11;
process.env.LEVERS = fs.readFileSync(AF, 'utf8'); require(R + '/tools/lib/audit/r24arch/tweak.js')(B3);
B3.tune.TIMING.off.left = 1.44;   // MLB's pitches need MLB's number: its left-handers throw 1.44 mph slower (the arm holds our league's .13)
const T = B3.tune, S = T.SWING, seed = +SEED, r = B3.rng.create(seed), b = fs.readFileSync(I), a = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = a.length / W, out = new Float32Array(n * V), nr = T.releaseOf(50, 50, 0), J = S.bat;
const cum = []; let c = 0, hid = 0; for (const h of D.hit) cum.push(c += h.n); const pick = () => { const u = r.next() * c; let l = 0, m = cum.length - 1; while (l < m) { const k = (l + m) >> 1; if (cum[k] > u) m = k; else l = k + 1; } hid = l; return D.hit[l].bat; };
const lsd = Math.sqrt(D.hit.reduce((s, h) => s + h.n * (h.bat.timingLean || 0) ** 2, 0) / c), stand = D.hit.map((h, i) => -0.49 * (h.bat.timingLean || 0) / lsd + 0.87 * B3.rng.create('stand' + i).normal(0, 1));
const knots = (xs, ys, x) => { if (x <= xs[0]) return ys[0]; const m = xs.length - 1; if (x >= xs[m]) return ys[m]; let i = 1; while (xs[i] < x) i++; return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]); }, clamp = (x, l, h) => Math.max(l, Math.min(h, x));
const g = { rng: r, half: 0, balls: 0, strikes: 0, airZ: 0, park: null, teams: [{ lineup: ['b'], spot: 0, inp: { b: null } }, { pitcher: 'p', inp: { p: null, c: { fld: { framing: 0 } } }, byPos: { C: 'c' }, live: { p: null } }] };
let turned = 0; const nm = r.normal.bind(r); r.normal = (m, s) => { const x = nm(m, s); if (J && s === J.sd) turned = x; return x; };
const camR = B3.rng.create('camera' + seed);
for (let i = 0; i < n; i++) {
  r.load(B3.rng.create(seed + ':' + i).save());
  const o = i * W, t = TY[a[o]], v = a[o + 1], ext = a[o + 11] > 4 ? a[o + 11] : nr.ext, h = pick(), q = D.pit[t][Math.floor(r.next() * D.pit[t].length)], L = a[o + 9] === 1 ? 'R' : 'L', PL = a[o + 10] === 1 ? 'R' : 'L';
  g.balls = a[o + 7]; g.strikes = a[o + 8]; g.teams[0].inp.b = { bats: L, bat: h }; g.teams[1].inp.p = T.inputs({ throws: PL }, { pit: { velo: a[o + 2], usual: v + a[o + 13], perc: (60.5 - nr.ext) / (60.5 - ext), ext: ext, soft: D.soft, relief: false } }); if (g.teams[1].inp.p.pit.usual !== v + a[o + 13]) throw new Error('pit.usual lost on the way in'); g.teams[1].live.p = { seen: { b: a[o + 12] }, day: 0, pitches: 0 };
  const p = { type: t, speed: v, x: a[o + 3], z: a[o + 4], hx: a[o + 5], vz: a[o + 6], move: q[0], shape: q[1], dvaa: q[2], fade: 0, ext: ext, throws: PL, vaa: 0, rx: a[o + 14] }, D0 = 60.5 - ext - 17 / 12, A = T.PITCH.approach, v0 = v * 5280 / 3600, sh = T.PITCH.avgSpeedShare, tt = D0 / (v0 * sh), tb = tt * Math.min(1, (A.breakFt - A.frontFt) / D0), az = -A.g + 2 * (p.vz / 12) / (tb * tb); p.vaa = Math.atan(((p.z - nr.relZ) / tt + 0.5 * az * tt) / (v0 * (2 * sh - 1))) * 180 / Math.PI;
  p.read = r.chance(B3.pitch.expect(g, p).rec);
  nm(0, 1);   // the bench asks today's cpuTiming first and throws its answer away: one draw
  const tm = B3.pitch.cpuTiming(g, p), e = B3.pitch.resolve(g, p, { swing: true, timing: tm }), k = e.contact, ins = L === 'R' ? -p.x : p.x, dep = knots(S.depthMap.tm, S.depthMap.depth, tm), Q = S.along.reach;
  const f = 30 + (dep - 30) * Q.share * Math.pow(86 / v, Q.pow) + Q.inside * ins - S.hit.back - Q.low * S.hit.deep[t] * clamp(p.z - 2.4, -1.2, 1.2), m = t === 'FF' || t === 'SI' ? 0 : t === 'FC' ? 1 : 2, turn = 1 + J.side[m] * clamp(ins, -1.5, 1.5) + J.high[m] * clamp(p.z - 2.4, -1.5, 1.5);
  const cd = camR.normal(0, 1) * 3.8, cc = camR.normal(0, 1) * 3.6, ad = J.per * turn * Math.pow(v / 88, J.fast) * (f - S.dir.at) + J.foot * ins + J.up * (p.z - 2.4) + J.mean + knots(J.rise.x, J.rise.y, p.vz) - J.lean * (h.timingLean || 0) + turned; let land = NaN;
  if (k) { const Dn = S.steer.turn; let j = 1; while (j < Dn.la.length - 1 && Dn.la[j] < k.la) j++; const y = clamp((k.la - Dn.la[j - 1]) / (Dn.la[j] - Dn.la[j - 1]), 0, 1), T1 = Dn.by[j - 1] + y * (Dn.by[j] - Dn.by[j - 1]), u = (k.pull - Dn.at) / Dn.W; land = k.pull + T1 * u / Math.sqrt(1 + u * u); }
  out.set([e.r === 'S' ? 0 : k ? (Math.abs(land) > 45 ? 2 : 3) : 1, f + 3.1 * stand[hid], ad + cd, k ? k.aa + cc : NaN, k ? k.la : e.la === undefined ? NaN : e.la, k ? k.ev : e.ev === undefined ? NaN : e.ev, tm, land, e.bat, e.off, hid], i * V);
}
fs.writeFileSync(O, Buffer.from(out.buffer));
