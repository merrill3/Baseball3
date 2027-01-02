// A hook for B3_TWEAK (read-only on the repository): plays the base arm (LEVERS) and, on every ball in play, replays the same ball from the same
// random state under other values of ERR.bases, then compares. The game goes on from the base arm's play, so the checksum must be the base arm's.
//   ALT=<json file holding the full ERR.bases>  (y6's)
const fs = require('fs'), path = require('path');
const REPO = '/home/user/Baseball3';
const OUT = process.env.SEP_OUT || path.join(__dirname, 'sep-out.json');
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'];
const OF = { LF: 1, CF: 1, RF: 1 };
const stat = { balls: 0, E: 0, byKind: {}, bad: [], nonE_diff: 0, sameByChance: {} };
process.on('exit', () => fs.writeFileSync(OUT, JSON.stringify(stat, null, 1)));
module.exports = function (B3) {
  require(path.join(REPO, 'tools/lib/audit/r24arch/tweak.js'))(B3);
  const FULL = JSON.parse(fs.readFileSync(process.env.ALT, 'utf8'));
  const BASE = B3.tune.ERR.bases; // the base arm's (null for joined3)
  const was = B3.ball.inPlay;
  const str = (p, g) => JSON.stringify(p) + '|' + g.rng.save().join();
  const kindOf = (p) => {
    const ev = p.script.events;
    if (!ev.some((e) => e.e === 'field')) return OF[p.fielder] ? 'dropOut' : 'dropIn';
    if (ev.some((e) => e.e === 'error' && e.miss)) return 'catch';
    const fl = ev.find((e) => e.e === 'field'), er = ev.find((e) => e.e === 'error');
    if (er.t === fl.t) return ev.some((e) => e.e === 'throw') ? 'fumble' : 'fumble0'; // fumble: the misplay scored an error (a throw follows); fumble0: the fumble itself
    return 'wild';
  };
  B3.ball.inPlay = function (g, c, go) {
    const s0 = g.rng.save(), L0 = c.L, gs = JSON.stringify([g.bases, g.outs, g.score, g.inning]);
    const run = (bases) => { g.rng.load(s0); c.L = L0; B3.tune.ERR.bases = bases; const p = was(g, c, go); return { p: p, s: str(p, g) }; };
    const all = run(FULL);
    let extra = null;
    if (all.p.code === 'E') {
      extra = {};
      for (const K of KINDS) {
        const only = {}; only[K] = FULL[K];
        const not = {}; for (const k of KINDS) if (k !== K) not[k] = FULL[k];
        extra[K] = { only: run(only).s, not: run(not).s };
      }
    }
    const base = run(BASE); // last: the game goes on from here
    B3.tune.ERR.bases = BASE;
    if (JSON.stringify([g.bases, g.outs, g.score, g.inning]) !== gs) stat.bad.push({ what: 'inPlay changed the game', ball: stat.balls });
    stat.balls++;
    if (base.p.code !== all.p.code) stat.bad.push({ what: 'code differs', base: base.p.code, all: all.p.code });
    if (base.p.code !== 'E') { if (base.s !== all.s) { stat.nonE_diff++; if (stat.bad.length < 50) stat.bad.push({ what: 'a play that is no error differs under the full lever', code: base.p.code, bb: base.p.bb, f: base.p.fielder }); } return base.p; }
    stat.E++;
    const k0 = kindOf(base.p), k = k0 === 'fumble0' ? 'fumble' : k0, B = stat.byKind[k0] = stat.byKind[k0] || { n: 0, fullSameAsNull: 0, onlyOK: 0, notOK: 0, otherOnlyOK: 0, otherNotOK: 0 };
    B.n++;
    if (all.s === base.s) B.fullSameAsNull++;
    for (const K of KINDS) {
      const x = extra[K];
      if (K === k) {
        if (x.only === all.s) B.onlyOK++; else stat.bad.push({ what: 'kind alone differs from the full lever', kind: k });
        if (x.not === base.s) B.notOK++; else stat.bad.push({ what: 'kind left out does not play as the base arm', kind: k, f: base.p.fielder, bb: base.p.bb });
      } else {
        if (x.only === base.s) B.otherOnlyOK++; else stat.bad.push({ what: 'another kind\'s row changed this play', kind: k, row: K, f: base.p.fielder, bb: base.p.bb });
        if (x.not === all.s) B.otherNotOK++; else stat.bad.push({ what: 'leaving another kind out changed this play', kind: k, row: K });
      }
    }
    return base.p;
  };
};
