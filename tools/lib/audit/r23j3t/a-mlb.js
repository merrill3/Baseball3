// R2.3j3t part (a): where MLB's triples come from. Measuring only: nothing here goes into tune.js.
//   cd <scratch worktree with the closest point + scratch-hook.patch> && node tools/lib/audit/r23j3t/a-mlb.js CACHE LBDIR > out/a.txt
//
// METHOD (written before any number of this packet was read; cuts fixed here, not after the data):
//   Data: audit-cache-v2, 2024, 2025 and 2026 (lib.js's balls in play, no bunts); the rate unit is a team-game (distinct game_pk x 2).
//   Every cut shows, for the cell: balls in play, triples per 1,000 balls in the cell, the cell's share of all triples, and
//   triples as a share of its doubles and triples together (T/(2B+3B): the "stretch" rate, which is what a double that becomes a triple
//   moves). Home runs stay in the balls in play (they are balls in play) and are shown as a column of their own.
//   1. The league: triples, doubles, home runs a team-game by season; the share of triples that are inside-the-park-like (no way to tell: not split).
//   2. Landing spot: direction (spray, minus toward left field; five bins at -45..-30..-12..12..30..45 degrees: left line, left gap,
//      center, right gap, right line) x distance (Statcast's hit_distance_sc: <200, 200-250, 250-300, 300-350, 350-400, 400+ ft).
//      And the same balls by the landing's distance short of the engine's fence at that spray (fence - distance: <0, 0-10, 10-30,
//      30-60, 60+ ft; the standard park's fence, B3.data.fenceAt, so the wall's own picture).
//   3. Exit speed x launch angle: exit speed <80, 80-90, 90-95, 95-100, 100-105, 105+ mph x launch angle <10, 10-20, 20-30, 30-40, 40+.
//   4. Hang time: Statcast's CSV has none. The engine's flight (B3.ball.flight, no carry draws; replay.js's flight part) of each air
//      ball (10-70 degrees, 70+ mph, fair) gives it: bins <2, 2-3, 3-4, 4-5, 5+ s; the engine's distance beside Statcast's for
//      the triples (the flight's own error, so the hang times can be read for what they are).
//   5. The fielder: the cache has no hit_location or fielder id, so "who picked it up" is the engine's outfielder nearest the landing
//      spot (B3.data.FIELD.pos, plus the closest point's BALL.ofDeep, along each one's angle), or, for a ball that lands short of the
//      outfielders (under 200 ft), the infielder-nearest label "IF". Triples and doubles by that label. (Part b gives the engine's own
//      fielder for the same balls.)
//   6. Sprint speed: Savant's leaderboard (ft/s) by batter and season. Terciles cut at the 1/3 and 2/3 quantiles of the balls'
//      own batters' speeds (balls with a speed); also speed bins <26, 26-27, 27-28, 28-29, 29+. Triples per 1,000 balls and T/(2B+3B),
//      all balls and the "gap-or-wall" balls (air balls, 10+ degrees, landing 250+ ft, not home runs). Balls with no speed are counted.
//   7. Parks: triples a team-game by the home team (home games only, both teams' triples), the 5 highest and 5 lowest, and the league's
//      rate without the 3 highest parks (the engine plays one standard park).
//   8. The batter's side: triples per 1,000 balls and T/(2B+3B) by right, left (switch hitters carry the side of the ball's `stand`).
'use strict';
const path = require('path');
const { loadCore } = require('../../load');
const L = require('./lib');

const bin = (x, edges) => { let i = 0; while (i < edges.length && x >= edges[i]) i++; return i; };
const lab = (edges, unit) => [('<' + edges[0]), ...edges.slice(1).map((e, i) => edges[i] + '-' + e), (edges[edges.length - 1] + '+')].map((s) => s + (unit || ''));

function cellTable(title, balls, rows, cols, rl, cl, tripleN) {
  console.log(title);
  console.log('  cell = balls | triples per 1,000 | share of all triples % | T/(2B+3B) %    (rows ' + rl.join(' / ') + ')');
  for (let i = 0; i < rows.n; i++) {
    const line = [];
    for (let j = 0; j < cols.n; j++) {
      const bs = balls.filter((b) => rows.of(b) === i && cols.of(b) === j);
      const t = bs.filter((b) => b.res === 'triple').length, d = bs.filter((b) => b.res === 'double').length;
      line.push((bs.length + '').padStart(6) + ' ' + L.f(1000 * t / Math.max(1, bs.length), 1).padStart(5) + ' ' + L.f(100 * t / tripleN, 1).padStart(4) + ' ' + L.f(100 * t / Math.max(1, t + d), 0).padStart(3));
    }
    console.log('  ' + rl[i].padEnd(9) + line.join(' |'));
  }
  console.log('  columns: ' + cl.join(' | '));
  console.log('');
}

