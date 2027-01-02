// 7b2y3d4 (753): rec747.js as it stands, plus, for EVERY game played: the game checker's problems (gamecheck.js, as gametest.js counts them), the endings drawn and the steal errors by class (the logic of r24-q751/code/rec.js). Draws nothing. Writes OUT's name + .g3 (counts only)
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  require('../r24-07b2y3d2/rec747.js')(B3);
  if (!process.env.OUT) return;
  const { check, limitCheck } = require(path.join(process.cwd(), 'tools/lib/gamecheck.js'));
  const C = { games: {}, problems: 0, badGames: 0, kinds: {}, sq: {}, n: 0, walk: 0, draws: {}, mis: {}, den: {}, err: {} }, sim = B3.game.sim, inc = (o, k) => { o[k] = (o[k] || 0) + 1; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'g3'), JSON.stringify(C)));
  B3.game.sim = function (opts) {
    const was = [B3.REC, B3.GQ], R = B3.REC = { draw: [], st: [] }, Q = B3.GQ = {}; const g = sim.apply(this, arguments); B3.REC = was[0]; B3.GQ = was[1];
    inc(C.games, opts.type); const p = check(g, B3).problems.concat(limitCheck(g, B3)); C.problems += p.length; if (p.length) C.badGames++; for (const x of p) inc(C.kinds, String(x).replace(/[0-9]+/g, '#').slice(0, 60));
    if (opts.type === 'regular') for (const k in Q) C.sq[k] = (C.sq[k] || 0) + Q[k];
    const log = g.log, EB = B3.tune.ERR.bases;
    for (const d of R.draw) {
      C.n++; const kind = Object.keys(EB).find((k) => EB[k] === d.W); if (!kind) { inc(C.mis, 'no-kind'); continue; }
      inc(C.draws, [kind, d.o, d.s, d.k].join('|'));
      let j = d.at; while (j < log.length && log[j].e !== 'pa') j++; const pa = log[j];
      if (!pa || pa.res !== 'E') { inc(C.mis, 'pa-not-E:' + kind); continue; }
      if (g.walkoff && j >= log.length - 3) { C.walk++; continue; }
      const e = EB[kind][d.o][d.s][d.k], on = [0, 0, 0]; let r = 0; for (let i = 1; i < 5; i++) if (e[i] === 4) r++; else if (e[i] !== null) on[e[i] - 1]++;
      if (on.join('') + r !== pa.bs.map((x) => (x ? 1 : 0)).join('') + pa.sc.length) inc(C.mis, 'log-not-the-drawn:' + kind); else if (e[1] < 4 && pa.bs[e[1] - 1] !== pa.b) inc(C.mis, 'batter-not-where-drawn:' + kind);
    }
    for (const s of R.st) { const key = s.cls + '|bar' + s.bar + '|live' + s.live, nx = log[s.at]; inc(C.den, key); if (nx && nx.e === 'sbe') inc(C.err, key); }
    return g; };
};
