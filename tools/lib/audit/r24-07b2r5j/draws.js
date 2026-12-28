// 7b2r5j: in a played season, where do the two draws of BALL.clock (clean, luck) happen? Every tag-up asked and run is counted by the runner's base and by who has the ball; every draw the engine makes with exactly one of those two sds is counted by where it was made. Draws nothing itself.
//   DRAWS=file.json LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r5j/draws.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs'), OF = { LF: 1, CF: 1, RF: 1 };
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.draws5j) return; B3.draws5j = 1;
  const K = B3.tune.BALL.clock, C = { asked: {}, run: {}, oddsAsked: 0, oddsMovedLuck: 0, hits: 0, elsewhere: { clean: 0, luck: 0 }, inside: { clean: 0, luck: 0 }, problems: 0 }, seen = new WeakSet(); let at = null, n = { clean: 0, luck: 0 };
  const watch = (r) => { if (seen.has(r)) return; seen.add(r); const was = r.normal; r.normal = function (m, s) { const k = s === K.clean ? 'clean' : s === K.luck ? 'luck' : null; if (k) { if (at) { n[k]++; C.inside[k]++; } else C.elsewhere[k]++; } return was.call(r, m, s); }; };
  const make = B3.game.create; B3.game.create = function (o) { const g = make(o); watch(g.rng); return g; };
  const cell = (T, g, play, from) => { const m = play.meta, p = (m.free || { pos: m.fielder }).pos, k = 'from ' + from + ', ' + (OF[p] ? 'an outfielder has it' : 'an infielder has it'); return [T[k] = T[k] || { plays: 0, clean: 0, luck: 0 }, from === 3 && OF[p] ? 1 : 0]; };
  const B = B3.ball, wrap = (name, T, want) => { const was = B[name]; B[name] = function (g, play, from) { watch(g.rng); const c = cell(T, g, play, from); at = name; n = { clean: 0, luck: 0 }; const o = was(g, play, from); at = null; c[0].plays++; c[0].clean += n.clean; c[0].luck += n.luck; if (n[want] !== c[1] || n[want === 'clean' ? 'luck' : 'clean']) C.problems++; return o; }; };
  wrap('cleanCatch', C.asked, 'clean'); wrap('tagup', C.run, 'luck');
  const odds = B.tagupOdds; B.tagupOdds = function (g, play, from, err) { const a = JSON.stringify(g.rng.save()), o = odds(g, play, from, err); C.oddsAsked++; if (a !== JSON.stringify(g.rng.save())) C.oddsMovedLuck++; return o; };
  const inPlay = B.inPlay; B.inPlay = function (g, c, s) { const o = inPlay(g, c, s); if (['1B', '2B', '3B', 'HR'].includes(o.code)) C.hits++; return o; };
  process.on('exit', () => fs.writeFileSync(process.env.DRAWS, JSON.stringify(C, null, 1) + '\n'));
};
