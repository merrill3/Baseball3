// 7b2q10: a league made and saved with BALL.second off, loaded with it on: every hitter has a Daring, the season plays on, and a man on second goes by the new rule.   node oldsave.js > out/oldsave.txt      (from the repo's root)
const { loadCore } = require(process.cwd() + '/tools/lib/load.js'), arm = require('../r24-07b2q9/arms/second3-js.json')['BALL.second'];
const A = loadCore(), L = A.league.create('old save'), S = A.season.create(L, { user: L.teams[0].id }); A.season.sim(L, S, { days: 3 });
const text = A.save.text(A.save.pack(L, S)); console.log('saved with the lever', A.tune.BALL.second, '| the word daring in the save:', /daring/i.test(text));
const play = (second) => { const B = loadCore(); B.tune.BALL.second = second; const got = B.save.unpack(B.save.parse(text)), P = [].concat(...got.league.teams.map((t) => t.org.regulars)), d = P.map((p) => B.ratings.inputs(p).run.daring); let gone = 0, seen = 0;
  const was = B.ball.inPlay; B.ball.inPlay = function (g, c, st) { const on = !g.bases[0] && g.bases[1] && !g.bases[2] && g.outs < 2 && !st, o = was(g, c, st); if (on && !o.foul && !o.caught && ['1B', '2B', '3B', 'SS'].includes(o.fielder) && o.code !== 'E') { seen++; if (o.runners[1] !== 2) gone++; } return o; };
  B.season.sim(got.league, got.season, { days: 7 }); const again = B.save.text(B.save.pack(got.league, got.season));
  console.log('loaded with the lever', second ? 'on ' : 'off', '| regulars', P.length, 'with a Daring', d.filter((x) => typeof x === 'number' && x !== 0).length, '| first', P[0].id, d[0], '| 7 days played on; man on second alone, infielder\'s ball:', seen, 'went', gone, '| saves again, daring in it:', /daring/i.test(again)); };
play(null); play(arm);
