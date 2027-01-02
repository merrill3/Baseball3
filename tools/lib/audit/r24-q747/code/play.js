// Plays gametest's games (same MIX and seeds) on the instrumented copy; counts only. node play.js games seed [mix=1]
const path = require('path'), R = process.cwd();
const { loadCore } = require(R + '/tools/lib/load');
const { ratedPair } = require(R + '/tools/lib/testteams');
const { check, limitCheck } = require(R + '/tools/lib/gamecheck');
const fs = require('fs');
const MIX = [{ type: 'regular' }, { type: 'spring' }, { type: 'postseason' }, { type: 'quick', innings: 9 }, { type: 'quick', innings: 3 }, { type: 'quick', innings: 1 }];
function fnv(str, h) { for (let i = 0; i < str.length; i++) h = Math.imul(h ^ str.charCodeAt(i), 0x01000193) >>> 0; return h; }
const games = +process.argv[2], seed = process.argv[3], mix = process.argv[4] !== '0';
const B3 = loadCore(), EB = B3.tune.ERR.bases, SE = B3.tune.ERR.steal;
const KIND = new Map(); if (EB) for (const k in EB) KIND.set(EB[k], k);
let hash = 0x811c9dc5, problems = 0;
const C = { draws: {}, mismatch: {}, walkoffDraw: 0, paNotE: 0, steal: {}, who: {}, nb: {}, sbeNoLever: 0, pasE: 0, drawsTotal: 0, fl: {} };
const inc = (o, k, n) => { o[k] = (o[k] || 0) + (n === undefined ? 1 : n); };
for (let n = 0; n < games; n++) {
  const m = mix ? MIX[n % MIX.length] : MIX[0];
  B3.LO = []; B3.SC = [];
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), m, { rng: B3.rng.create(seed + ':' + n) }));
  problems += check(g, B3).problems.length + limitCheck(g, B3).length;
  hash = fnv(JSON.stringify(g.log), hash);
  const log = g.log;
  for (const d of B3.LO) {
    if (d.g !== g) { inc(C.mismatch, 'other-game'); continue; }
    const kind = KIND.get(d.W); C.drawsTotal++;
    inc(C.draws, [kind, d.o, d.s, d.k].join('|'));
    let j = d.at; while (j < log.length && log[j].e !== 'pa') j++;
    const pa = log[j];
    if (!pa) { inc(C.mismatch, 'no-pa'); continue; }
    if (pa.res !== 'E') { inc(C.mismatch, 'pa-not-E:' + kind); continue; }
    const end = EB[kind][d.o][d.s][d.k], want = [null, null, null]; let runs = 0;
    const who = [pa.b].concat(d.ids);
    for (let i = 0; i < 4; i++) { const e = end[i + 1]; if (e === null) { if (i > 0 && d.ids[i - 1]) inc(C.mismatch, 'null-for-runner'); continue; } if (i > 0 && !d.ids[i - 1]) { inc(C.mismatch, 'end-for-nobody'); continue; } if (e === 4) runs++; else want[e - 1] = who[i]; }
    const walk = g.walkoff && j >= log.length - 3;
    if (walk) { C.walkoffDraw++; continue; }
    if (pa.bs.join() !== want.join()) inc(C.mismatch, 'bases:' + kind);
    if (pa.sc.length !== runs) inc(C.mismatch, 'runs:' + kind);
    if (pa.out !== 0) inc(C.mismatch, 'outs:' + kind);
    if (pa.rbi) inc(C.mismatch, 'rbi:' + kind);
    if (pa.sc.some((x) => x.er)) inc(C.mismatch, 'earned-run-flag:' + kind, pa.sc.filter((x) => x.er).length);
    inc(C.fl, kind + '|' + pa.fl + '|' + pa.bb);
  }
  for (const e of log) if (e.e === 'pa' && e.res === 'E') C.pasE++;
  for (const c of B3.SC) inc(C.steal, 'den|from' + c[0] + '|third' + c[1] + '|handedEarly' + c[2] + '|live' + c[3]);
  // steals: every made steal's throw (lead runner), by class; errors by class, who, n
  for (let i = 0; i < log.length; i++) {
    const e = log[i];
    if (e.e === 'sb') {
      // lead runner = first sb of a run of sb events
      if (i > 0 && log[i - 1].e === 'sb') continue;
      // bases after the steal(s): reconstruct from the following event if sbe, else unknown -> use tracker below
      let j = i; while (j + 1 < log.length && log[j + 1].e === 'sb') j++;
      const nx = log[j + 1];
      inc(C.steal, 'sb-lead-from' + e.from);
      if (nx && nx.e === 'sbe') {
        const k = nx.bs.indexOf(nx.r), cls = k === 2 ? 2 : nx.bs[2] ? 1 : 0;
        inc(C.steal, 'err-class' + cls);
        if (nx.n === undefined) C.sbeNoLever++;
        inc(C.who, cls + '|' + nx.pos); inc(C.nb, cls + '|n' + nx.n + '|sc' + nx.sc.length);
        if (nx.r !== e.r) inc(C.mismatch, 'sbe-not-lead');
      }
    }
  }
}
// made steals of second by third taken: need bases; recount with a tracker through bs fields is heavy -> use B3 hook instead (see C.den)
console.log(JSON.stringify({ games, seed, hash: hash.toString(16).padStart(8, '0'), problems, drawsTotal: C.drawsTotal, pasE: C.pasE, walkoffDraw: C.walkoffDraw, mismatch: C.mismatch, steal: C.steal, who: C.who, nb: C.nb, sbeNoLever: C.sbeNoLever }));
if (process.env.OUTJ) fs.writeFileSync(process.env.OUTJ, JSON.stringify({ draws: C.draws, fl: C.fl, steal: C.steal, who: C.who, nb: C.nb }));
