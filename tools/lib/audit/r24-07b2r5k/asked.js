// 7b2r5k: in a played season, when is the score habit (BALL.clock.behind) asked for? Every call of tagupAsk is counted by the runner's base, by what the game was
// waiting for, by the play, and by score and inning. "habit" = the ask less the same ask with the word taken out. Draws nothing.
//   ASKED=file.json LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r5k/asked.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.asked5k) return; B3.asked5k = 1;
  const K = B3.tune.BALL.clock, H = K.behind, C = { calls: 0, waitingFor: {}, play: {}, from: {}, thirdBy: {}, habitWanted: 0, habitGiven: 0, habitOnSecond: 0, habitOutsideATagup: 0, drew: 0, problems: 0, inPlay: {}, stealsAsked: 0 };
  const up = (T, k) => { T[k] = (T[k] || 0) + 1; }, B = B3.ball, was = B.tagupAsk;
  B.tagupAsk = function (g, from, run) {
    const s0 = JSON.stringify(g.rng.save()), o = was(g, from, run); if (s0 !== JSON.stringify(g.rng.save())) C.drew++;
    K.behind = undefined; const bare = was(g, from, run); K.behind = H;
    const more = +(o.ask - bare.ask).toFixed(9), d = g.pending || {}, kind = d.kind || 'nothing', down = g.score[1 - g.half] - g.score[g.half], want = from === 3 && g.inning >= 4 && down >= 3 ? 0.18 : 0;
    C.calls++; up(C.waitingFor, kind); up(C.play, (g.play && g.play.code) || 'none'); up(C.from, 'from ' + from + (more ? ', habit' : ', none'));
    if (from === 3) up(C.thirdBy, (g.half ? 'home' : 'visitors') + ', ' + (g.inning >= 4 ? '4th on' : '1st to 3rd') + ', ' + (down >= 3 ? 'behind by 3+' : down > 0 ? 'behind by 1 or 2' : down === 0 ? 'tied' : 'ahead') + (more ? ', habit' : ', none'));
    if (want) C.habitWanted++; if (more) C.habitGiven++; if (more && from !== 3) C.habitOnSecond++; if (more && kind !== 'tagup') C.habitOutsideATagup++;
    if (more !== want || kind !== 'tagup' || d.from !== from) C.problems++;
    return o; };
  const inPlay = B.inPlay; B.inPlay = function (g, c, s) { const o = inPlay(g, c, s); up(C.inPlay, o.code); return o; };
  const steal = B3.manager.cpu.steal; B3.manager.cpu.steal = function (d, g) { C.stealsAsked++; return steal(d, g); };
  process.on('exit', () => fs.writeFileSync(process.env.ASKED, JSON.stringify(C, null, 1) + '\n'));
};
