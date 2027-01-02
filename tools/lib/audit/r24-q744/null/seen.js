// What the new test file's games really contain (read-only on the repository). Counts only.
const R = '/home/user/Baseball3';
const { loadCore } = require(R + '/tools/lib/load'), { ratedPair } = require(R + '/tools/lib/testteams'), { check } = require(R + '/tools/lib/gamecheck');
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'], OF = { LF: 1, CF: 1, RF: 1 };
const all = (row) => KINDS.reduce((o, k) => { o[k] = row; return o; }, {});
const kindOf = (p) => { const ev = p.script.events; if (!ev.some((e) => e.e === 'field')) return OF[p.fielder] ? 'dropOut' : 'dropIn'; if (ev.some((e) => e.e === 'error' && e.miss)) return 'catch';
  const fl = ev.find((e) => e.e === 'field'), er = ev.find((e) => e.e === 'error'); return er.t === fl.t ? (ev.some((e) => e.e === 'throw') ? 'misplay-fumble' : 'fumble') : 'wild'; };
function play(n, err, seed, see) {
  const B3 = loadCore(), was = B3.ball.inPlay;
  Object.assign(B3.tune.ERR, { throw: 0.1, ground: 0.1, fly: 0.1 }, err);
  B3.ball.inPlay = (g, c, go) => { const on = g.bases.map((r) => !!r), o = g.outs, p = was(g, c, go); if (see) see(p, on, o); return p; };
  for (let i = 0; i < n; i++) B3.game.sim(Object.assign(ratedPair(B3.rng.create('ae-teams:' + i)), { type: 'regular', rng: B3.rng.create(seed + i) }));
}
const hold = [[1, 0, 0, 0], [1, 0, 0, 0]];
for (const base of [1, 2, 3]) { const bat = [0, 0, 0, 0]; bat[base - 1] = 1; const c = {}; let pushed = 0, on = 0;
  play(3, { bases: all({ bat, run: [hold, [[1, 0, 0], [1, 0, 0]], [[1, 0], [1, 0]]] }) }, 'ae' + base + ':', (p, o) => { if (p.code !== 'E') return; const k = kindOf(p); c[k] = (c[k] || 0) + 1; });
  console.log('test 1, batter to', base, JSON.stringify(c)); }
{ const free = [[0, 1], [1, 0], [0, 1], [0, 1]], row = { bat: [1, 0, 0, 0], run: [[[0, 1, 0, 0], [0, 0, 1, 0]], [[0, 1, 0], [0, 1, 0]], [free, free]] }; const c = {};
  play(12, { bases: all(row) }, 'af:', (p, on, o) => { if (p.code !== 'E' || !on[2]) return; const k = 'third on; ' + (on[0] && on[1] ? 'forced' : on[1] ? 'second on' : 'free') + (o === 2 ? ', two out' : ', under two'); c[k] = (c[k] || 0) + 1; });
  console.log('test 2', JSON.stringify(c)); }
{ const B3 = loadCore(), c = {}; let lines = 0, joined = 0, pushedLine = 0, n0text = 0;
  B3.tune.ERR.steal = { p: 1, alone: [0.5, 0.5], third: [0.4, 0.3, 0.3], who: { C: 0.4, P: 0.3, SS: 0.3 } };
  for (let i = 0; i < 25; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('st-teams:' + i)), { type: 'regular', rng: B3.rng.create('st:' + i) }));
    for (const e of g.log) if (e.e === 'sbe') { const k = e.bs.indexOf(e.r); const key = (k === 2 ? 'steal of third' : e.bs[2] ? 'second, a runner on third' : 'second, third empty') + ' n' + e.n + (e.bs[0] ? ' (runner behind on first)' : ''); c[key] = (c[key] || 0) + 1; c['pos ' + e.pos] = (c['pos ' + e.pos] || 0) + 1; }
    for (const l of [].concat(B3.box.plays(g))) if (/on the throwing error/.test(l)) { lines++; if (/ steals /.test(l)) joined++; else pushedLine++; if (/; .* scores on the throwing error/.test(l) && !/ and /.test(l.split(' steals ')[1] || ' and ')) n0text++; } }
  console.log('test 3', JSON.stringify(c), 'text lines', lines, 'joined to the steal line', joined, 'own line', pushedLine, 'n0 wording', n0text); }
{ const c = {}; play(3, {}, 'an:', (p, on) => { if (p.code !== 'E') return; const k = kindOf(p) + ' ' + p.bb; c[k] = (c[k] || 0) + 1; }); console.log('test 4 null part', JSON.stringify(c));
  const d = {}; play(2, { ground: 0, fly: 0 }, 'an:', (p) => { if (p.code !== 'E') return; const k = kindOf(p); d[k] = (d[k] || 0) + 1; }); console.log('test 4 kinds in the left-out part', JSON.stringify(d)); }
