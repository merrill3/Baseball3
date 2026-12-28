// 7b2g1b part 2.8, the bench: MLB's swings (bench.py's file: one f32 row a swing) through our own swing, B3.pitch.resolve as it is in js/, with levers and with the timing drawn here. No season, nothing in js/ changed.
//   node bench.js IN.f32 OUT.f32 SETUP.json      SETUP: { levers: {..}, time: null (the game's own cpuTiming) or { .. } (door B's, below), seed }
//   IN: type, mph, his four-seamer, x, z, hx, vz, balls, strikes, right-handed batter, right-handed pitcher, extension, times seen, gap to his fastballs (14 wide). OUT: result (0 missed 1 glanced 2 past a line 3 fair), place, direction and climb of the bat, launch, speed, timing, where it lands, bat speed, off (10 wide)
const fs = require('fs'), B3 = require('../../load.js').loadCore(), [I, O, SF] = process.argv.slice(2), Q = JSON.parse(fs.readFileSync(SF)), D = JSON.parse(fs.readFileSync('/root/w/dump.json')), TY = 'FF SI FC SL ST CU CH FS'.split(' '), W = 14, V = 10;
process.env.LEVERS = JSON.stringify(Q.levers || {}); require('../r24arch/tweak.js')(B3); const T = B3.tune, S = T.SWING, C = S.steer, r = B3.rng.create ? B3.rng.create(Q.seed || 7) : B3.rng(Q.seed || 7), b = fs.readFileSync(I), a = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = a.length / W, out = new Float32Array(n * V);
const cum = []; let c = 0; for (const h of D.hit) cum.push(c += h.n); const pick = () => { const u = r.next() * c; let l = 0, m = cum.length - 1; while (l < m) { const k = (l + m) >> 1; if (cum[k] > u) m = k; else l = k + 1; } return D.hit[l].bat; };
const knots = (xs, ys, x) => { if (x <= xs[0]) return ys[0]; const m = xs.length - 1; if (x >= xs[m]) return ys[m]; let i = 1; while (xs[i] < x) i++; return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]); };
const unread = (g, w, p) => { const e = p.read === undefined ? 1 : p.read ? 0 : 1; return e; }, st = { b: {}, p: {} };
const g = { rng: r, half: 0, balls: 0, strikes: 0, airZ: 0, park: null, teams: [{ lineup: ['b'], spot: 0, inp: { b: null } }, { pitcher: 'p', inp: { p: null, c: { fld: { framing: 0 } } }, byPos: { C: 'c' }, live: { p: null } }] };
const nr = T.releaseOf(50, 50, 0), B = Q.time;
for (let i = 0; i < n; i++) {
  const o = i * W, t = TY[a[o]], v = a[o + 1], ext = a[o + 11] > 4 ? a[o + 11] : nr.ext, perc = (60.5 - nr.ext) / (60.5 - ext), h = pick(), q = D.pit[t][Math.floor(r.next() * D.pit[t].length)], L = a[o + 9] === 1 ? 'R' : 'L', PL = a[o + 10] === 1 ? 'R' : 'L';
  g.balls = a[o + 7]; g.strikes = a[o + 8]; g.teams[0].inp.b = { bats: L, bat: h }; g.teams[1].inp.p = { throws: PL, pit: { velo: a[o + 2], perc: perc, ext: ext, soft: D.soft, relief: false } }; g.teams[1].live.p = { seen: { b: a[o + 12] }, day: 0, pitches: 0 };
  const p = { type: t, speed: v, x: a[o + 3], z: a[o + 4], hx: a[o + 5], vz: a[o + 6], move: q[0], shape: q[1], dvaa: q[2], fade: 0, ext: ext, throws: PL, vaa: 0 }; const m = PL === 'L' ? -1 : 1, D0 = 60.5 - ext - 17 / 12, A = T.PITCH.approach, v0 = v * 5280 / 3600, sh = T.PITCH.avgSpeedShare, tt = D0 / (v0 * sh), tb = tt * Math.min(1, (A.breakFt - A.frontFt) / D0), az = -A.g + 2 * (p.vz / 12) / (tb * tb); p.vaa = Math.atan(((p.z - nr.relZ) / tt + 0.5 * az * tt) / (v0 * (2 * sh - 1))) * 180 / Math.PI;
  p.read = r.chance(B3.pitch.expect(g, p).rec);
  let tm = B3.pitch.cpuTiming(g, p);
  if (B) {   // door B: one timing error, set against his fastballs. gap: mph under them; the middle by knots of the gap (ms early), his own lateness at speed and lean as the game has them, the count; the spread by knots of the gap, his timingSd over the average's; an unread pitch is `more` ms earlier a mph
    const G = a[o + 13], M = T.TIMING, ls = (x) => M.latePerMph * M.lateSoft * (x / M.lateSoft > 30 ? x / M.lateSoft : Math.log(1 + Math.exp(x / M.lateSoft))), la = ls(v * perc - h.timingTop) - M.gearUp * ls(a[o + 2] * perc - h.timingTop), l0 = ls(a[o + 2] * perc - 92) * (1 - M.gearUp), un = p.read ? 0 : 1;
    const sd = knots(B.g, B.sd, G) * h.timingSd * (h.timingCons || 1) / T.BAT.timingSd * Math.pow(T.PITCH.familiar.timingSd, T.PITCH.familiar.points * a[o + 12]);
    tm = knots(B.g, B.mid, G) + (B.late || 0) * la - (B.more || 0) * (un - 0.5) * Math.max(0, G) + (h.timingLean || 0) + (B.count === undefined ? 1 : B.count) * M.wait[Math.min(g.balls, 3)][Math.min(g.strikes, 2)] + r.normal(0, sd);
    if (B.at) { S.mistime.at = [knots(B.g, B.at, G), knots(B.g, B.at, G)]; S.mistime.cost = tm < S.mistime.at[0] ? [knots(B.g, B.early, G), knots(B.g, B.early, G)] : [knots(B.g, B.lateCost, G), knots(B.g, B.lateCost, G)]; }
  }
  const e = B3.pitch.resolve(g, p, { swing: true, timing: tm }), k = e.contact, ins = L === 'R' ? -p.x : p.x, dep = knots(S.depthMap.tm, S.depthMap.depth, tm), R = S.along.reach, J = S.bat;
  const f = 30 + (dep - 30) * R.share * Math.pow(86 / v, R.pow) + R.inside * ins - S.hit.back - R.low * S.hit.deep[t] * Math.max(-1.2, Math.min(1.2, p.z - 2.4)); let land = NaN, ad = C.per * (f - S.dir.at) + C.foot * ins + C.mean;
  if (k) { const Dn = C.turn; let j = 1; while (j < Dn.la.length - 1 && Dn.la[j] < k.la) j++; const y = Math.max(0, Math.min(1, (k.la - Dn.la[j - 1]) / (Dn.la[j] - Dn.la[j - 1]))), T1 = Dn.by[j - 1] + y * (Dn.by[j] - Dn.by[j - 1]), u = (k.pull - Dn.at) / Dn.W; land = k.pull + T1 * u / Math.sqrt(1 + u * u); }
  out.set([e.r === 'S' ? 0 : k ? (Math.abs(land) > 45 ? 2 : 3) : 1, f, ad, k ? k.aa : NaN, k ? k.la : e.la === undefined ? NaN : e.la, k ? k.ev : e.ev === undefined ? NaN : e.ev, tm, land, e.bat, e.off], i * V);
}
fs.writeFileSync(O, Buffer.from(out.buffer));
