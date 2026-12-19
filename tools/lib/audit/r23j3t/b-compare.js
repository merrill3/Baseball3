// R2.3j3t part (b), the report: MLB's balls against the engine's play of them, at the closest point and at the head. Measuring only.
//   node tools/lib/audit/r23j3t/b-compare.js CACHE LBDIR CLOSEST_PREFIX HEAD_PREFIX > out/b.txt
//   (the prefixes of b-engine.js's four part files: PREFIX-0.json ... PREFIX-3.json)
//
// METHOD (written before any b-engine number of this packet was read):
//   P(result) of a ball is its count of that result over the reps (6) divided by the reps; the engine's rate a team-game is the sum of
//   P over the real balls divided by the real team-games (distinct game_pk x 2), so it is "MLB's balls played by the engine's
//   fielders and runners, bases empty, with each batter's real sprint speed": the same units as MLB's own doubles and triples.
//   B1 Totals: triples, doubles and home runs a team-game, MLB / closest point / head; the share of the balls the engine called foul.
//   B2 Crosstab: by MLB's result (single, double, triple, home run, out), the engine's mean P of each result, closest and head.
//   B3 Landing spot: triples per 1,000 balls in part (a)'s direction x distance cells, MLB / closest / head; by sprint speed tercile
//      (a's cuts: the 1/3 and 2/3 quantiles of the balls' batters' speeds) and by side; by the real ball's type (ground under 10
//      degrees, line drive 10-25, fly 25-50, pop 50+) as a rate of the balls' triples.
//   B4 The stretch (outfield-hit code only, i.e. balls that were not caught or fielded as a ground ball by the infield): for each ball
//      the mean over its reps of the hook's fields. Classes by MLB's result and the engine's modal result (most reps; ties to the
//      higher base): MLB triple / engine triple, MLB triple / engine double, MLB triple / engine single, MLB double / engine double,
//      MLB double / engine triple. For every class and for each of the pickup fielders (LF, CF, RF, the modal one): balls, the mean
//      pickup distance, the ball's wall touch share, the seconds from contact to pickup (tp), pickup to release (rd), the throw to
//      third (thr3), the batter's arrival at third (bA3), the margin at third (m3 = tp + rd + thr3 + tag - bA3; additive, so the gap
//      between two classes splits exactly into those four), the sprint speed, and the share that went to third. The decision's
//      threshold: he goes when m3 > BALL.dare / 2 and m3 + N(0, judge) > BALL.dare (dare 0.08 s; judge 0.14 s at average).
//   B5 The gap, balls by balls: for the MLB triples, the engine's mean P(3B), and how much of the gap to P = 1 sits where: the balls
//      the engine caught or fielded in the infield (no hook), the balls that reached the outfield hit code with m3 under dare / 2
//      (can't go), the balls with m3 between dare / 2 and dare + 2 judge (a coin), and m3 over that (goes). The same for the MLB doubles
//      (their P(3B) is the engine's over-sending, a check on the other side).
//   B6 (added after B1-B5's first read, before B6's numbers were seen): the MLB triples by zone (ground balls under 10 degrees / air
//      balls; direction bins as in a: LF line, LF gap, center, RF gap, RF line): the balls, the engine's mean P of each result
//      (single, double, triple, home run, out/other), the share with no outfield-hit code (caught or fielded by the infield), and, for
//      the outfield hits, the mean pickup distance, the wall's share, tp, thr3, bA3 and m3. And the same by the real ball's distance
//      against the engine's fence at its spray (fence - Statcast distance: under 0 / 0-15 / 15-40 / 40+ ft), so what the wall does
//      to those balls can be read.
'use strict';
const fs = require('fs');
const L = require('./lib');
// Labels of the two engines (default: the closest point and the head); LAB_C="named set" LAB_H="closest point" compares two other trees.
const LC = process.env.LAB_C || 'closest point', LH = process.env.LAB_H || 'head';

function load(prefix) {
  const parts = [0, 1, 2, 3].map((i) => JSON.parse(fs.readFileSync(prefix + '-' + i + '.json', 'utf8')));
  const reps = parts[0].reps, N = parts[0].N;
  const cnt = new Uint8Array(5 * N), diag = {};
  for (const p of parts) { cnt.set(p.cnt, 5 * p.lo); Object.assign(diag, p.diag); }
  return { reps, N, cnt, diag, tag: parts[0].tag, label: parts[0].engine, ofDeep: parts[0].ofDeep, grassOn: parts[0].grassOn };
}
const bin = (x, edges) => { let i = 0; while (i < edges.length && x >= edges[i]) i++; return i; };
const med = (xs) => (xs.length ? L.quantile(xs, 0.5) : NaN);

