// A season's pitch choice as MLB's is read (R2.4 step 4): by batter's side, count, runners and time through the order. season.js stores it as
// "choice" in a season's file. Pitcher-seasons of 300+ pitches, a pitch owned at 3 % or more, as r24-02/part4.py.
//   O, E: [type][side x 12 + balls x 3 + strikes]  the owners' pitches there, and their pitches there x their own season use (ratio = O / E)
//   Os, Es   the same with each side counted as often as MLB's right- and left-handers face it (OPP): our batters are of the other side less often, and a season
//          use over other matchups can't have MLB's ratios (r24-04/fork.md 9)
//   risp   fastballs with a runner on second or third less bases empty, within pitcher, side and count, points (r24-02/checks.py)
//   tto2, tto3   fastballs the 2nd and the 3rd or later time through less the 1st, start outings, side and count held, points (part4.py)
//   put: { whiff | rated: { two, before, n } }   the factor on a pitcher's best pitch over what type, side and count say (r24arch/putaway):
//                best by this season's whiffs above its type's mean (60+ swings, 5 %+ use), or as the game rates it
//   best   { pitcher: type } by whiffs, so another season of the same league can use it as "last season" (put.last)
//   byTime { 1, 2, 3: { pa, woba, k } } start outings, by time through the order
// watch(B3) goes into the engine's sandbox before the season; read(rows, W, ...) after it. rows and the notes are in one order (align 0).
'use strict';
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
function watch(B3) {
  const W = { cur: [], all: [], pull: {}, best: {}, relief: {} }, thr = B3.pitch.throw, sim = B3.game.sim;
  B3.pitch.throw = function (g) {
    const f = g.teams[1 - g.half], id = f.pitcher, w = B3.pitch.who(g), b = g.bases, p = f.inp[id].pit;
    W.cur.push((b[1] || b[2] ? 2 : b[0] ? 1 : 0) + 4 * (f.used[0] === id ? Math.min(3, w.seen + 1) : 0) + 16 * (w.bats !== w.throws ? 1 : 0));
    if (!W.pull[id]) {
      W.pull[id] = {}; W.best[id] = p.putAway; W.relief[id] = p.relief;
      for (const t of f.players[id].pitches) W.pull[id][t] = B3.ratings.usePull(t, B3.tune.moveExpect(t, p.q[t] || 0, p.spin, p.resid[t]), p.resid[t] && p.resid[t].u);
    }
    return thr.apply(this, arguments);
  };
  B3.game.sim = function (o) { W.cur = []; const g = sim.apply(this, arguments); if (o.type === 'regular') for (const x of W.cur) W.all.push(x); W.cur = []; return g; };
  return W;
}
const OPP = { R: 0.5131, L: 0.6925 }; // MLB 2024-26's share of pitches to a batter of the other side, by the pitcher's hand (r24-04/mlbread.py)
const zero = (n) => new Float64Array(n), sum = (a) => a.reduce((x, y) => x + y, 0);

// The factor k on one pitch's weight that makes its expected use the seen one: units of [N, p, n]
function factor(list) {
  if (!list.length) return null;
  let n = 0, lo = 0.1, hi = 10; for (const x of list) n += x[2];
  for (let i = 0; i < 40; i++) { const k = Math.sqrt(lo * hi); let s = 0; for (const x of list) s += x[0] * k * x[1] / (k * x[1] + 1 - x[1]); if (s < n) lo = k; else hi = k; }
  return Math.sqrt(lo * hi);
}