(async () => {
  const [cacheDir, lbDir] = process.argv.slice(2);
  const B3 = loadCore();
  B3.tune.BALL.live = 1; // replay.js's setting: real balls with 2024's ball
  const balls = await L.readBalls(cacheDir, [2024, 2025, 2026]);
  const sprint = L.readSprint(lbDir);
  const T = (b) => b.res === 'triple', D = (b) => b.res === 'double';
  const nT = balls.filter(T).length, nD = balls.filter(D).length;
  const gamesBy = {}; const gset = {};
  for (const b of balls) { (gset[b.year] = gset[b.year] || new Set()).add(b.game); }
  const tg = (y) => 2 * (y ? gset[y].size : Object.values(gset).reduce((s, x) => s + x.size, 0));
  console.log('R2.3j3t (a): where MLB triples come from. Cache v2, 2024-2026, ' + balls.length + ' balls in play (no bunts); the engine at ' +
    (B3.tune.BALL.ofDeep ? 'the closest point (ofDeep ' + B3.tune.BALL.ofDeep + ' ft, grassOn ' + B3.tune.BALL.grassOn + ')' : 'the head') + ' for the flight and the fielders\n');
  console.log('1. The league, a team-game (the cache has only games with a ball in play row each; games = distinct game_pk):');
  for (const y of [2024, 2025, 2026]) {
    const bs = balls.filter((b) => b.year === y);
    console.log('   ' + y + ': team-games ' + tg(y) + ', triples ' + L.f(bs.filter(T).length / tg(y)) + ', doubles ' + L.f(bs.filter(D).length / tg(y)) + ', home runs ' + L.f(bs.filter((b) => b.res === 'home_run').length / tg(y)));
  }
  console.log('   all: triples ' + L.f(nT / tg()) + ' (' + nT + '), doubles ' + L.f(nD / tg()) + ' (' + nD + '); a triple is ' + L.f(100 * nT / (nT + nD), 1) + ' % of doubles and triples together\n');

  // 2. landing spot
  const withD = balls.filter((b) => b.dist !== null);
  console.log('2. Landing spot (Statcast distance; ' + (balls.length - withD.length) + ' balls have none and are left out of 2; ' + withD.filter(T).length + ' of ' + nT + ' triples have one)');
  const DIR = [-30, -12, 12, 30], DST = [200, 250, 300, 350, 400];
  cellTable('   direction x distance', withD, { n: 5, of: (b) => bin(b.sp, DIR) }, { n: 6, of: (b) => bin(b.dist, DST) },
    ['LF line', 'LF gap', 'center', 'RF gap', 'RF line'], lab(DST, ' ft'), withD.filter(T).length);
  const FEN = [0, 10, 30, 60];
  const shortOf = (b) => B3.data.fenceAt(b.sp) - b.dist;
  console.log('   by the landing\'s distance short of the fence (fence - distance; 0 or less is at or past it):');
  cellTable('   short of the fence x direction', withD.filter((b) => b.la >= 10), { n: 5, of: (b) => bin(shortOf(b), FEN) }, { n: 5, of: (b) => bin(b.sp, DIR) },
    ['<0', '0-10', '10-30', '30-60', '60+'], ['LF line', 'LF gap', 'center', 'RF gap', 'RF line'], withD.filter(T).length);

  // 3. EV x LA
  const EV = [80, 90, 95, 100, 105], LA = [10, 20, 30, 40];
  cellTable('3. Exit speed x launch angle (all balls in play)', balls, { n: 6, of: (b) => bin(b.ev, EV) }, { n: 5, of: (b) => bin(b.la, LA) },
    lab(EV, ' mph'), lab(LA, ' deg'), nT);

  // 4. hang time (engine's flight of the real air balls)
  const air = [];
  for (const b of balls) {
    if (b.la < 10 || b.la >= 70 || b.ev < 70 || Math.abs(b.sp) > 45) continue;
    const fl = B3.ball.flight({ ev: b.ev, la: b.la, sp: b.sp, pull: b.stand === 'R' ? -b.sp : b.sp, spinZ: 0, airZ: 0 });
    if (!fl.land) continue;
    air.push(Object.assign({ hang: fl.land.t, eland: fl.land.r, ewall: !!fl.wall, ehr: !!fl.hr }, b));
  }
  const HT = [2, 3, 4, 5];
  console.log('4. Hang time (the engine\'s flight of each real air ball, 10-70 deg, 70+ mph; ' + air.length + ' balls; ' + air.filter(T).length + ' triples)');
  const q = (xs, p) => L.f(L.quantile(xs, p), 2);
  for (const [nm, f] of [['triples', T], ['doubles', D], ['home runs', (b) => b.res === 'home_run'], ['all air balls', () => true]]) {
    const hs = air.filter(f).map((b) => b.hang);
    console.log('   ' + nm.padEnd(14) + 'hang time s p10 / p50 / p90: ' + q(hs, 0.1) + ' / ' + q(hs, 0.5) + ' / ' + q(hs, 0.9) + '   engine distance p50 ' + L.f(L.quantile(air.filter(f).map((b) => b.eland), 0.5), 0) + ' ft, Statcast ' +
      L.f(L.quantile(air.filter(f).filter((b) => b.dist !== null).map((b) => b.dist), 0.5), 0) + ' ft');
  }
  cellTable('   hang time x direction (air balls, not home runs)', air.filter((b) => b.res !== 'home_run'), { n: 5, of: (b) => bin(b.hang, HT) }, { n: 5, of: (b) => bin(b.sp, DIR) },
    lab(HT, ' s'), ['LF line', 'LF gap', 'center', 'RF gap', 'RF line'], air.filter(T).length);
  const tq = (xs) => (xs.length ? L.f(L.mean(xs), 2) : '-');
  console.log('   triples\' mean exit speed ' + tq(air.filter(T).map((b) => b.ev)) + ' mph, launch angle ' + tq(air.filter(T).map((b) => b.la)) + ' deg; doubles\' ' + tq(air.filter(D).map((b) => b.ev)) + ' / ' + tq(air.filter(D).map((b) => b.la)) + '\n');

  // 5. nearest outfielder to the landing spot
  const OF = ['LF', 'CF', 'RF'];
  const dp = B3.tune.BALL.ofDeep || 0;
  const pos = {};
  for (const p of OF) { const at = B3.data.FIELD.pos[p]; const r = Math.hypot(at[0], at[1]) + dp, a = Math.atan2(at[0], at[1]) * 180 / Math.PI; pos[p] = B3.data.polar(r, a); }
  const near = (b) => {
    const lr = b.dist, xy = B3.data.polar(lr, b.sp);
    if (lr < 200) return 'IF';
    let best = 'LF', bd = 1e9;
    for (const p of OF) { const d = Math.hypot(xy[0] - pos[p][0], xy[1] - pos[p][1]); if (d < bd) { bd = d; best = p; } }
    return best;
  };
  console.log('5. The outfielder nearest the landing spot (' + OF.map((p) => p + ' at ' + L.f(pos[p][0], 0) + ',' + L.f(pos[p][1], 0)).join('; ') + '; under 200 ft is IF)');
  for (const p of ['IF', 'LF', 'CF', 'RF']) {
    const bs = withD.filter((b) => near(b) === p), t = bs.filter(T).length, d = bs.filter(D).length;
    console.log('   ' + p + ': balls ' + bs.length + ', triples ' + t + ' (' + L.f(100 * t / withD.filter(T).length, 1) + ' % of triples), per 1,000 ' + L.f(1000 * t / bs.length, 2) + ', doubles ' + d + ', T/(2B+3B) ' + L.f(100 * t / Math.max(1, t + d), 1) + ' %');
  }
  console.log('');

  // 6. sprint speed
  const sp = (b) => sprint.get(b.year + '|' + b.batter);
  const withSp = balls.filter((b) => sp(b) !== undefined);
  const c1 = L.quantile(withSp.map(sp), 1 / 3), c2 = L.quantile(withSp.map(sp), 2 / 3);
  const gapWall = (b) => b.la >= 10 && b.res !== 'home_run' && b.dist !== null && b.dist >= 250;
  console.log('6. Sprint speed (Savant, ft/s; ' + (balls.length - withSp.length) + ' balls have no speed; ' + withSp.filter(T).length + ' of ' + nT + ' triples have one; tercile cuts ' + L.f(c1, 2) + ' / ' + L.f(c2, 2) + ')');
  const SPD = [26, 27, 28, 29];
  for (const [nm, bsIn, of, n, labs] of [
    ['terciles', withSp, (b) => (sp(b) < c1 ? 0 : sp(b) < c2 ? 1 : 2), 3, ['slow', 'middle', 'fast']],
    ['speed bins', withSp, (b) => bin(sp(b), SPD), 5, lab(SPD, ' ft/s')]]) {
    console.log('   ' + nm + ':  balls | triples per 1,000 | share of triples % | T/(2B+3B) %   ||   gap-or-wall balls (air, 250+ ft, no HR): balls | triples per 1,000 | T/(2B+3B) %');
    for (let i = 0; i < n; i++) {
      const bs = bsIn.filter((b) => of(b) === i), t = bs.filter(T).length, d = bs.filter(D).length;
      const gw = bs.filter(gapWall), gt = gw.filter(T).length, gd = gw.filter(D).length;
      console.log('   ' + labs[i].padEnd(11) + (bs.length + '').padStart(7) + ' ' + L.f(1000 * t / bs.length, 2).padStart(6) + ' ' + L.f(100 * t / withSp.filter(T).length, 1).padStart(5) + ' ' + L.f(100 * t / Math.max(1, t + d), 1).padStart(5) +
        '   ||' + (gw.length + '').padStart(7) + ' ' + L.f(1000 * gt / gw.length, 1).padStart(6) + ' ' + L.f(100 * gt / Math.max(1, gt + gd), 1).padStart(5));
    }
  }
  console.log('');

  // 7. parks
  const byHome = {};
  for (const b of balls) { const h = byHome[b.home] = byHome[b.home] || { t: 0, g: new Set(), d: 0 }; h.g.add(b.game); if (T(b)) h.t++; if (D(b)) h.d++; }
  const rows = Object.entries(byHome).map(([k, v]) => ({ k, t: v.t, d: v.d, g: v.g.size, rate: v.t / (2 * v.g.size), drate: v.d / (2 * v.g.size) })).sort((a, b) => b.rate - a.rate);
  console.log('7. Parks (home team; triples and doubles a team-game over every game played there; ' + rows.length + ' parks)');
  const show = (r) => '   ' + r.k.padEnd(4) + 'games ' + (r.g + '').padStart(4) + '  triples ' + L.f(r.rate) + '  doubles ' + L.f(r.drate);
  rows.slice(0, 5).forEach((r) => console.log(show(r)));
  console.log('   ...');
  rows.slice(-5).forEach((r) => console.log(show(r)));
  const top3 = new Set(rows.slice(0, 3).map((r) => r.k));
  const rest = rows.filter((r) => !top3.has(r.k));
  console.log('   league without ' + [...top3].join(', ') + ': triples ' + L.f(rest.reduce((s, r) => s + r.t, 0) / (2 * rest.reduce((s, r) => s + r.g, 0))) + ' (all ' + L.f(nT / tg()) + '); the 3 parks hold ' +
    L.f(100 * rows.filter((r) => top3.has(r.k)).reduce((s, r) => s + r.t, 0) / nT, 1) + ' % of triples in ' + L.f(100 * rows.filter((r) => top3.has(r.k)).reduce((s, r) => s + r.g, 0) / rows.reduce((s, r) => s + r.g, 0), 1) + ' % of the games');
  console.log('   spread of the 30 parks: p10 / p50 / p90 ' + L.f(L.quantile(rows.map((r) => r.rate), 0.1)) + ' / ' + L.f(L.quantile(rows.map((r) => r.rate), 0.5)) + ' / ' + L.f(L.quantile(rows.map((r) => r.rate), 0.9)) + '\n');

  // 8. side
  console.log('8. The batter\'s side (the ball\'s stand):');
  for (const s of ['R', 'L']) {
    const bs = balls.filter((b) => b.stand === s), t = bs.filter(T).length, d = bs.filter(D).length;
    console.log('   ' + s + ': balls ' + bs.length + ', triples per 1,000 ' + L.f(1000 * t / bs.length, 2) + ', T/(2B+3B) ' + L.f(100 * t / (t + d), 1) + ' %');
  }
})();