(async () => {
  const [cacheDir, lbDir, pc, ph] = process.argv.slice(2);
  const balls = await L.readBalls(cacheDir, [2024, 2025, 2026]);
  const sprint = L.readSprint(lbDir);
  const E = { C: load(pc), H: load(ph) };
  const N = balls.length;
  if (E.C.N !== N || E.H.N !== N) throw new Error('ball counts differ');
  const games = new Set(balls.map((b) => b.game)).size, TG = 2 * games, reps = E.C.reps;
  const P = (e, i, k) => e.cnt[5 * i + k] / reps; // k: 0 1B, 1 2B, 2 3B, 3 HR, 4 other
  const RES = { single: 0, double: 1, triple: 2, home_run: 3 };
  const real = (b) => (RES[b.res] === undefined ? 4 : RES[b.res]);
  const NAME = ['single', 'double', 'triple', 'home run', 'out/other'];
  console.log('R2.3j3t (b): the engine\'s play of MLB\'s balls (cache v2 2024-2026, ' + N + ' balls, ' + TG + ' team-games, ' + reps + ' reps each, real sprint speeds).');
  console.log(LC + ': ofDeep ' + E.C.ofDeep + ', grassOn ' + E.C.grassOn + '; ' + LH + ': ofDeep ' + E.H.ofDeep + ', grassOn ' + E.H.grassOn + '\n');

  // B1
  console.log('B1. A team-game (MLB / ' + LC + ' / ' + LH + '):');
  for (const [k, nm] of [[2, 'triples'], [1, 'doubles'], [3, 'home runs'], [0, 'singles']]) {
    let m = 0, c = 0, h = 0;
    for (let i = 0; i < N; i++) { if (real(balls[i]) === k) m++; c += P(E.C, i, k); h += P(E.H, i, k); }
    console.log('   ' + nm.padEnd(10) + L.f(m / TG) + ' / ' + L.f(c / TG) + ' / ' + L.f(h / TG));
  }
  let fo = 0; for (let i = 0; i < N; i++) { let s = 0; for (let k = 0; k < 5; k++) s += E.C.cnt[5 * i + k]; fo += reps - s; }
  console.log('   foul in the engine (closest): ' + L.f(100 * fo / (reps * N), 2) + ' % of replays\n');

  // B2
  console.log('B2. MLB\'s result -> the engine\'s mean P of each result (' + LC + ' | ' + LH + '); rows MLB:');
  console.log('   ' + 'MLB result'.padEnd(11) + 'balls'.padStart(7) + '  ' + NAME.map((n) => n.padStart(9)).join('') + '  |' + NAME.map((n) => n.padStart(9)).join(''));
  for (let r = 0; r < 5; r++) {
    const idx = []; for (let i = 0; i < N; i++) if (real(balls[i]) === r) idx.push(i);
    const row = (e) => NAME.map((n, k) => L.f(idx.reduce((s, i) => s + P(e, i, k), 0) / idx.length).padStart(9)).join('');
    console.log('   ' + NAME[r].padEnd(11) + (idx.length + '').padStart(7) + '  ' + row(E.C) + '  |' + row(E.H));
  }
  console.log('');

  // B3
  const DIR = [-30, -12, 12, 30], DST = [200, 250, 300, 350, 400];
  const dirLab = ['LF line', 'LF gap', 'center', 'RF gap', 'RF line'], dstLab = ['<200', '200-250', '250-300', '300-350', '350-400', '400+'];
  const cut = (xs) => [L.quantile(xs, 1 / 3), L.quantile(xs, 2 / 3)];
  const spdOf = (b) => sprint.get(b.year + '|' + b.batter);
  const [c1, c2] = cut(balls.filter((b) => spdOf(b) !== undefined).map(spdOf));
  function rateTable(title, rowsN, rowLab, colsN, colLab, rowOf, colOf, ok) {
    console.log(title + ' (triples per 1,000 balls: MLB / ' + LC + ' / ' + LH + ')');
    console.log('   ' + ''.padEnd(9) + colLab.map((c) => c.padStart(21)).join(''));
    for (let r = 0; r < rowsN; r++) {
      const line = [];
      for (let c = 0; c < colsN; c++) {
        let n = 0, m = 0, ec = 0, eh = 0;
        for (let i = 0; i < N; i++) {
          const b = balls[i];
          if (!ok(b) || rowOf(b) !== r || colOf(b) !== c) continue;
          n++; if (b.res === 'triple') m++; ec += P(E.C, i, 2); eh += P(E.H, i, 2);
        }
        line.push((L.f(1000 * m / Math.max(1, n), 1) + '/' + L.f(1000 * ec / Math.max(1, n), 1) + '/' + L.f(1000 * eh / Math.max(1, n), 1)).padStart(21));
      }
      console.log('   ' + rowLab[r].padEnd(9) + line.join(''));
    }
    console.log('');
  }
  rateTable('B3a. Direction x distance (Statcast distance)', 5, dirLab, 6, dstLab, (b) => bin(b.sp, DIR), (b) => bin(b.dist, DST), (b) => b.dist !== null);
  rateTable('B3b. Sprint speed tercile x side (cuts ' + L.f(c1, 2) + ' / ' + L.f(c2, 2) + ' ft/s)', 3, ['slow', 'middle', 'fast'], 2, ['R batter', 'L batter'],
    (b) => (spdOf(b) < c1 ? 0 : spdOf(b) < c2 ? 1 : 2), (b) => (b.stand === 'L' ? 1 : 0), (b) => spdOf(b) !== undefined);
  rateTable('B3c. The ball\'s type x direction', 4, ['ground <10', 'liner 10-25', 'fly 25-50', 'pop 50+'], 5, dirLab,
    (b) => bin(b.la, [10, 25, 50]), (b) => bin(b.sp, DIR), () => true);
  // triples by type, share of triples
  {
    const m = [0, 0, 0, 0], c = [0, 0, 0, 0], h = [0, 0, 0, 0];
    for (let i = 0; i < N; i++) { const t = bin(balls[i].la, [10, 25, 50]); if (balls[i].res === 'triple') m[t]++; c[t] += P(E.C, i, 2); h[t] += P(E.H, i, 2); }
    const s = (a) => a.reduce((x, y) => x + y, 0);
    console.log('   triples by the ball\'s type, share % (ground / liner / fly / pop), MLB: ' + m.map((x) => L.f(100 * x / s(m), 1)).join(' / ') + '; ' + LC + ': ' + c.map((x) => L.f(100 * x / s(c), 1)).join(' / ') + '; ' + LH + ': ' + h.map((x) => L.f(100 * x / s(h), 1)).join(' / '));
    console.log('   and a team-game: MLB ' + m.map((x) => L.f(x / TG)).join(' / ') + '; ' + LC + ' ' + c.map((x) => L.f(x / TG)).join(' / ') + '; ' + LH + ' ' + h.map((x) => L.f(x / TG)).join(' / ') + '\n');
  }

  // B4 stretch anatomy, per engine
  for (const key of ['C', 'H']) {
    const e = E[key];
    console.log('B4 (' + (key === 'C' ? LC : LH) + '). The stretch: balls that reached the outfield hit code (a ball in the diag: ' + Object.keys(e.diag).length + ' of ' + N + ' balls).');
    const cls = (i) => {
      const b = balls[i], d = e.diag[i];
      if (!d) return null;
      const n = [0, 1, 2].map((k) => e.cnt[5 * i + k]);
      const modal = n[2] >= n[1] && n[2] >= n[0] && n[2] > 0 ? 3 : n[1] >= n[0] && n[1] > 0 ? 2 : 1;
      return { mlb: b.res === 'triple' ? 3 : b.res === 'double' ? 2 : b.res === 'single' ? 1 : 0, eng: modal };
    };
    const CL = [['MLB 3B / engine 3B', 3, 3], ['MLB 3B / engine 2B', 3, 2], ['MLB 3B / engine 1B', 3, 1], ['MLB 2B / engine 2B', 2, 2], ['MLB 2B / engine 3B', 2, 3], ['MLB 1B / engine 1B', 1, 1]];
    console.log('   class                 pos    balls  pick ft  wall%  tp s   rd s  thr3 s  bA3 s   m3 s  spd ft/s  to 3rd %');
    for (const [nm, m, en] of CL) {
      for (const pos of ['all', 'LF', 'CF', 'RF']) {
        const idx = [];
        for (let i = 0; i < N; i++) { const c = cls(i); if (c && c.mlb === m && c.eng === en && (pos === 'all' || e.diag[i].pos === pos)) idx.push(i); }
        if (idx.length < 20) continue;
        const av = (f) => L.mean(idx.map((i) => e.diag[i].s[f] / e.diag[i].n));
        console.log('   ' + nm.padEnd(21) + pos.padEnd(5) + (idx.length + '').padStart(7) + L.f(av('pick'), 0).padStart(8) + L.f(100 * av('wall'), 0).padStart(7) + L.f(av('tp'), 2).padStart(7) +
          L.f(av('rd'), 2).padStart(7) + L.f(av('thr3'), 2).padStart(7) + L.f(av('bA3'), 2).padStart(8) + L.f(av('m3'), 3).padStart(8) + L.f(av('spd'), 2).padStart(9) +
          L.f(100 * idx.reduce((s, i) => s + P(e, i, 2), 0) / idx.length, 0).padStart(9));
      }
    }
    console.log('');
  }

  // B5 the gap
  for (const key of ['C', 'H']) {
    const e = E[key], dare = 0.08, judge = 0.14;
    console.log('B5 (' + (key === 'C' ? LC : LH) + '). Where the MLB triples\' (and doubles\') engine P(3B) is lost, by what the engine did with the ball:');
    for (const [nm, which] of [['MLB triples', 'triple'], ['MLB doubles', 'double']]) {
      const idx = []; for (let i = 0; i < N; i++) if (balls[i].res === which) idx.push(i);
      const tot = idx.length;
      const g = { nodiag: [0, 0], cant: [0, 0], coin: [0, 0], goes: [0, 0] };
      for (const i of idx) {
        const d = e.diag[i];
        const grp = !d ? g.nodiag : (d.s.m3 / d.n) < dare / 2 ? g.cant : (d.s.m3 / d.n) < dare + 2 * judge ? g.coin : g.goes;
        grp[0]++; grp[1] += P(e, i, 2);
      }
      const p3 = idx.reduce((s, i) => s + P(e, i, 2), 0) / tot;
      console.log('   ' + nm + ': ' + tot + ' balls, mean P(3B) ' + L.f(p3));
      for (const [gn, lab] of [['nodiag', 'caught, or fielded in the infield (no outfield hit)'], ['cant', 'outfield hit, margin at third < ' + dare / 2 + ' s (cannot go)'], ['coin', 'margin ' + dare / 2 + ' to ' + (dare + 2 * judge).toFixed(2) + ' s (a coin)'], ['goes', 'margin over ' + (dare + 2 * judge).toFixed(2) + ' s (goes)']]) {
        console.log('      ' + lab.padEnd(58) + (g[gn][0] + '').padStart(6) + ' (' + L.f(100 * g[gn][0] / tot, 1) + ' %)  mean P(3B) ' + L.f(g[gn][1] / Math.max(1, g[gn][0])));
      }
    }
    console.log('');
  }

  // B6
  for (const key of ['C', 'H']) {
    const e = E[key];
    const DIRS = [-30, -12, 12, 30], dl = ['LF line', 'LF gap', 'center', 'RF gap', 'RF line'];
    const FEN = [0, 15, 40], fl = ['past the fence', '0-15 ft short', '15-40 short', '40+ short'];
    const B3 = require('../../load').loadCore();
    const zones = [];
    for (const [tn, tf] of [['ground', (b) => b.la < 10], ['air', (b) => b.la >= 10]]) {
      for (let d = 0; d < 5; d++) zones.push([tn + ' ' + dl[d], (b) => tf(b) && bin(b.sp, DIRS) === d]);
    }
    for (let k = 0; k < 4; k++) zones.push(['air, ' + fl[k], (b) => b.la >= 10 && b.dist !== null && bin(B3.data.fenceAt(Math.max(-45, Math.min(45, b.sp))) - b.dist, FEN) === k]);
    console.log('B6 (' + (key === 'C' ? LC : LH) + '). The MLB triples by zone: balls | engine mean P single, double, triple, HR, out | no outfield hit % | (outfield hits) pick ft, wall %, tp, thr3, bA3, m3');
    for (const [nm, fz] of zones) {
      const idx = []; for (let i = 0; i < N; i++) if (balls[i].res === 'triple' && fz(balls[i])) idx.push(i);
      if (idx.length < 15) continue;
      const pm = [0, 1, 2, 3, 4].map((k) => L.f(idx.reduce((s, i) => s + P(e, i, k), 0) / idx.length, 2)).join(' ');
      const dg = idx.filter((i) => e.diag[i]);
      const av = (fn) => L.mean(dg.map((i) => e.diag[i].s[fn] / e.diag[i].n));
      console.log('   ' + nm.padEnd(26) + (idx.length + '').padStart(5) + '  ' + pm + '  ' + L.f(100 * (1 - dg.length / idx.length), 0).padStart(4) + ' %   ' +
        L.f(av('pick'), 0).padStart(4) + L.f(100 * av('wall'), 0).padStart(5) + L.f(av('tp'), 2).padStart(6) + L.f(av('thr3'), 2).padStart(6) + L.f(av('bA3'), 2).padStart(7) + L.f(av('m3'), 2).padStart(7));
    }
    console.log('');
  }
})();