function read(rows, W, WT, last) {
  if (W.all.length !== rows.length) throw new Error('choice: ' + W.all.length + ' notes for ' + rows.length + ' pitches');
  const ids = [], at = {}, ti = {}; T.forEach((t, i) => { ti[t] = i; });
  const R = rows.map((r, i) => { if (at[r.pid] === undefined) { at[r.pid] = ids.length; ids.push(r.pid); } const x = W.all[i], c = r.c.split('-'); return { u: at[r.pid], t: ti[r.type], c: 12 * (x >> 4) + 3 * +c[0] + +c[1], on: x & 3, tto: (x >> 2) & 3, r }; });
  const U = ids.length, C = Array.from({ length: U }, () => Array.from({ length: 24 }, () => zero(8))), N = Array.from({ length: U }, () => zero(24)), n = zero(U), own = Array.from({ length: U }, () => zero(8)), bf = zero(U);
  for (const x of R) { C[x.u][x.c][x.t]++; N[x.u][x.c]++; n[x.u]++; own[x.u][x.t]++; bf[x.u] += x.r.pa; }
  for (let u = 0; u < U; u++) for (let t = 0; t < 8; t++) own[u][t] /= n[u];
  const q = (u) => n[u] >= 300, O = T.map(() => zero(24)), E = T.map(() => zero(24)), O2 = T.map(() => zero(24)), E2 = T.map(() => zero(24));
  for (let u = 0; u < U; u++) if (q(u)) for (let c = 0; c < 24; c++) for (let t = 0; t < 8; t++) if (own[u][t] > 0) { // O2, E2: every pitch thrown at all, as putaway.py
    O2[t][c] += C[u][c][t]; E2[t][c] += N[u][c] * own[u][t]; if (own[u][t] >= 0.03) { O[t][c] += C[u][c][t]; E[t][c] += N[u][c] * own[u][t]; } }
  const hand = ids.map(() => 'R'), side = { R: [0, 0], L: [0, 0] }; for (const x of R) hand[x.u] = x.r.throws === 'L' ? 'L' : 'R';
  for (let u = 0; u < U; u++) for (let c = 0; c < 24; c++) side[hand[u]][c >= 12 ? 1 : 0] += N[u][c];
  const all = (h) => side[h][0] + side[h][1], ws = {}, Os = T.map(() => zero(24)), Es = T.map(() => zero(24)); for (const h of ['R', 'L']) ws[h] = all(h) ? [(1 - OPP[h]) * all(h) / side[h][0], OPP[h] * all(h) / side[h][1]] : [1, 1];
  for (let u = 0; u < U; u++) if (q(u)) { let nn = 0; const v = ws[hand[u]], o = zero(8); for (let c = 0; c < 24; c++) { const w = v[c >= 12 ? 1 : 0]; nn += w * N[u][c]; for (let t = 0; t < 8; t++) o[t] += w * C[u][c][t]; }
    for (let c = 0; c < 24; c++) for (let t = 0; t < 8; t++) if (own[u][t] >= 0.03) { const w = v[c >= 12 ? 1 : 0]; Os[t][c] += w * C[u][c][t]; Es[t][c] += w * N[u][c] * o[t] / nn; } }
  const expect = (O, E) => { const m = []; for (let u = 0; u < U; u++) { m.push([]); if (q(u)) for (let c = 0; c < 24; c++) { const w = T.map((_, t) => (own[u][t] > 0 && E[t][c] > 0 ? own[u][t] * O[t][c] / E[t][c] : 0)), s = sum(w); m[u].push(w.map((x) => x / s)); } } return m; };
  // Runners: every pitcher of 250+ batters
  const cell = {}; for (const x of R) if (bf[x.u] >= 250 && x.on !== 1) { const k = x.u * 24 + x.c, a = cell[k] || (cell[k] = [0, 0, 0, 0]), i = x.on === 2 ? 0 : 2; a[i]++; if (x.t < 3) a[i + 1]++; }
  let num = 0, den = 0; for (const k in cell) { const a = cell[k]; if (a[0] && a[2]) { const w = a[0] * a[2] / (a[0] + a[2]); den += w; num += w * (a[1] / a[0] - a[3] / a[2]); } }
  // Times through: the fastballs seen less expected
  const P = expect(O, E), s = [0, 0, 0, 0], m = [0, 0, 0, 0];
  for (const x of R) if (x.tto && q(x.u) && (own[x.u][0] >= 0.03 || own[x.u][1] >= 0.03 || own[x.u][2] >= 0.03)) { const p = P[x.u][x.c]; s[x.tto] += (x.t < 3 ? 1 : 0) - p[0] - p[1] - p[2]; m[x.tto]++; }
  const tto = (k) => 100 * (s[k] / m[k] - s[1] / m[1]);
  // The best pitch
  const sw = Array.from({ length: U }, () => T.map(() => [0, 0, 0])), tot = {};
  for (const x of R) if (x.r.swing) { const k = x.t * 2 + (x.c >= 12 ? 1 : 0), a = tot[k] || (tot[k] = [0, 0]); a[0]++; a[1] += x.r.whiff; }
  for (const x of R) if (x.r.swing) { const a = tot[x.t * 2 + (x.c >= 12 ? 1 : 0)], b = sw[x.u][x.t]; b[0]++; b[1] += x.r.whiff; b[2] += a[1] / a[0]; }
  const best = {}, pick = {}; for (let u = 0; u < U; u++) {
    const v = T.map((_, t) => (sw[u][t][0] >= 60 ? (sw[u][t][1] - sw[u][t][2]) / sw[u][t][0] : null)), top = (use) => { const l = T.map((_, t) => t).filter((t) => v[t] !== null && (!use || own[u][t] >= 0.05)); return l.length >= 2 ? l.sort((a, b) => v[b] - v[a])[0] : undefined; };
    best[ids[u]] = v; pick[u] = q(u) ? top(true) : undefined;
  }
  const P2 = expect(O2, E2), put = (of) => { const two = [], before = []; let k = 0; for (let u = 0; u < U; u++) { const t = q(u) ? of(u) : undefined; if (t === undefined || !(own[u][t] > 0)) continue; k++; for (let c = 0; c < 24; c++) if (N[u][c]) (c % 3 === 2 ? two : before).push([N[u][c], P2[u][c][t], C[u][c][t]]); } return { two: factor(two), before: factor(before), n: k }; };
  const flat = (M) => M.map((x) => Array.from(x, (y) => +y.toFixed(1))), out = { O: flat(O), E: flat(E), Os: flat(Os), Es: flat(Es), opp: 100 * (side.R[1] + side.L[1]) / (all('R') + all('L')), oppR: 100 * side.R[1] / all('R'), oppL: 100 * side.L[1] / all('L'), left: 100 * all('L') / (all('R') + all('L')), risp: 100 * num / den, tto2: tto(2), tto3: tto(3), put: { whiff: put((u) => pick[u]), rated: put((u) => ti[W.best[ids[u]]]) }, byTime: {} };
  if (last) out.put.last = put((u) => { const v = last[ids[u]]; if (!v) return undefined; const l = T.map((_, t) => t).filter((t) => v[t] !== null && own[u][t] >= 0.05); return l.length >= 2 ? l.sort((a, b) => v[b] - v[a])[0] : undefined; });
  const bt = {}; for (const x of R) if (x.tto && x.r.pa && x.r.evt !== 'sac_bunt' && x.r.evt !== 'catcher_interf') { const b = bt[x.tto] || (bt[x.tto] = [0, 0, 0]); b[0]++; b[1] += WT[x.r.evt] || 0; b[2] += x.r.k; }
  for (const k in bt) out.byTime[k] = { pa: bt[k][0], woba: bt[k][1] / bt[k][0], k: 100 * bt[k][2] / bt[k][0] };
  return { out, best, dump: () => ({ ids, units: ids.map((id) => ({ id, pull: W.pull[id], best: W.best[id], relief: W.relief[id] })), bytes: Buffer.concat(R.map((x) => Buffer.from([x.u & 255, x.u >> 8, x.t, x.c, x.on + 4 * x.tto, x.r.swing + 2 * x.r.whiff]))) }) };
}
module.exports = { watch, read, factor, T };
