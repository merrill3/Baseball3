// 7b2r5m: in a played season, where do the draws of the clock on hits fall (hits.clean, clock.luck), and of whom is `dear` asked? Every ball in play is counted by who has the ball first and what
// came of it; every draw with exactly one of the two sds, and every reading of the word `dear`, is counted by the play it was made on. Draws nothing itself. Works with hits null too (then: none).
//   DRAWS=file.json LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r5m/draws.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs'), OF = { LF: 1, CF: 1, RF: 1 }, HIT = { '1B': 1, '2B': 1, '3B': 1, HR: 1 };
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.draws5m) return; B3.draws5m = 1;
  const K = B3.tune.BALL.clock, H = K.hits, CLEAN = H ? H.clean : 0.72, C = { hitsOn: !!H, plays: {}, dear: {}, outside: { clean: 0, dear: 0, luckOnTagups: 0, luckElsewhere: 0 }, problems: 0, first: [] }, seen = new WeakSet(); let at = null, n = null;
  const zero = () => ({ clean: 0, luck: 0, dear: 0 });
  // inPlay looks once at each word to see that it is there: that one reading is taken off below.
  if (H) { const v = H.dear; Object.defineProperty(H, 'dear', { enumerable: true, get: () => { if (at === 'play') n.dear++; else C.outside.dear++; return v; } }); }
  const watch = (r) => { if (seen.has(r)) return; seen.add(r); const was = r.normal; r.normal = function (m, s) { if (s === CLEAN) { if (at === 'play') n.clean++; else C.outside.clean++; } else if (s === K.luck) { if (at === 'play') n.luck++; else C.outside[at === 'tagup' ? 'luckOnTagups' : 'luckElsewhere']++; } return was.call(r, m, s); }; };
  const make = B3.game.create; B3.game.create = function (o) { const g = make(o); watch(g.rng); return g; };
  const B = B3.ball, tag = B.tagup, play = B.inPlay;
  B.tagup = function (g, p, from) { at = 'tagup'; const o = tag(g, p, from); at = null; return o; };
  B.inPlay = function (g, c, s) {
    const second = !!g.bases[1], outs = g.outs; watch(g.rng); at = 'play'; n = zero(); const o = play(g, c, s); at = null; if (H) n.dear--;
    const E = o.script.events, f = E.find((e) => e.e === 'field'), who = o.foul ? 'foul' : o.caught ? 'caught' : f ? (OF[f.pos] ? 'an outfielder' : 'an infielder') : 'nobody', hit = !!HIT[o.code] && !!f && !o.foul && !o.caught, picked = hit && !!OF[f.pos];
    const throws = E.filter((e) => e.e === 'throw' && OF[e.pos]).length, k = (o.foul ? 'foul' : o.caught ? 'caught' : o.code === 'E' ? 'an error' : o.code === 'HR' && !f ? 'over the fence' : hit ? 'a hit' : 'an out or a choice') + ', first to it: ' + who, c0 = C.plays[k] = C.plays[k] || { plays: 0, clean: 0, throwsAtARunner: 0, luck: 0 };
    c0.plays++; c0.clean += n.clean; c0.luck += n.luck; if (picked) c0.throwsAtARunner += throws;
    const d = (second ? 'a runner on second' : 'nobody on second') + ', ' + (outs > 1 ? 'two out' : 'under two out') + ', ' + (hit ? 'a hit' : 'no hit'), D = C.dear[d] = C.dear[d] || { plays: 0, asked: 0 }; D.plays++; D.asked += n.dear;
    const bad = n.clean !== (H && picked ? 1 : 0) || n.luck !== (H && picked ? throws : 0) || n.dear < 0 || n.dear > (H && second && outs < 2 && hit ? 1 : 0);
    if (bad) { C.problems++; if (C.first.length < 10) C.first.push({ k: k, d: d, n: n, code: o.code, events: E }); }
    return o; };
  process.on('exit', () => fs.writeFileSync(process.env.DRAWS, JSON.stringify(C, null, 1) + '\n'));
};
