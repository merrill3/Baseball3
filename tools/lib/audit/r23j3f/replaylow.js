'use strict';
// R2.3j3f (b) and (c): MLB's own balls in play through the engine's flight and fielders (tools/replay.js's field(): average fielders,
// the standard park, each ball with its batter's side, bases empty, common random numbers, one play a ball), read per hitter-season.
//   node replaylow.js --mlb=CACHE [--tweak=FILE] [--json=FILE] [--years=2024,2025,2026]
//   --mlb may also be an engine cache: its balls then go in at their own spray angle (no hit coordinates), so a fielding or carry lever
//   can be read on the engine's own balls, paired (the same balls with and without it).
// (b) for each power tercile: hit rate and value a ball by group, real / replayed, and the slope (lift.js's unit) with every ball
//     at its replayed result, so "where the balls go" (the same balls) is held and only "what the engine's flight and fielders do
//     with them" moves; the replayed slope split by group as cells.js splits it.
// (c) the bloop window (60-80 mph, 15-35 deg) and the soft fly balls: real against replayed hit rate by the real distance
//     (hit_distance_sc), by direction, and the engine's flight distance against the real one on the same balls.
// Balls from Denver's home games and balls the engine calls foul keep their real result (counted and printed). Measuring only.
const fs = require('fs');
const path = require('path');
const L = require('./lib');
const R = require('../../../replay');
const { loadCore } = require('../../load');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };

