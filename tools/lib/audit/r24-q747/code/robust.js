// Robustness of the two levers' reads: counts only.
const R = process.cwd();
const { loadCore } = require(R + '/tools/lib/load');
const { ratedPair } = require(R + '/tools/lib/testteams');
const { check } = require(R + '/tools/lib/gamecheck');
const y7 = JSON.parse(require('fs').readFileSync(R + '/tools/lib/audit/r24-07b2y3d2/arms/y7.json', 'utf8'));
const ending = (far, o2, occ) => { const e = [far ? 3 : 1 + o2, null, null, null]; let b = e[0]; for (let i = 0; i < 3; i++) if (occ >> i & 1) e[i + 1] = b = far ? 4 : Math.min(4, Math.max(i + 1, b + 1)); return e; };
const table = (far) => [0, 1].map((o2) => [0, 1, 2, 3, 4, 5, 6, 7].map((occ) => [[1].concat(ending(far, o2, occ))]));
function run(name, n, set, see) {
  const B3 = loadCore(); set(B3); let threw = 0, problems = 0, kinds = {}, games = 0; const acc = {};
  for (let i = 0; i < n; i++) {
    try { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('rb-teams:' + i)), { type: 'regular', rng: B3.rng.create('rb:' + i) })); games++;
      const p = check(g, B3).problems; problems += p.length; for (const x of p) { const k = x.replace(/[A-Za-z]*\d[\w-]*/g, '#').slice(0, 70); kinds[k] = (kinds[k] || 0) + 1; }
      if (see) see(g, acc);
    } catch (e) { threw++; kinds['THROW ' + e.constructor.name + ': ' + String(e.message).replace(/\d+/g, '#').slice(0, 60)] = (kinds['THROW ' + e.constructor.name] || 0) + 1; }
  }
  console.log(name + ': games ' + games + ', threw ' + threw + ', checker problems ' + problems + ' ' + JSON.stringify(kinds) + ' ' + JSON.stringify(acc));
}
const E = (B3, o) => Object.assign(B3.tune.ERR, { throw: 0, ground: 0, fly: 0 }, o);
// 1. shares sum to 0.4: the last entry takes the rest silently
run('sum<1 (0.2, 0.2 at nobody on)', 12, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][0] = [[0.2, 1, null, null, null], [0.2, 2, null, null, null]]; E(B3, { ground: 0.8, bases: { fumble: w } }); },
  (g, a) => { let prev = [null, null, null]; for (const e of g.log) { if (e.e === 'pa') { if (e.res === 'E' && !prev.some((x) => x)) { a.n = (a.n || 0) + 1; const at = e.bs.indexOf(e.b); a['b' + (at + 1)] = (a['b' + (at + 1)] || 0) + 1; } } if (e.bs) prev = e.e === 'pa' ? e.bs : (e.to || prev); if (e.e === 'half' || e.e === 'inning') prev = [null, null, null]; } });
// 2. a state missing
run('a state list missing (state 7, two out)', 40, (B3) => { const w = table(0); delete w[1][7]; w[1].length = 7; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('an empty list (state 0)', 3, (B3) => { const w = table(0); w[0][0] = []; E(B3, { ground: 0.5, bases: { fumble: w } }); });
// 3. illegal endings: two runners end on third; runner passes; batter out (0)
run('illegal: runners from first and second both end on third', 30, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][3] = [[1, 1, 3, 3, null]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('illegal: batter ends on second beside the runner from first', 30, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][1] = [[1, 2, 2, null, null]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('illegal: runner from second goes back to first', 30, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][2] = [[1, 2, null, 1, null]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('illegal: batter ends at 0', 10, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][0] = [[1, 0, null, null, null]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('illegal: an ending for a base nobody is on (state 0 sends a runner from third home)', 10, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][0] = [[1, 1, null, null, 4]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
run('illegal: null for a runner who is on (state 1)', 20, (B3) => { const w = table(0); for (const o of [0, 1]) w[o][1] = [[1, 1, null, null, null]]; E(B3, { ground: 0.5, bases: { fumble: w } }); });
// 4. steal lever in 744's old form (p a number, who one object)
const sbe = (g, a) => { a.sb = (a.sb || 0) + g.log.filter((e) => e.e === 'sb').length; a.sbe = (a.sbe || 0) + g.log.filter((e) => e.e === 'sbe').length; };
run('steal: off (stealThrow)', 40, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.stealThrow = 0.5; }, sbe);
run('steal: old form p a number', 40, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.stealThrow = 0.5; B3.tune.ERR.steal = { p: 0.5, alone: [1, 0], third: [0, 1, 0], who: { C: 1 } }; }, sbe);
run('steal: who names 1B', 20, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.steal = { p: [1, 1, 1], alone: [1, 0], third: [0, 1, 0], who: [{ '1B': 1 }, { '1B': 1 }] }; }, sbe);
run('steal: who names LF', 20, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.steal = { p: [1, 1, 1], alone: [1, 0], third: [0, 1, 0], who: [{ LF: 1 }, { LF: 1 }] }; }, sbe);
run('steal: who shares sum to 0.5 (C .25, SS .25)', 30, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.steal = { p: [1, 1, 1], alone: [1, 0], third: [0, 1, 0], who: [{ C: 0.25, SS: 0.25 }, { C: 0.25, SS: 0.25 }] }; },
  (g, a) => { for (const e of g.log) if (e.e === 'sbe') a[e.pos] = (a[e.pos] || 0) + 1; });
run('steal: p[1] zero', 20, (B3) => { B3.tune.CPU.steal.rate = [0.9, 0.9]; B3.tune.ERR.steal = { p: [1, 0, 1], alone: [1, 0], third: [0, 1, 0], who: [{ C: 1 }, { C: 1 }] }; },
  (g, a) => { for (const e of g.log) if (e.e === 'sbe') { const k = e.bs.indexOf(e.r), c = k === 2 ? 2 : e.bs[2] ? 1 : 0; a['class' + c] = (a['class' + c] || 0) + 1; } });
