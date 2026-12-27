// 7b2a, a probe and never an arm: a share FOUL of the balls that would stay fair off the bat are fouls instead, at random, to see how much of runs, homers and strikeouts hangs on the fouls we lack.   B3_TWEAK=probe7.js FOUL=.046 LEVERS=.. node tools/audit.js engine-cache ..
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.probe7) return; B3.probe7 = 1; const was = B3.pitch.resolve, p = +process.env.FOUL;
  B3.pitch.resolve = function (g) { const o = was.apply(this, arguments); if (o.r === 'X' && g.rng.chance(p)) { o.r = 'F'; } return o; };
};