(async () => {
  const years = arg('years', null);
  const D = await L.load(arg('mlb'), { years: years ? years.split(',').map(Number) : undefined });
  const B3 = loadCore();
  B3.tune.BALL.live = 1; // as replay.js: real balls with MLB 2024's ball
  if (arg('tweak')) require(path.resolve(arg('tweak')))(B3);
  const list = []; let kept = 0, noDir = 0;
  for (const h of D.hs) for (const b of h.balls) {
    b.eb = b.b; // replayed bases, the real ones until replayed
    if (b.home === 'COL') { kept++; continue; }
    const own = (b.hcx === null || b.hcx === undefined) && b.spray !== null; // an engine cache: its own spray angle, as played
    if (!own && (b.hcx === null || b.hcx === undefined)) { noDir++; continue; }
    const rb = own ? { ev: b.ev, la: b.la, stand: b.stand, res: b.res, dist: b.dist, sp: b.spray } : R.ballOf(b.ev, b.la, b.hcx, b.hcy, b.stand, b.res, b.dist);
    rb.src = b; list.push(rb);
  }
  let fouls = 0;
  R.field(B3, list, 1, { crn: true, onPlay: (rb, play) => { rb.src.eb = TB[play.code] || 0; rb.src.done = true; } });
  for (const rb of list) if (!rb.src.done) fouls++;
  console.log('MLB balls in play of ' + D.hs.length + ' hitter-seasons: ' + list.length + ' replayed; ' + kept + ' Denver home balls and ' + noDir +
    ' with no direction kept real; ' + fouls + ' called foul by the engine kept real');
  const ev = (b) => L.WB[b.eb];
  const out = { terciles: [] };
  const p1 = (x) => (100 * x).toFixed(1), f3 = (x) => x.toFixed(3), f2 = (x) => (x >= 0 ? '+' : '') + x.toFixed(2);
  for (const t of [0, 1, 2, -1]) {
    const hs = t < 0 ? D.hs : D.hs.filter((h) => h.tercile === t);
    const name = t < 0 ? 'all' : ['low', 'middle', 'high'][t] + ' power';
    const G = L.GROUPS.map(() => ({ n: 0, rh: 0, eh: 0, rw: 0, ew: 0 }));
    for (const h of hs) for (const b of h.balls) { const g = G[L.groupOf(b.ev, b.la)]; g.n++; g.rh += b.b > 0; g.eh += b.eb > 0; g.rw += b.w; g.ew += ev(b); }
    const real = L.slopeRuns(hs, (h) => h.w), rep = L.slopeRuns(hs, (h) => L.wobaWith(h, ev));
    const parts = L.GROUPS.map((g, i) => ({ name: g[0], real: L.slopeRuns(hs, (h) => h.balls.reduce((a, b) => a + (L.groupOf(b.ev, b.la) === i ? b.w : 0), 0) / h.pa),
      rep: L.slopeRuns(hs, (h) => h.balls.reduce((a, b) => a + (L.groupOf(b.ev, b.la) === i ? ev(b) : 0), 0) / h.pa) }));
    const wr = L.mean(hs, (h) => h.w), we = L.mean(hs, (h) => L.wobaWith(h, ev));
    out.terciles.push({ name, n: hs.length, real, rep, wr, we, groups: G.map((g, i) => Object.assign({ name: L.GROUPS[i][0] }, g)), parts });
    console.log('\n' + name + ' (' + hs.length + ' hitter-seasons): slope real ' + f2(real) + ', replayed ' + f2(rep) + '; wOBA real ' + f3(wr) + ', replayed ' + f3(we));
    console.log('  group: share %, hit rate real / replayed %, value real / replayed, slope part real / replayed');
    const n = G.reduce((a, g) => a + g.n, 0);
    G.forEach((g, i) => console.log('  ' + L.GROUPS[i][0].padEnd(24) + p1(g.n / n).padStart(5) + '  ' + p1(g.rh / g.n).padStart(5) + ' / ' + p1(g.eh / g.n).padStart(5) +
      '  ' + f3(g.rw / g.n) + ' / ' + f3(g.ew / g.n) + '  ' + f2(parts[i].real) + ' / ' + f2(parts[i].rep)));
  }
  // (c) bloops and soft fly balls: by real distance and direction; the engine's flight on the same balls
  const DB = [0, 150, 175, 200, 225, 250, 275, 300, 999];
  const kinds = [['bloops (60-80 mph, 15-35 deg)', (b) => L.isBloop(b.ev, b.la)], ['weak fly balls (25-50 deg, <80 mph)', (b) => b.la >= 25 && b.la < 50 && b.ev < 80],
    ['soft liners (10-25 deg, 80-95 mph)', (b) => b.la >= 10 && b.la < 25 && b.ev >= 80 && b.ev < 95]];
  out.kinds = [];
  for (const [kn, f] of kinds) {
    for (const t of [0, -1]) {
      const hs = t < 0 ? D.hs : D.hs.filter((h) => h.tercile === 0);
      const balls = []; for (const h of hs) for (const b of h.balls) if (f(b) && b.home !== 'COL' && b.hcx !== null && b.done) balls.push(b);
      const rows = DB.slice(1).map(() => ({ n: 0, rh: 0, eh: 0, de: 0, dr: 0, dn: 0 })), dirs = [0, 1, 2].map(() => ({ n: 0, rh: 0, eh: 0 }));
      for (const b of balls) {
        if (b.dist !== null) { let i = 0; while (i < DB.length - 2 && b.dist >= DB[i + 1]) i++; const r = rows[i]; r.n++; r.rh += b.b > 0; r.eh += b.eb > 0;
          const fl = B3.ball.flight({ ev: b.ev, la: b.la, sp: R.ballOf(b.ev, b.la, b.hcx, b.hcy, b.stand, b.res, b.dist).sp, pull: b.pull, spinZ: 0, airZ: 0 });
          if (fl.land) { r.de += fl.land.r; r.dr += b.dist; r.dn++; } }
        const d = dirs[b.dir]; d.n++; d.rh += b.b > 0; d.eh += b.eb > 0;
      }
      const tot = balls.length, rh = balls.filter((b) => b.b > 0).length, eh = balls.filter((b) => b.eb > 0).length;
      out.kinds.push({ kind: kn, who: t < 0 ? 'all' : 'low', n: tot, rh: rh / tot, eh: eh / tot, rows, dirs });
      console.log('\n' + kn + ', ' + (t < 0 ? 'all hitters' : 'low-power hitters') + ': ' + tot + ' balls, hit rate real ' + p1(rh / tot) + ' %, replayed ' + p1(eh / tot) + ' %');
      console.log('  by direction (pull / center / oppo): ' + dirs.map((d) => p1(d.rh / d.n) + '/' + p1(d.eh / d.n) + ' (' + d.n + ')').join('  '));
      console.log('  by real distance (ft): n, hit rate real / replayed %, distance real / engine flight');
      rows.forEach((r, i) => { if (r.n) console.log('    ' + (DB[i] + '-' + (DB[i + 1] === 999 ? '' : DB[i + 1])).padEnd(9) + String(r.n).padStart(6) + '  ' + p1(r.rh / r.n).padStart(5) + ' / ' + p1(r.eh / r.n).padStart(5) +
        '  ' + (r.dn ? (r.dr / r.dn).toFixed(0) + ' / ' + (r.de / r.dn).toFixed(0) : '-')); });
    }
  }
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(out));
})();
