'use strict';
// R2.3n1 (a): the liner's first bounce on the outfield grass, swept on the replay (measuring only; nothing ships).
//   node tools/lib/audit/r23n1/bounce.js CACHE [--points=off,0.6,0.5,0.4] [--from=150] [--ledger=FILE] [--years=2024,2025,2026]
// Every 2024-26 ball in play in cache v2 (Denver out), each with its batter's side, one play a ball from its own generator
// (common random numbers), through B3.ball.inPlay with BALL.grassOn at each point (the test-only key in ball.js's flight: the
// floor of an air ball's first bounce on the grass, launched 10+ degrees and landing BALL.grassFrom ft or more out; 'off' is
// today's engine, the key absent). Prints, at each point:
//  - 219b's liner bands (2024 line drives, landing 180-330 ft, real singles and doubles; eng4.js's balls): engine doubles over
//    the real 1B+2B balls, and the engine's pickup minus landing for its singles and doubles;
//  - the in-park hits and TB gap (all balls; liners; other air balls), as replay.js;
//  - the run effect in ledger units: the change in the engine's mean MLB linear weight per ball (runledger.js's classes,
//    w = MLB's mean RE24 for the batted-ball type x outcome, --ledger=its JSON) times the engine's balls in play a team-game.
//    Bases empty, so it's the conversion part only (no runner advancement).
const path = require('path');
const fs = require('fs');
const ROOT = path.join(__dirname, '..', '..', '..', '..');
const { loadCore } = require(path.join(ROOT, 'tools/lib/load'));
const R = require(path.join(ROOT, 'tools/replay'));
const cache = require(path.join(ROOT, 'tools/lib/audit/cache'));
const W = require('./weights');

const argv = process.argv.slice(2);
const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const dir = argv.find((s) => !s.startsWith('--'));
const points = opt('points', 'off,0.6,0.5,0.4').split(',');
const from = +opt('from', '150');
const years = opt('years', '2024,2025,2026').split(',').map(Number);

(async () => {
  const balls = [];
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play' || r.bunt || /bunt/.test(r.events || '') || r.home_team === 'COL') return;
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null) return;
    const b = R.ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc);
    b.liner = r.bb_type === 'line_drive' && Number(String(r.game_date).slice(0, 4)) === 2024 && r.hit_distance_sc !== null &&
      r.hit_distance_sc >= 180 && r.hit_distance_sc < 330 && /^(single|double)$/.test(r.events) ? (r.hit_distance_sc < 230 ? 0 : r.hit_distance_sc < 280 ? 1 : 2) : -1;
    balls.push(b);
  }, { years, cols: ['game_date', 'home_team', 'description', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc', 'bb_type'] });
  const w = W.load(opt('ledger', null));
  const rows = [];
  for (const pt of points) {
    const B3 = loadCore(); B3.tune.BALL.live = 1;
    if (pt !== 'off') { B3.tune.BALL.grassOn = +pt; B3.tune.BALL.grassFrom = from; }
    const band = [0, 1, 2].map(() => ({ n: 0, d: 0, real2: 0, p1: [], p2: [] }));
    let wsum = 0, wn = 0;
    const F = R.field(B3, balls, 1, { crn: true, onPlay: (b, play, contact) => {
      wsum += W.of(w, b.la, play.code); wn++;
      if (b.liner < 0) return;
      const s = band[b.liner]; s.n++; if (play.code === '2B') s.d++; if (b.res === 'double') s.real2++;
      if (play.code !== '1B' && play.code !== '2B') return;
      const S = play.script, fe = S.events.find((e) => e.e === 'field'); if (!fe) return;
      const p = S.ball.reduce((best, q) => (Math.abs(q[0] - fe.t) < Math.abs(best[0] - fe.t) ? q : best), S.ball[0]);
      const land = B3.ball.flight(contact).land; if (!land) return;
      (play.code === '2B' ? s.p2 : s.p1).push(Math.hypot(p[1], p[2]) - land.r);
    } });
    const ip = R.inPark(F.t), gg = R.groupGaps(F);
    const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
    const row = { point: pt, from, balls: F.t.n, hitGap: ip.eh - ip.rh, tbGap: ip.etb - ip.rtb,
      liners: { dh: gg[2].dh, dtb: gg[2].dtb }, otherAir: { dh: gg[4].dh, dtb: gg[4].dtb }, wPerBall: wsum / wn,
      bands: band.map((s) => ({ n: s.n, share: s.d / s.n, realShare: s.real2 / s.n, pick1: mean(s.p1), pick2: mean(s.p2) })) };
    rows.push(row);
    console.log(pt.padEnd(5) + ' share ' + row.bands.map((s) => (100 * s.share).toFixed(1)).join(' / ') + '% (real ' + row.bands.map((s) => (100 * s.realShare).toFixed(1)).join(' / ') +
      ')  pickup 1B ' + row.bands.map((s) => s.pick1.toFixed(0)).join('/') + '  2B ' + row.bands.map((s) => s.pick2.toFixed(0)).join('/') +
      '  in-park gap hits ' + row.hitGap.toFixed(4) + ' TB ' + row.tbGap.toFixed(4) + '  liners ' + row.liners.dh.toFixed(4) + '/' + row.liners.dtb.toFixed(4) +
      '  other air ' + row.otherAir.dh.toFixed(4) + '/' + row.otherAir.dtb.toFixed(4) + '  w/ball ' + row.wPerBall.toFixed(5) +
      (rows.length > 1 ? '  runs/tg ' + ((row.wPerBall - rows[0].wPerBall) * w.bipPerTG).toFixed(3) : ''));
  }
  const out = opt('json', null); if (out) fs.writeFileSync(out, JSON.stringify(rows, null, 1));
})();
