// 7b2r7b: beside rec623.js's files, file.tag: one f32 row (26 wide) for every runner on base at a ball caught under two out, the man on first and a runner doubled off among them (rec49.js has neither). Needs build636.py's hook. Nothing is drawn.
//   COLS: play from outs occ pos dist dir speed | off(1: put out at the base he stood on) lead(1: he was the lead still on base) go end(0 out) ob(base he was put out at) | est ask m(seconds to spare as it was, at the throw made at him; nan none) at(1 thrown at first, 2 sent on) | leadgo leadend leadm past(1: the throw went behind the lead) | inn diff park code(0 FO 1 LO 2 PO 3 DP 4 else) last(1: the inning was over with the lead's out)
const fs = require('fs'), W = 26, PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CO = ['FO', 'LO', 'PO', 'DP'];
module.exports = function (B3) {
  if (B3.rec636) { require('../r24-07b2q/rec623.js')(B3); return; } B3.rec636 = 1; require('../r24-07b2q/rec623.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'tag'), 'w'), F = B3.ball, was = F.inPlay, wasT = F.tagup; let n = 0, all = [], hold = null, h49 = null, ev = [];
  const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; }, done = () => { if (hold) for (const r of hold) { if (r.length !== W) throw new Error('width ' + r.length); all.push(...r.map((x) => (x === null || x === undefined ? NaN : +x))); } hold = null; h49 = null; if (all.length > 40000) flush(); };
  process.on('exit', () => { done(); flush(); });
  B3.hook636 = (r) => { ev.push(r); }; const c49 = B3.caught49; B3.caught49 = function () { return (h49 = c49.apply(this, arguments)); };
  F.inPlay = function (g, c, st) {
    done(); n++; const T = g.teams[g.half], outs = g.outs, b = g.bases.map((x) => (x ? T.inp[x.id].run.speed : null)), occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), diff = g.score ? g.score[g.half] - g.score[1 - g.half] : NaN, inn = g.inning, park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1;
    const o = was(g, c, st); if (o.foul || outs > 1 || !occ || !o.caught || !o.meta || o.meta.catchT === undefined) return o;
    let lead = -1; for (let i = 2; i >= 0; i--) if (b[i] !== null && o.runners[i] === i + 1) { lead = i; break; } const k = CO.indexOf(o.code), at = o.meta.catchAt; hold = [];
    for (let i = 2; i >= 0; i--) if (b[i] !== null) { const off = o.runners[i] === 0; hold.push([n, i + 1, outs, occ, PO.indexOf(o.fielder) + 1, Math.hypot(at[0], at[1]), Math.atan2(at[0], at[1]) * 180 / Math.PI, b[i], off ? 1 : 0, i === lead ? 1 : 0, 0, off ? 0 : i + 1, off ? i + 1 : 0, NaN, NaN, NaN, 0, 0, lead + 1, NaN, 0, inn, diff, park, k < 0 ? 4 : k, 0]); }
    return o; };
  F.tagup = function (g, play, from) {
    ev = []; const ok = wasT(g, play, from), row = (f) => hold.find((r) => r[1] === f); if (!hold) return ok; const L = ev.find((e) => e.lead), over = !ok && g.outs + 2 === 3;
    const l = row(from); l[10] = 1; l[11] = ok ? from + 1 : 0; l[12] = ok ? 0 : from + 1; l[15] = L.m; l[16] = L.past ? 0 : 1;
    for (const e of ev) if (e.seen) { const r = row(e.from); r[13] = e.est; r[14] = e.ask; if (e.go && play.trail) { const d = play.trail[e.from - 1]; r[10] = 1; r[11] = d; r[12] = d ? 0 : e.from + 1; const q = h49 && h49.find((x) => x[1] === 1 && x[2] === e.from); if (q) { q[37] = 1; q[35] = d; } } }
    for (const e of ev) if (e.at) { const r = row(e.at); r[15] = e.m; r[16] = e.first ? 1 : 2; }
    for (const r of hold) { r[17] = 1; r[18] = l[11]; r[19] = L.m; r[20] = L.past ? 1 : 0; r[25] = over ? 1 : 0; } return ok; };
};
