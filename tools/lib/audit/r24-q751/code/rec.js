// Plays gametest's games (same mix, same seeds) on my instrumented copy. Counts only.  node rec.js games seed
const R = process.cwd(), fs = require('fs');
const { loadCore } = require(R + '/tools/lib/load'), { ratedPair } = require(R + '/tools/lib/testteams'), { check, limitCheck } = require(R + '/tools/lib/gamecheck');
const MIX = [{ type: 'regular' }, { type: 'spring' }, { type: 'postseason' }, { type: 'quick', innings: 9 }, { type: 'quick', innings: 3 }, { type: 'quick', innings: 1 }];
function fnv(str, h) { for (let i = 0; i < str.length; i++) h = Math.imul(h ^ str.charCodeAt(i), 0x01000193) >>> 0; return h; }
const games = +process.argv[2], seed = process.argv[3];
const B3 = loadCore(), EB = B3.tune.ERR.bases, SE = B3.tune.ERR.steal, KIND = new Map(); for (const k in EB) KIND.set(EB[k], k);
const inc = (o, k, n) => { o[k] = (o[k] || 0) + (n === undefined ? 1 : n); };
const C = { draws: {}, mis: {}, walk: 0, n: 0, pasE: 0, fl: {}, den: {}, err: {}, who: {}, nb: {}, u: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] };
let hash = 0x811c9dc5, problems = 0;
for (let n = 0; n < games; n++) {
  B3.REC = { draw: [], st: [] };
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), MIX[n % MIX.length], { rng: B3.rng.create(seed + ':' + n) }));
  problems += check(g, B3).problems.length + limitCheck(g, B3).length; hash = fnv(JSON.stringify(g.log), hash);
  const log = g.log;
  for (const d of B3.REC.draw) {
    C.n++; const kind = KIND.get(d.W); if (!kind) { inc(C.mis, 'no-kind'); continue; }
    C.u[Math.min(9, Math.floor(d.u * 10))]++;
    let j = d.at; while (j < log.length && log[j].e !== 'pa') j++;
    const pa = log[j]; if (!pa || pa.res !== 'E') { inc(C.mis, 'pa-not-E:' + kind); continue; }
    inc(C.fl, kind + '|' + (/^[LCR]F$/.test(pa.fl) ? 'OF' : 'IF') + '|' + pa.bb);
    // the ending the LOG shows, found in the list without the engine's k: runs scored and how many ended on each base
    const list = EB[kind][d.o][d.s], walk = g.walkoff && j >= log.length - 3;
    if (walk) { C.walk++; inc(C.draws, [kind, d.o, d.s, d.k].join('|')); continue; }
    const sig = (e) => { const on = [0, 0, 0]; let r = 0; for (let i = 1; i < 5; i++) { if (e[i] === null) continue; if (e[i] === 4) r++; else on[e[i] - 1]++; } return on.join('') + r; };
    const got = pa.bs.map((x) => (x ? 1 : 0)).join('') + pa.sc.length;
    const m = []; list.forEach((e, i) => { if (sig(e) === got) m.push(i); });
    if (!m.length) { inc(C.mis, 'log-ending-not-in-list:' + kind); continue; }
    if (m.indexOf(d.k) < 0) { inc(C.mis, 'log-ending-not-the-drawn:' + kind); continue; }
    if (m.length > 1) inc(C.mis, '(note) two endings look alike in the log');
    // who stands where: batter and each runner by id
    const end = list[d.k]; if (pa.out !== 0) inc(C.mis, 'outs:' + kind); if (pa.rbi) inc(C.mis, 'rbi:' + kind);
    if (end[1] < 4 && pa.bs[end[1] - 1] !== pa.b) inc(C.mis, 'batter-not-where-drawn:' + kind);
    inc(C.draws, [kind, d.o, d.s, d.k].join('|'));
  }
  for (const e of log) if (e.e === 'pa' && e.res === 'E') C.pasE++;
  for (const s of B3.REC.st) {
    const nx = log[s.at]; // the event written right after the chance, if the throw got away
    const err = nx && nx.e === 'sbe' ? nx : null, key = s.cls + '|bar' + s.bar + '|live' + s.live;
    inc(C.den, key);
    if (err) { inc(C.err, key); const k = err.bs.indexOf(err.r), cls = k === 2 ? 2 : err.bs[2] ? 1 : 0; if (cls !== s.cls) inc(C.mis, 'steal-class'); inc(C.who, (k - 1) + '|' + err.pos);
      const wk = g.walkoff && s.at >= log.length - 3; if (k === 1) inc(C.nb, (err.bs[2] ? 'third' : 'alone') + (wk ? '-walkoff' : '') + '|' + err.n); if (err.n === undefined) inc(C.mis, 'sbe-old-form'); }
  }
  let sbe = 0; for (const e of log) if (e.e === 'sbe') sbe++; inc(C, 'sbeAll', sbe);
}
console.log(JSON.stringify({ games, seed, hash: hash.toString(16).padStart(8, '0'), problems, draws: C.n, pasE: C.pasE, walk: C.walk, mis: C.mis, sbeAll: C.sbeAll, errs: Object.values(C.err).reduce((s, x) => s + x, 0) }));
if (process.env.OUTJ) fs.writeFileSync(process.env.OUTJ, JSON.stringify(C));
