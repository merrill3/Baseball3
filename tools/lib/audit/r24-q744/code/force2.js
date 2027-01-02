// Forces ERR.steal cases; for each sbe event checks bases, runs, the fielder charged in the box rows, and the text; prints one sample line a case.
'use strict';
const R = '/home/user/Baseball3/';
process.env.B3_TWEAK = R + 'tools/lib/audit/r24arch/tweak.js';
process.env.LEVERS = require('fs').readFileSync(R + 'tools/lib/audit/r24-07b2pt1/arms/joined3.json', 'utf8');
process.chdir(R);
const { loadCore } = require(R + 'tools/lib/load');
const { ratedPair } = require(R + 'tools/lib/testteams');
const { check } = require(R + 'tools/lib/gamecheck');
const games = Number(process.argv[2] || 300);
const seen = {}, bad = [];
function run(label, steal, more) {
  const B3 = loadCore(); B3.tune.ERR.steal = steal; if (more) more(B3);
  let nsbe = 0, thrown = 0;
  for (let i = 0; i < games; i++) {
    let g; try { g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('f2-teams:' + i)), { type: ['regular', 'postseason', 'spring'][i % 3], rng: B3.rng.create(label + i) })); } catch (e) { thrown++; if (thrown < 3) console.log('THROW', label, e.message); continue; }
    for (const p of check(g, B3).problems) if (bad.length < 10) bad.push(label + ' ' + i + ': ' + p);
    const text = B3.box.plays(g), box = B3.box.build(g);
    const nm = {}; for (const t of g.teams) for (const id of Object.keys(t.players || {})) nm[id] = 1;
    const ev = g.log.filter((e) => e.e === 'sbe'); nsbe += ev.length;
    const lines = text.filter((l) => /on the throwing error/.test(l));
    if (lines.length !== ev.length) bad.push(label + ' ' + i + ': lines ' + lines.length + ' events ' + ev.length);
    ev.forEach((e, j) => {
      const k = e.bs.indexOf(e.r), on3 = k === 1 && !!e.bs[2], li = g.log.indexOf(e), prev = g.log[li - 1], dbl = prev.e === 'sb' && prev.r !== e.r;
      const last = g.log[g.log.length - 1].e === 'end' && g.log.slice(li + 1).every((x) => x.e === 'half' || x.e === 'end');
      const key = 'k' + k + ' n' + e.n + (on3 ? ' on3' : '') + (dbl ? ' dbl' : '') + (last && g.result.reason === 'walkoff' ? ' walkoff' : '') + ' first' + (e.bs[0] ? 1 : 0);
      // mask ids/names: replace capitalised word pairs before verbs
      if (!seen[key]) seen[key] = { n: 0, line: lines[j], pos: {} };
      seen[key].n++; seen[key].pos[e.pos] = (seen[key].pos[e.pos] || 0) + 1;
      // the fielder charged is on the fielding team at that position
      const ft = g.teams[1 - e.h];
      if (e.pos !== 'P' && ft.byPos[e.pos] !== e.c) bad.push(label + ' charged ' + e.c + ' not at ' + e.pos);
      if (e.sc.some((s) => s.er)) bad.push('earned on sbe');
    });
    // fielding rows: E by pos
    box.teams.forEach((t, side) => {
      const want = {}; for (const e of g.log) if (e.e === 'sbe' && e.h === 1 - side) want[e.c] = (want[e.c] || 0) + 1;
      for (const id in want) { const row = t.fielding.find((f) => f.id === id); if (!row || row.E < want[id]) bad.push(label + ' ' + i + ': fielding row of ' + id + ' lacks the steal error'); if (t.errors.filter((x) => x === id).length < want[id]) bad.push('team errors list lacks ' + id); }
    });
  }
  console.log(label, 'sbe', nsbe, 'thrown', thrown);
}
const who = { C: 0.3, P: 0.2, SS: 0.2, '2B': 0.1, '3B': 0.1, '1B': 0.1 };
run('a', { p: 1, alone: [0.5, 0.5], third: [0.34, 0.33, 0.33], who });
run('b', { p: 1, alone: [0, 1], third: [1, 0, 0], who });
run('c', { p: 1, alone: [1, 0], third: [0, 0, 1], who });
for (const k of Object.keys(seen).sort()) console.log(k.padEnd(34), String(seen[k].n).padStart(4), JSON.stringify(seen[k].pos), '|', seen[k].line);
console.log('problems', bad.length, bad.slice(0, 10));
