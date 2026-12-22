// R2.4a, the re-run: the manager's test read over 12 fixture ids (fork.md section 4). node manager.js REPO_ROOT [PICKS]
'use strict';
const path = require('path'), root = path.resolve(process.argv[2]), N = +(process.argv[3] || 4000);
const { loadCore } = require(path.join(root, 'tools/lib/load.js')), { averagePair } = require(path.join(root, 'tools/lib/testteams.js')), d = [];
for (let k = 1; k <= 12; k++) {
  const share = [50, 75].map((m) => {
    const B3 = loadCore(), t = averagePair(), p = t.home.players['HOM-SP'], id = 'HOM-SP-' + k;
    if (m !== 50) p.arsenal.SL = { mastery: m, shape: 0 };
    p.id = id; t.home.players = Object.fromEntries(Object.entries(t.home.players).map(([i, x]) => [x.id, x])); if (t.home.pitcher === 'HOM-SP') t.home.pitcher = id;
    p.sim = Object.assign({}, p.sim, { pit: Object.assign({ scat: {} }, p.sim && p.sim.pit) });
    const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('manager test') }));
    let n = 0;
    for (let i = 0; i < N; i++) if (B3.manager.cpu.pitch({ kind: 'pitch', side: 1, pitcher: id, batter: 'AWY-CF', pitches: p.pitches.slice(), balls: 1, strikes: 1 }, g).type === 'SL') n++;
    return n / N;
  });
  d.push(share[1] - share[0]);
}
const m = d.reduce((a, b) => a + b, 0) / 12;
console.log(root.split('/').pop(), 'Mastery 75 less 50, the slider\'s share at 1-1, by id: ' + d.map((x) => x.toFixed(3)).join(' ') + ' | mean ' + m.toFixed(4) + (Math.abs(m) < 0.03 ? ' inside 0.03' : ' OUTSIDE 0.03'));
