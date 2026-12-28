// 7b2g5: r24-07b2g3/rec7.js with two columns more: how steeply the pitch comes in (vaa) and the hitter's own scatter of direction. 54 wide; and how far off center it was met, share of the two radii, + under.
// Every swing our hitters take, misses too, with what set its timing. Nothing in js/ is copied or changed: it wraps B3.pitch.resolve and B3.ball.inPlay. One f32 row a swing, 47 wide; names in read.py.
//   OUT=file.f32 LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2g1m/rec.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs'), W = 54, TY = 'FF SI FC SL ST CU CH FS'.split(' ');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.rec1b) return; B3.rec1b = 1;
  const fd = fs.openSync(process.env.OUT, 'w'), buf = new Float32Array(W * 8192); let n = 0, row = null, parks = [];
  const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }, put = () => { if (row) { buf.set(row, W * n); if (++n === 8192) flush(); row = null; } };
  process.on('exit', () => { put(); flush(); fs.writeFileSync(process.env.OUT.replace(/f32$/, 'parks'), JSON.stringify(parks)); });
  const S = () => B3.tune.SWING, knots = (xs, ys, x) => { if (x <= xs[0]) return ys[0]; const m = xs.length - 1; if (x >= xs[m]) return ys[m]; let i = 1; while (xs[i] < x) i++; return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]); };
  const aim = (p, front, ins, h, turned, C) => { const J = C.bat; if (!J) return C.steer.per * (front - C.dir.at) + C.steer.foot * ins + C.steer.mean; const m = p.type === 'FF' || p.type === 'SI' ? 0 : p.type === 'FC' ? 1 : 2, cl = (x) => Math.max(-1.5, Math.min(1.5, x));
    return J.per * (1 + J.side[m] * cl(ins) + J.high[m] * cl(p.z - 2.4)) * Math.pow(p.speed / 88, J.fast) * (front - C.dir.at) + J.foot * ins + J.up * (p.z - 2.4) + J.mean + knots(J.rise.x, J.rise.y, p.vz) - J.lean * (h.timingLean || 0) + turned; };
  const cp = (x, a, b) => Math.max(a, Math.min(b, x)), climb = (p, front, ins, h, turned, bat, C) => { const J = C.bat, G = J.climb; return G.at + J.tie * turned + J.rise.climb * (p.vz - 6) + G.per * (front - 30) + G.up * (p.z - 2.55) + G.foot * ins + C.hit.own * cp(bat - h.batSpeed, -16, 8) + C.pathLA * (h.swingPath || 0) + (h.loft || 0) * C.loft - (p.shape || 0); };
  const landing = (k, C) => { const D = C.steer.turn; let j = 1; while (j < D.la.length - 1 && D.la[j] < k.la) j++; const y = Math.max(0, Math.min(1, (k.la - D.la[j - 1]) / (D.la[j] - D.la[j - 1]))), T1 = D.by[j - 1] + y * (D.by[j] - D.by[j - 1]), u = (k.pull - D.at) / D.W; return k.pull + T1 * u / Math.sqrt(1 + u * u); };
  let game = 0, lastG = null, pa = null, prev = [0, 0, 0]; const num = (id) => +String(id).replace(/\D/g, '');
  const thr = B3.pitch.throw; let hist = [];
  B3.pitch.throw = function (g, a) { const k = [g.half, g.inning, g.teams[g.half].spot, g.teams[1 - g.half].pitcher].join(); if (g !== lastG) { lastG = g; game++; pa = null; } if (k !== pa || (g.balls === 0 && g.strikes === 0)) { pa = k; hist = []; } const p = thr(g, a); prev = [hist[hist.length - 1] || 0, hist[hist.length - 2] || 0, hist.length]; hist.push(p.speed); return p; };
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, p, s) {
    const J = B3.tune.SWING.bat, nm = g.rng.normal; let turned = 0; if (J && s.swing) g.rng.normal = function (m, d) { const x = nm.call(g.rng, m, d); if (d === J.sd) turned = x; return x; };
    const Mx = res.constructor('return Math')(), as = Mx.asin; let xx = NaN; Mx.asin = (v) => { if (xx !== xx) xx = v; return as(v); }; const o = res(g, p, s); Mx.asin = as; if (J && s.swing) { if (Object.prototype.hasOwnProperty.call(g.rng, 'normal')) g.rng.normal = nm; } if (!s.swing) return o; put();
    const w = B3.pitch.who(g), T = B3.tune, C = S(), A = C.along, H = C.hit, h = w.b.bat, tm = s.timing, ins = w.bats === 'R' ? -p.x : p.x, dep = knots(C.depthMap.tm, C.depthMap.depth, tm);
    const front = 30 + (dep - 30) * A.reach.share * Math.pow(86 / p.speed, A.reach.pow) + A.reach.inside * ins - H.back - A.reach.low * H.deep[p.type] * Math.max(-1.2, Math.min(1.2, p.z - 2.4));
    const ff = w.p.pit.velo + (w.live && w.live.day ? w.live.day : 0) - T.PITCH.fade.velo * (p.fade || 0), pk = JSON.stringify(g.park && (g.park.id || g.park.name) || 0); let i = parks.indexOf(pk); if (i < 0) i = parks.push(pk) - 1;
    const bt = g.teams[g.half], c = o.contact, e = B3.pitch.expect(g, p), mv = p.move === undefined ? 1 : p.move;
    row = [num(bt.lineup[bt.spot]), num(g.teams[1 - g.half].pitcher), game, i, TY.indexOf(p.type), p.speed, ff, w.p.pit.velo, w.p.pit.perc === undefined ? 1 : w.p.pit.perc, tm, g.balls, g.strikes, ins, p.z, w.bats === 'R' ? 1 : 0, w.throws === 'R' ? 1 : 0, p.read ? 1 : 0, o.off, o.r === 'S' ? 0 : o.r === 'F' ? 1 : 3, c ? c.la : o.la === undefined ? NaN : o.la, c ? c.aa : NaN, c ? c.ev : o.ev === undefined ? NaN : o.ev, c ? c.pull : NaN, p.hx, p.vz, w.seen, h.timingSd * (h.timingCons || 1), h.timingLean || 0, h.timingTop, h.contactSd, h.swingPath || 0, front, dep, o.bat, prev[0], prev[1], prev[2], mv, e.mean, e.sd, e.own, w.p.pit.relief ? 1 : 0, g.half, p.haa || 0, aim(p, front, ins, h, turned, C), w.p.pit.usual === undefined ? w.p.pit.velo : w.p.pit.usual, c ? landing(c, C) : NaN, climb(p, front, ins, h, turned, o.bat, C), o.bat - h.batSpeed, turned, h.batSpeed, p.vaa, h.sprayNoise / T.BAT.sprayNoise, o.r === 'S' ? NaN : xx]; return o;
  };
  const was = B3.ball.inPlay; B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (row && row[18] === 3 && o.foul) row[18] = 2; return o; };   // 0 missed, 1 glanced back or away, 2 foul past a line, 3 fair
};
