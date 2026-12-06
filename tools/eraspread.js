// Starters' ERA spread and the league's level over seeded seasons, against MLB 2022-2026 (tools/lib/realera.js): the
// owner's ERA recalibration (Session 64). Prints; checks nothing.
// Usage: node tools/eraspread.js [--seeds=1,2,3,4,5,6] [--jobs=4] [--set=BALL.live=0.99] [--json=out.json]
//   --set (repeatable): overrides a B3.tune number for a trial (path below B3.tune, e.g. BALL.live).
// MLB in brackets: the range over its five seasons (lowest-highest season), or a pooled number where marked.
// Qualified: 1 inning a team game. Starters: 10+ starts and at least half their games starts. ERA+ is B3.stats' (park).
'use strict';
const { execFile } = require('child_process');
const path = require('path');
const fs = require('fs');

const argv = process.argv.slice(2);
const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const sets = argv.filter((s) => s.startsWith('--set=')).map((s) => s.slice(6));
const PLUS_BANDS = [['140+', (e) => e >= 140], ['115-139', (e) => e >= 115 && e < 140], ['85-114', (e) => e >= 85 && e < 115], ['under 85', (e) => e < 85]];
const ERA_BANDS = [['under 3', (e) => e < 3], ['3-4', (e) => e >= 3 && e < 4], ['4-5', (e) => e >= 4 && e < 5], ['5+', (e) => e >= 5]];

function applySets(B3) {
  for (const s of sets) {
    const [p, v] = s.split('='), keys = p.split('.');
    let o = B3.tune;
    for (const k of keys.slice(0, -1)) o = o[k];
    if (typeof o[keys[keys.length - 1]] !== 'number') throw new Error('not a number: ' + p);
    o[keys[keys.length - 1]] = +v;
  }
}

