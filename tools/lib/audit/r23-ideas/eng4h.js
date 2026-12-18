'use strict';
// R2.3h: eng4 plus the doubles share (doubles / engine 1B+2B) and tune overrides, read-only. TUNE='{"BALL":{"bounceOn":0.55}}' node eng4h.js CACHE
const path = __dirname + '/../../../';
const { loadCore } = require(path + 'lib/load');
const R = require(path + 'replay');
const cache = require(path + 'lib/audit/cache');
(async () => {
  const B3 = loadCore(); B3.tune.BALL.live = 1;
  const ov = JSON.parse(process.env.TUNE || '{}'); for (const g in ov) Object.assign(B3.tune[g], ov[g]);
  const balls = [];
  await cache.each(process.argv[2], (r) => {
    if (r.bb_type !== 'line_drive' || r.description !== 'hit_into_play' || r.hit_distance_sc === null || r.hc_x === null || r.home_team === 'COL') return;
    if (r.hit_distance_sc < 180 || r.hit_distance_sc >= 330 || !/single|double/.test(r.events || '')) return;
    balls.push({ b: R.ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc) });
  }, { years: [2024], cols: ['bb_type', 'description', 'hit_distance_sc', 'hc_x', 'hc_y', 'home_team', 'events', 'launch_speed', 'launch_angle', 'stand'] });
  const g = { R: R.gameAt(B3, 'R', 'x'), L: R.gameAt(B3, 'L', 'y') };
  const out = {}, sh = {};
  for (const { b } of balls) {
    const gg = b.stand === 'L' ? g.L : g.R, pull = b.stand === 'L' ? b.sp : -b.sp;
    gg.bases = [null, null, null]; gg.outs = 0;
    const play = B3.ball.inPlay(gg, { ev: b.ev, la: b.la, sp: b.sp, pull: pull }, null);
    if (play.foul) continue;
    const bk = b.dist < 230 ? '180-230' : b.dist < 280 ? '230-280' : '280-330';
    const s = sh[bk] = sh[bk] || { n: 0, d: 0, h: 0 }; s.n++; if (play.code === '2B') s.d++; if (/^(1B|2B|3B)$/.test(play.code)) s.h++;
    const S = play.script, fe = S.events.find((e) => e.e === 'field'); if (!fe) continue;
    const pt = S.ball.reduce((best, p) => (Math.abs(p[0] - fe.t) < Math.abs(best[0] - fe.t) ? p : best), S.ball[0]);
    const land = B3.ball.flight({ ev: b.ev, la: b.la, sp: b.sp, pull: pull }).land; if (!land) continue;
    const k = bk + ' ' + (play.code === '2B' ? 'double' : play.code === '1B' ? 'single' : 'other');
    (out[k] = out[k] || []).push(Math.hypot(pt[1], pt[2]) - land.r);
  }
  for (const k of Object.keys(out).sort()) { if (/other/.test(k)) continue; const a = out[k].sort((p, q) => p - q); console.log(k.padEnd(16), 'n', String(a.length).padStart(5), 'pickup-land mean', (a.reduce((s, x) => s + x, 0) / a.length).toFixed(1), 'median', a[a.length >> 1].toFixed(1)); }
  for (const k of Object.keys(sh).sort()) console.log(k, 'doubles share of 1B+2B (real 1B/2B balls)', (100 * sh[k].d / sh[k].n).toFixed(1) + '%', 'hit rate', (sh[k].h / sh[k].n).toFixed(3));
})();
