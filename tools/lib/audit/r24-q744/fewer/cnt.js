// counters around the instrumented copy: per regular game, sums of the copy's site counters, the plays' codes, base states, steals. Draws nothing.
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  require(path.join(process.cwd(), 'tools/lib/audit/r24arch/tweak.js'))(B3);
  if (!process.env.OUT) return;
  const TOT = { C: {}, code: {}, st: {}, gst: {}, kind: {}, kindSt: {}, g: { games: 0, pa: 0, runs: 0, sb: 0, sbe: 0, paE: 0, fe: 0, half: 0 }, afterFirst: {}, firstKinds: {} };
  const F = B3.ball, was = F.inPlay, sim = B3.game.sim; let cur = null;
  const SITES = ['fumble', 'wild', 'catch', 'feed', 'dropOut', 'dropIn'];
  const add = (o, k, n) => { o[k] = (o[k] || 0) + (n === undefined ? 1 : n); };
  F.inPlay = function (g, c, st) {
    const q0 = B3.C744 || (B3.C744 = {}), h0 = SITES.map((k) => (q0[k] ? q0[k][2] : 0)), gb0 = q0.gb ? q0.gb[0] : 0;
    const occ = g.bases.reduce((a, r, i) => a + (r ? 1 << i : 0), 0), outs = g.outs;
    const o = was(g, c, st);
    if (!cur) return o;
    const q = B3.C744, h1 = SITES.map((k) => (q[k] ? q[k][2] : 0)), isG = (q.gb ? q.gb[0] : 0) > gb0;
    if (o.foul) { add(cur.code, 'foul' + (o.err ? 'E' : '')); return o; }
    add(cur.code, o.code); add(cur.st, occ * 3 + outs); if (isG) add(cur.gst, occ * 3 + outs);
    let kind = null; SITES.forEach((k, i) => { if (h1[i] > h0[i]) kind = k; });
    const lostOut = o.code === 'E' || (o.err && o.noOut && typeof o.err === 'object');
    if (o.code === 'E' && (kind === null || kind === 'feed')) kind = 'otherE';
    if (lostOut && kind) { add(cur.kind, kind); add(cur.kindSt, kind + ':' + (occ * 3 + outs)); if (cur.seen) add(cur.after, kind); else add(cur.first, kind); if (kind !== 'feed') cur.seen = 1; }
    else if (kind) add(cur.kind, 'site-not-lost:' + kind + ':' + o.code);
    return o; };
  B3.game.sim = function (opts) {
    const saveC = B3.C744, saveCur = cur; B3.C744 = {}; cur = { code: {}, st: {}, gst: {}, kind: {}, kindSt: {}, after: {}, first: {}, seen: 0 };
    const g = sim.apply(this, arguments), mine = cur, C = B3.C744; B3.C744 = saveC; cur = saveCur;
    if (opts.type !== 'regular') return g;
    for (const k in C) { const z = TOT.C[k] || (TOT.C[k] = [0, 0, 0]); for (let i = 0; i < 3; i++) z[i] += C[k][i]; }
    for (const k of ['code', 'st', 'gst', 'kind', 'kindSt']) for (const j in mine[k]) add(TOT[k], j, mine[k][j]);
    for (const j in mine.after) add(TOT.afterFirst, j, mine.after[j]); for (const j in mine.first) add(TOT.firstKinds, j, mine.first[j]);
    (TOT.pg || (TOT.pg = [])).push([SITES.reduce((s, k) => s + (mine.kind[k] || 0), 0), Math.round(1e4 * ['fumble', 'wild', 'catch', 'feedChain', 'dropOut', 'dropIn'].reduce((s, k) => s + (C[k] ? C[k][1] : 0), 0)), g.log.filter((e) => e.e === 'pa').length, g.score[0] + g.score[1]]);
    const G = TOT.g; G.games++; G.runs += g.score[0] + g.score[1];
    for (const e of g.log) { if (e.e === 'pa') { G.pa++; if (e.res === 'E') G.paE++; } if (e.e === 'sb') G.sb++; if (e.e === 'sbe') G.sbe++; if (e.fe) G.fe++; if (e.e === 'half') G.half++; }
    return g; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, JSON.stringify(TOT)));
};