// One season: the numbers this tool compares, as JSON on stdout.
function one(seed) {
  const { loadCore } = require('./lib/load');
  const B3 = loadCore();
  applySets(B3);
  const L = B3.league.create(seed), S = B3.season.create(L, {});
  const opening = {};
  for (const t of L.teams) for (const id of S.org[t.id].rot) opening[id] = 1;
  const role = { s: { outs: 0, ER: 0, R: 0, BF: 0, BB: 0, K: 0, P: 0 }, r: { outs: 0, ER: 0, R: 0, BF: 0, BB: 0, K: 0, P: 0 } }, startOuts = {}, startP = {};
  let starts = 0, startsOutside = 0, startPitches = 0;
  const build = B3.box.build;
  B3.box.build = function (g) {
    const b = build(g);
    for (const t of b.teams) for (const p of t.pitching) {
      const k = p.GS ? 's' : 'r';
      role[k].outs += p.outs; role[k].ER += p.ER; role[k].R += p.R; role[k].BF += p.BF; role[k].BB += p.BB; role[k].K += p.K; role[k].P += p.P;
      if (p.GS) { startOuts[p.id] = (startOuts[p.id] || 0) + p.outs; startP[p.id] = (startP[p.id] || 0) + p.P; starts++; startPitches += p.P; if (!opening[p.id]) startsOutside++; }
    }
    return b;
  };
  B3.season.sim(L, S);
  B3.box.build = build;
  const C = B3.stats.constants(L, S), T = B3.stats.teams(L, S, C);
  const sum = (f) => T.reduce((a, t) => a + f(t), 0);
  const G = sum((t) => C.games[t.id]);
  const bat = { R: sum((t) => t.bat.R), H: sum((t) => t.bat.H), AB: sum((t) => t.bat.AB), PA: sum((t) => t.bat.PA), HR: sum((t) => t.bat.HR),
    D: sum((t) => t.bat['2B']), Tr: sum((t) => t.bat['3B']), K: sum((t) => t.bat.K), BB: sum((t) => t.bat.BB), HBP: sum((t) => t.bat.HBP),
    SB: sum((t) => t.bat.SB), CS: sum((t) => t.bat.CS) };
  const ER = sum((t) => t.pit.ER), RA = sum((t) => t.pit.R), BF = sum((t) => t.pit.BF), OUTS = sum((t) => t.pit.outs), NP = sum((t) => t.pit.P);
  const rows = B3.stats.players(L, S, 'pit', C).map((r) => ({ id: r.id, ip: r.line.outs / 3, g: r.line.G, gs: r.line.GS, era: r.rate.ERA, plus: r.rate.ERAplus,
    q: r.qualified, sIp: (startOuts[r.id] || 0) / 3, sP: startP[r.id] || 0, er: r.line.ER }));
  const hit = B3.stats.players(L, S, 'bat', C).map((r) => ({ q: r.qualified, pa: r.line.PA, avg: r.rate.AVG, slg: r.rate.SLG, hr: r.line.HR, sb: r.line.SB }));
  return { seed: seed, games: G, hit: hit, runs: bat.R / G, avg: bat.H / bat.AB, obp: C.OBP, slg: C.SLG, hr: bat.HR / G, doubles: bat.D / G, triples: bat.Tr / G,
    kPct: 100 * bat.K / bat.PA, bbPct: 100 * bat.BB / bat.PA, hbpPct: 100 * bat.HBP / bat.PA, sbAtt: (bat.SB + bat.CS) / G, sbPct: 100 * bat.SB / Math.max(1, bat.SB + bat.CS),
    era: C.ERA, earnedShare: ER / RA, paPerInning: 3 * BF / OUTS, pitchesPerPa: NP / BF, startersEra: 27 * role.s.ER / role.s.outs, relieversEra: 27 * role.r.ER / role.r.outs,
    startersIpShare: role.s.outs / (role.s.outs + role.r.outs), ipPerStart: role.s.outs / 3 / starts, pitchesPerStart: startPitches / starts,
    startersKPct: 100 * role.s.K / role.s.BF, relieversKPct: 100 * role.r.K / role.r.BF, startersBbPct: 100 * role.s.BB / role.s.BF,
    relieversBbPct: 100 * role.r.BB / role.r.BF, startersPaPerInning: 3 * role.s.BF / role.s.outs, startersPitchesPerPa: role.s.P / role.s.BF,
    startsOutside: startsOutside / starts, rows: rows };
}

function pct(xs, p) { const s = xs.slice().sort((a, b) => a - b), i = (s.length - 1) * p, lo = Math.floor(i); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (i - lo); }
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const f2 = (x) => x.toFixed(2), f1 = (x) => x.toFixed(1), f0 = (x) => Math.round(x) + '', f3 = (x) => x.toFixed(3).replace(/^0/, '');

