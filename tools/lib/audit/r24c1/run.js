// R2.4c1: one arm, one seeded season, through engine.js's exportSeasons (its hook; R1-26). Measuring only.
//   node run.js ARM SEED OUT   -> OUT/ (an engine cache: one season, 2027, the same games as seasontest.js --seed=SEED for 'head'),
//                                OUT/fielded-2027.tsv (game_pk, at_bat_number, pitch_number, the fielded angle, deg) and
//                                OUT/line.json (the league line, tools/lib/leagueline.js, plus seconds and the parity numbers)
// The hook (in the export's own sandbox): (1) arms.js applies the arm; (2) B3.ball.inPlay is wrapped, read-only, to record each
// fair ball's fielded point: the ball's place at the play's first 'field' or 'catch' event (the replay's first touch), else
// its last point (a home run, or a ball nobody touched), as an angle atan2(x, y) in degrees (minus = left field, Savant's
// convention); (3) the league line's watch (box.build, read-only). No wrapper draws a random number, so 'head' plays the same
// games as seasontest.js (checked: the parity line in line.json and gametest's checksum).
'use strict';
const fs = require('fs');
const path = require('path');
const { exportSeasons, leagueFromCache } = require('../engine');
const arms = require('./arms');
const LL = require('../../leagueline');
const [arm, seed, out] = process.argv.slice(2);
if (!arm || seed === undefined || !out) { console.error('usage: node run.js ARM SEED OUT'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const fielded = [];
let pending = [], capt = null, w = null, t0 = 0, seconds = null;
function angleOf(script) {
  if (!script || !script.ball || !script.ball.length) return null;
  const ev = script.events.find((e) => e.e === 'field' || e.e === 'catch');
  const B = script.ball;
  let x, y;
  if (!ev) { const p = B[B.length - 1]; x = p[1]; y = p[2]; } else {
    let i = 0; while (i < B.length - 1 && B[i + 1][0] <= ev.t) i++;
    const a = B[i], b = B[Math.min(i + 1, B.length - 1)], u = b[0] > a[0] ? Math.max(0, Math.min(1, (ev.t - a[0]) / (b[0] - a[0]))) : 0;
    x = a[1] + u * (b[1] - a[1]); y = a[2] + u * (b[2] - a[2]);
  }
  if (x === 0 && y === 0) return null;
  return Math.round(Math.atan2(x, y) * 1800 / Math.PI) / 10;
}
const res = exportSeasons({
  seasons: 1, seed: +seed, out, say: (m) => console.log(arm, m),
  hook: (B3) => {
    arms.apply(B3, arm);
    const ip = B3.ball.inPlay;
    B3.ball.inPlay = function (g, c) {
      const play = ip.apply(this, arguments);
      if (c && play && !play.foul) pending.push([c.ev, c.la, c.sp, angleOf(play.script)]);
      return play;
    };
    const sim = B3.game.sim;
    B3.game.sim = function () { pending = []; return sim.apply(this, arguments); };
    const create = B3.season.create;
    B3.season.create = function (L) { const S = create.apply(this, arguments); capt = { L, S }; return S; };
    const ssim = B3.season.sim;
    B3.season.sim = function () { w = LL.watch(B3); t0 = Date.now(); const r = ssim.apply(this, arguments); seconds = (Date.now() - t0) / 1000; w.stop(); capt.B3 = B3; return r; };
    return (e, r) => {
      if (e.r === 'X') {
        const k = pending.findIndex((p) => p[0] === e.ev && p[1] === e.la && p[2] === e.sp);
        if (k >= 0) { const a = pending[k][3]; pending.splice(k, 1); fielded.push([r.game_pk, r.at_bat_number, r.pitch_number, a === null ? '' : a].join('\t')); }
      }
      return {};
    };
  }
});
fs.writeFileSync(path.join(out, 'fielded-2027.tsv'), 'game_pk\tat_bat_number\tpitch_number\tfielded\n' + fielded.join('\n') + '\n');
const { B3, L, S } = capt;
const line = LL.line(B3, L, S, w, seconds * 1000, 0);
const C = B3.stats.constants(L, S);
line['league.earned_share'] = C.pit.ER !== undefined && C.pit.R ? C.pit.ER / C.pit.R : null;
(async () => {
  const cnt = await leagueFromCache(out, 2027);
  const o = { arm, seed: +seed, season: res[0], cacheLeague: cnt, line };
  fs.writeFileSync(path.join(out, 'line.json'), JSON.stringify(o, null, 1) + '\n');
  console.log(arm, seed, 'done', JSON.stringify(cnt), 'season', JSON.stringify(res[0].league), 'checks', JSON.stringify(res[0].checks));
})();
