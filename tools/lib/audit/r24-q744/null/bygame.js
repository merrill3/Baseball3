// One kind at a time, with plain lever values and no replay trick (read-only on the repository). Every game of gametest has its own random seed,
// so under a lever holding only kind K a game must be the base arm's game, event for event, up to its first error of kind K. Counts only.
const R = '/home/user/Baseball3', fs = require('fs');
const { loadCore } = require(R + '/tools/lib/load'), { ratedPair } = require(R + '/tools/lib/testteams'), { MIX } = require(R + '/tools/gametest.js');
const J = JSON.parse(fs.readFileSync(R + '/tools/lib/audit/r24-07b2pt1/arms/joined3.json')), Y = JSON.parse(fs.readFileSync(R + '/tools/lib/audit/r24-07b2y3d/arms/y6.json'));
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'], OF = { LF: 1, CF: 1, RF: 1 }, N = +process.argv[2] || 1000, seed = process.argv[3] || '7';
const kindOf = (p) => { const ev = p.script.events; if (!ev.some((e) => e.e === 'field')) return OF[p.fielder] ? 'dropOut' : 'dropIn'; if (ev.some((e) => e.e === 'error' && e.miss)) return 'catch';
  const fl = ev.find((e) => e.e === 'field'), er = ev.find((e) => e.e === 'error'); return er.t === fl.t ? 'fumble' : 'wild'; };
function games(levers) {
  const B3 = loadCore();
  for (const k in levers) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[z] = levers[k]; }
  if (B3.tune.moveClear) B3.tune.moveClear();
  const was = B3.ball.inPlay; let kinds;
  B3.ball.inPlay = (g, c, go) => { const p = was(g, c, go); if (p.code === 'E') kinds.push(kindOf(p)); return p; };
  const out = [];
  for (let n = 0; n < N; n++) { kinds = []; const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), MIX[n % MIX.length], { rng: B3.rng.create(seed + ':' + n) })); out.push({ ev: g.log.map((e) => JSON.stringify(e)), kinds: kinds, log: g.log }); }
  return out;
}
const base = games(J);
for (const K of KINDS.concat(['steal'])) {
  const lv = Object.assign({}, J); if (K === 'steal') lv['ERR.steal'] = Y['ERR.steal']; else { lv['ERR.bases'] = {}; lv['ERR.bases'][K] = Y['ERR.bases'][K]; }
  const alt = games(lv); const lucky = {}; let same = 0, diff = 0, ok = 0, bad = 0, sameWithK = 0, noK = 0; const why = {};
  for (let n = 0; n < N; n++) {
    const a = base[n], b = alt[n]; let i = 0; while (i < a.ev.length && i < b.ev.length && a.ev[i] === b.ev[i]) i++;
    const hasK = K === 'steal' ? a.log.some((e) => e.e === 'sb') : a.kinds.indexOf(K) >= 0;
    if (i === a.ev.length && i === b.ev.length) { same++; if (hasK) { sameWithK++; if (K !== 'steal') { const es = a.log.map((e, q) => [e, q]).filter((z) => z[0].e === 'pa' && z[0].res === 'E'); const q = es[a.kinds.lastIndexOf(K)]; const w = 'E events ' + (es.length === a.kinds.length ? 'match inPlay calls' : 'DIFFER from inPlay calls') + '; events after the last such error: ' + (q ? Math.min(3, a.log.length - 1 - q[1]) : '?') + (q && a.log[q[1]].sc && a.log[q[1]].sc.length ? ' (runs scored on it)' : ''); lucky[w] = (lucky[w] || 0) + 1; } } continue; }
    diff++;
    if (K === 'steal') { // the first event that differs is the steal throw's, or the event after a steal (one arm has the throw get away, the other not)
      const x = a.log[i], y = b.log[i], prev = a.log[i - 1]; if ((x && x.e === 'sbe') || (y && y.e === 'sbe')) ok++; else { bad++; const w = (x && x.e) + '/' + (y && y.e) + ' after ' + (prev && prev.e); why[w] = (why[w] || 0) + 1; }
      continue; }
    // the last plate appearance at or before the first differing event is reached on an error in the base arm, the game's j-th error, of kind K
    let p = Math.min(i, a.log.length - 1); while (p >= 0 && a.log[p].e !== 'pa') p--;
    const x = a.log[p], j = a.log.slice(0, p + 1).filter((e) => e.e === 'pa' && e.res === 'E').length - 1;
    if (x && x.res === 'E' && a.kinds[j] === K && b.ev.slice(0, p).join() === a.ev.slice(0, p).join()) ok++; else { bad++; const w = (x && x.e + ' ' + x.res) + ' kind ' + a.kinds[j] + ' gap ' + (i - p); why[w] = (why[w] || 0) + 1; }
  }
  console.log(K.padEnd(8), 'games the same', same, '(of them with a', K, 'play all the same by luck:', sameWithK + ')', 'differing', diff, 'first difference is this kind\'s play', ok, 'NOT', bad, JSON.stringify(why), JSON.stringify(lucky));
}