function summary(seasons) {
  const R = require('./lib/realera');
  const Y = R.seasons;
  const mlb = (f) => { const v = Y.map((y) => f(y)); return [Math.min.apply(null, v), Math.max.apply(null, v)]; };
  const ours = (f) => { const v = seasons.map(f); return [mean(v), Math.min.apply(null, v), Math.max.apply(null, v)]; };
  const line = (name, f, g, fmt) => {
    const o = ours(f), m = mlb(g);
    const inside = o[0] >= m[0] - 1e-9 && o[0] <= m[1] + 1e-9;
    console.log('  ' + (name + ':').padEnd(34) + fmt(o[0]).padStart(7) + '  (' + fmt(o[1]) + '-' + fmt(o[2]) + ')  [' + fmt(m[0]) + '-' + fmt(m[1]) + ']' + (inside ? '' : '  off'));
  };
  console.log(seasons.length + ' seasons (seeds ' + seasons.map((s) => s.seed).join(', ') + ')' + (sets.length ? ', with ' + sets.join(', ') : '') +
    ': our mean (lowest-highest season) [MLB 2022-2026, lowest-highest season]');
  console.log('The league');
  const Lg = (k) => (y) => R.league[y][k];
  line('runs a team-game', (s) => s.runs, Lg('runs'), f2);
  line('AVG', (s) => s.avg, Lg('avg'), f3); line('OBP', (s) => s.obp, Lg('obp'), f3); line('SLG', (s) => s.slg, Lg('slg'), f3);
  line('home runs a team-game', (s) => s.hr, Lg('hr'), f2); line('doubles', (s) => s.doubles, Lg('doubles'), f2); line('triples', (s) => s.triples, Lg('triples'), f2);
  line('K %', (s) => s.kPct, Lg('kPct'), f1); line('BB %', (s) => s.bbPct, Lg('bbPct'), f1); line('HBP %', (s) => s.hbpPct, Lg('hbpPct'), f2);
  line('steal attempts a team-game', (s) => s.sbAtt, Lg('sbAtt'), f2); line('steals safe %', (s) => s.sbPct, Lg('sbPct'), f1);
  line('batters an inning', (s) => s.paPerInning, Lg('paPerInning'), f3);
  console.log('  pitches a batter: ' + f2(mean(seasons.map((s) => s.pitchesPerPa))) + ' [MLB 2024 3.87-3.88, tools/lib/real.js]');
  line('ERA', (s) => s.era, Lg('era'), f2); line('earned share of runs', (s) => s.earnedShare, Lg('earnedShare'), f3);
  line('starters\' ERA', (s) => s.startersEra, Lg('startersEra'), f2); line('relievers\' ERA', (s) => s.relieversEra, Lg('relieversEra'), f2);
  line('starters minus relievers', (s) => s.startersEra - s.relieversEra, (y) => R.league[y].startersEra - R.league[y].relieversEra, f2);
  line('starters\' share of innings', (s) => s.startersIpShare, Lg('startersIpShare'), f3);
  line('starters\' K %', (s) => s.startersKPct, Lg('startersKPct'), f1); line('relievers\' K %', (s) => s.relieversKPct, Lg('relieversKPct'), f1);
  line('starters\' BB %', (s) => s.startersBbPct, Lg('startersBbPct'), f1); line('relievers\' BB %', (s) => s.relieversBbPct, Lg('relieversBbPct'), f1);
  line('starters\' batters an inning', (s) => s.startersPaPerInning, Lg('startersPaPerInning'), f3);
  line('starters\' pitches a batter', (s) => s.startersPitchesPerPa, Lg('startersPitchesPerPa'), f2);
  line('innings a start', (s) => s.ipPerStart, Lg('ipPerStart'), f2); line('pitches a start', (s) => s.pitchesPerStart, Lg('pitchesPerStart'), f1);
  console.log('  starts by pitchers outside the opening rotations: ' + f1(100 * mean(seasons.map((s) => s.startsOutside))) + '%');

  console.log('Qualified hitters (3.1 plate appearances a team game)');
  const H = (s) => s.hit.filter((r) => r.q), Hk = (k) => (y) => R.hitters[y][k];
  const top = (xs, k) => xs.slice().sort((a, b) => b - a)[k - 1];
  line('qualified hitters', (s) => H(s).length, Hk('n'), f0);
  line('best AVG', (s) => top(H(s).map((r) => r.avg), 1), Hk('avgBest'), f3);
  line('AVG 90th pct', (s) => pct(H(s).map((r) => r.avg), 0.9), (y) => R.hitters[y].avg.p90, f3);
  line('AVG median', (s) => pct(H(s).map((r) => r.avg), 0.5), (y) => R.hitters[y].avg.p50, f3);
  line('.300 hitters', (s) => H(s).filter((r) => r.avg >= 0.2995).length, Hk('avg300'), f0);
  line('best SLG', (s) => top(H(s).map((r) => r.slg), 1), Hk('slgBest'), f3);
  line('SLG 90th pct', (s) => pct(H(s).map((r) => r.slg), 0.9), (y) => R.hitters[y].slg.p90, f3);
  line('SLG 75th pct', (s) => pct(H(s).map((r) => r.slg), 0.75), (y) => R.hitters[y].slg.p75, f3);
  line('SLG median', (s) => pct(H(s).map((r) => r.slg), 0.5), (y) => R.hitters[y].slg.p50, f3);
  line('.600 SLG', (s) => H(s).filter((r) => r.slg >= 0.5995).length, Hk('slg600'), f0);
  line('.550 SLG', (s) => H(s).filter((r) => r.slg >= 0.5495).length, Hk('slg550'), f0);
  line('.500 SLG', (s) => H(s).filter((r) => r.slg >= 0.4995).length, Hk('slg500'), f0);
  line('home-run leader', (s) => top(s.hit.map((r) => r.hr), 1), Hk('hrBest'), f0);
  line('5th most home runs', (s) => top(s.hit.map((r) => r.hr), 5), Hk('hr5th'), f0);
  line('40+ home runs', (s) => s.hit.filter((r) => r.hr >= 40).length, Hk('hr40'), f0);
  line('30+ home runs', (s) => s.hit.filter((r) => r.hr >= 30).length, Hk('hr30'), f0);
  line('steals leader', (s) => top(s.hit.map((r) => r.sb), 1), Hk('sbBest'), f0);
  line('30+ steals', (s) => s.hit.filter((r) => r.sb >= 30).length, Hk('sb30'), f0);
  console.log('Qualified starters (162+ innings)');
  const Q = (s) => s.rows.filter((r) => r.q);
  line('qualified a season', (s) => Q(s).length, (y) => R.qualified[y].n, f0);
  for (const [k, p] of [['best', 0], ['10th pct', 0.1], ['25th', 0.25], ['median', 0.5], ['75th', 0.75], ['90th', 0.9], ['worst', 1]]) {
    const mk = { best: 'min', '10th pct': 'p10', '25th': 'p25', median: 'p50', '75th': 'p75', '90th': 'p90', worst: 'max' }[k];
    const mk2 = { min: 'max', p10: 'p90', p25: 'p75', p50: 'p50', p75: 'p25', p90: 'p10', max: 'min' }[mk];
    line('ERA ' + k, (s) => pct(Q(s).map((r) => r.era), p), (y) => R.qualified[y].era[mk], f2);
    line('ERA+ ' + k, (s) => pct(Q(s).map((r) => r.plus), 1 - p), (y) => R.qualified[y].eraPlus[mk2], f0);
  }
  for (const [k, f] of ERA_BANDS) line('ERA ' + k, (s) => Q(s).filter((r) => f(r.era)).length, (y) => R.qualified[y].eraBands[k], f0);
  for (const [k, f] of PLUS_BANDS) line('ERA+ ' + k, (s) => Q(s).filter((r) => f(r.plus)).length, (y) => R.qualified[y].plusBands[k], f0);

  console.log('Starters (10+ starts, half their games or more)');
  const St = (s) => s.rows.filter((r) => r.gs >= 10 && r.gs * 2 >= r.g && r.plus > 0);
  line('starters a season', (s) => St(s).length, (y) => R.starters[y].n, f0);
  line('ERA median', (s) => pct(St(s).map((r) => r.era), 0.5), (y) => R.starters[y].era.p50, f2);
  line('ERA mean', (s) => mean(St(s).map((r) => r.era)), (y) => R.starters[y].era.mean, f2);
  line('ERA innings-weighted', (s) => 9 * St(s).reduce((a, r) => a + r.er, 0) / St(s).reduce((a, r) => a + r.ip, 0), (y) => R.starters[y].eraIpWeighted, f2);
  line('ERA+ median', (s) => pct(St(s).map((r) => r.plus), 0.5), (y) => R.starters[y].eraPlus.p50, f0);
  line('ERA+ 10th pct (good)', (s) => pct(St(s).map((r) => r.plus), 0.9), (y) => R.starters[y].eraPlus.p90, f0);
  line('ERA+ 90th pct (bad)', (s) => pct(St(s).map((r) => r.plus), 0.1), (y) => R.starters[y].eraPlus.p10, f0);
  console.log('Selection: starters by ERA+ (the starters\' innings they throw, their mean innings, how many qualify)');
  for (const [k, f] of PLUS_BANDS) {
    const g = (s) => St(s).filter((r) => f(r.plus));
    line(k + ': starters', (s) => g(s).length, (y) => R.selection[y][k].n, f0);
    line(k + ': share of starts\' innings', (s) => g(s).reduce((a, r) => a + r.sIp, 0) / s.rows.reduce((a, r) => a + r.sIp, 0), (y) => R.selection[y][k].startIpShare, f3);
    line(k + ': mean innings', (s) => mean(g(s).map((r) => r.ip).concat(g(s).length ? [] : [0])), (y) => R.selection[y][k].meanIp, f0);
    line(k + ': qualified', (s) => g(s).filter((r) => r.q).length, (y) => R.selection[y][k].qualified, f0);
    line(k + ': innings a start', (s) => g(s).reduce((a, r) => a + r.sIp, 0) / g(s).reduce((a, r) => a + r.gs, 0), (y) => R.selection[y][k].ipPerStart, f2);
    line(k + ': pitches a start', (s) => g(s).reduce((a, r) => a + r.sP, 0) / g(s).reduce((a, r) => a + r.gs, 0), (y) => R.selection[y][k].pitchesPerStart, f1);
  }
  console.log('Workloads');
  const W = (k) => (y) => R.workload[y][k], S10 = (s) => s.rows.filter((r) => r.gs >= 10 && r.gs * 2 >= r.g);
  line('30+ starts', (s) => S10(s).filter((r) => r.gs >= 30).length, W('gs30'), f0);
  line('150+ innings', (s) => s.rows.filter((r) => r.ip >= 150).length, W('ip150'), f0);
  line('180+ innings', (s) => s.rows.filter((r) => r.ip >= 180).length, W('ip180'), f0);
  line('most innings', (s) => Math.max.apply(null, s.rows.map((r) => r.ip)), W('maxIp'), f0);
  line('most starts', (s) => Math.max.apply(null, s.rows.map((r) => r.gs)), W('maxGs'), f0);
  const w28 = (s) => S10(s).filter((r) => r.gs >= 28);
  line('28+ starts: pitchers', (s) => w28(s).length, W('gs28'), f0);
  line('28+ starts: innings a start', (s) => w28(s).reduce((a, r) => a + r.sIp, 0) / w28(s).reduce((a, r) => a + r.gs, 0), W('gs28IpPerStart'), f2);
  line('28+ starts: pitches a start', (s) => w28(s).reduce((a, r) => a + r.sP, 0) / w28(s).reduce((a, r) => a + r.gs, 0), W('gs28PitchesPerStart'), f1);
  line('starts\' innings by others', (s) => 1 - S10(s).reduce((a, r) => a + r.sIp, 0) / s.rows.reduce((a, r) => a + r.sIp, 0), W('shortStarterShare'), f3);
}

if (opt('one', null)) {
  process.stdout.write(JSON.stringify(one(opt('one'))));
} else {
  const seeds = opt('seeds', '1,2,3,4,5,6').split(','), jobs = +opt('jobs', '4');
  const extra = sets.map((s) => '--set=' + s);
  const res = [];
  let next = 0, running = 0;
  const t0 = Date.now();
  const go = () => {
    while (running < jobs && next < seeds.length) {
      const seed = seeds[next++];
      running++;
      execFile(process.execPath, [__filename, '--one=' + seed].concat(extra), { maxBuffer: 1 << 28 }, (err, out, errOut) => {
        running--;
        if (err) { console.error('seed ' + seed + ': ' + (errOut || err.message)); process.exit(1); }
        res.push(JSON.parse(out));
        if (res.length === seeds.length) {
          res.sort((a, b) => seeds.indexOf(a.seed) - seeds.indexOf(b.seed));
          if (opt('json', null)) fs.writeFileSync(opt('json'), JSON.stringify(res));
          summary(res);
          console.log('(' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)');
        } else go();
      });
    }
  };
  go();
}
