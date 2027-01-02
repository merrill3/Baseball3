// Forces ERR.bases rows and checks each E play: order of runners, runs, rbi, earned, text.
'use strict';
const R = '/home/user/Baseball3/';
process.env.B3_TWEAK = R + 'tools/lib/audit/r24arch/tweak.js';
process.env.LEVERS = require('fs').readFileSync(R + 'tools/lib/audit/r24-07b2pt1/arms/joined3.json', 'utf8');
process.chdir(R);
const { loadCore } = require(R + 'tools/lib/load');
const { ratedPair } = require(R + 'tools/lib/testteams');
const { check } = require(R + 'tools/lib/gamecheck');
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'];
const all = (row) => KINDS.reduce((o, k) => { o[k] = row; return o; }, {});
function run(label, row, games, errUp) {
  const B3 = loadCore(), was = B3.ball.inPlay;
  if (errUp) errUp(B3);
  B3.tune.ERR.bases = typeof row === 'function' ? row(B3) : all(row);
  const st = { E: 0, byBat: {}, problems: [], thrown: 0, rbiOnE: 0, erOnE: 0, walkoffE: 0, texts: {}, kinds: {} };
  let cur = null;
  B3.ball.inPlay = (g, c, go) => { const on = g.bases.map((r) => r && r.id), o = g.outs; const p = was(g, c, go); cur = { p, on, o }; if (p.code === 'E') { st.E++; st.byBat[p.batter] = (st.byBat[p.batter] || 0) + 1; } return p; };
  for (let i = 0; i < games; i++) {
    let g;
    try { g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('f1-teams:' + i)), { type: i % 3 ? 'regular' : 'postseason', rng: B3.rng.create(label + i) })); }
    catch (e) { st.thrown++; if (st.thrown < 4) console.log(label, 'THROW', e.message); continue; }
    const pr = check(g, B3).problems; for (const p of pr) if (st.problems.length < 6) st.problems.push(i + ': ' + p);
    const text = B3.box.plays(g);
    for (const e of g.log) if (e.e === 'pa' && e.res === 'E') { if (e.rbi) st.rbiOnE++; for (const s of e.sc) if (s.er) st.erOnE++; }
    if (g.result.reason === 'walkoff') { const last = g.log.filter((e) => e.e === 'pa' || e.e === 'sbe').pop(); if (last && last.res === 'E') st.walkoffE++; }
    const bx = B3.box.build ? B3.box.build(g) : null;
  }
  console.log(label, JSON.stringify(st));
}
const hi = (B3) => { Object.assign(B3.tune.ERR, {}); };
const n = Number(process.argv[2] || 150);
const z4 = [1, 0, 0, 0], z3 = [1, 0, 0], z2 = [1, 0];
const hold = [[z4, z4], [z3, z3], [z2, z2]];
const up = (B3) => { const E = B3.tune.ERR; if (E.far) { E.far.floor *= 15; } if (E.catch) for (const k in E.catch) { if (typeof E.catch[k] === 'number') E.catch[k] *= 10; else for (const p in E.catch[k]) E.catch[k][p] *= 10; } if (E.drop) { E.drop.out = E.drop.out.map((x) => x * 20); for (const k in E.drop.inf) E.drop.inf[k] *= 20; } const M = B3.tune.BALL.misplay; if (M) { console.log('misplay keys', Object.keys(M).join()); } };
run('home', { bat: [0, 0, 0, 1], run: hold }, n, up);
run('third', { bat: [0, 0, 1, 0], run: hold }, n, up);
run('first-hold', { bat: [1, 0, 0, 0], run: hold }, n, up);
run('first-max', { bat: [1, 0, 0, 0], run: [[[0, 0, 0, 1], [0, 0, 0, 1]], [z3, z3], [z2, z2]] }, n, up);
