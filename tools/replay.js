// Real batted balls through the engine's flight and fielding (step 1.5 task 6, Session 21). It checks nothing.
// Usage: node tools/replay.js DIR | --cache=CACHE [--years=2024,2025] [--skip-park=COL] [--part=flight,field,engine] [--games=600]
//        [--reps=2] [--tweak=file.js] [--side=batter|mirror] [--crn]
//   --cache=CACHE reads the balls in play from the audit cache (cache v2, docs/overhaul/runbook.md: it needs hit_distance_sc,
//   and stops with "needs audit-cache-v2" on a v1 cache) instead of raw CSV days (R2.3a). --years keeps those seasons;
//   --skip-park leaves out the balls of games whose home_team is one of the given teams (COL: Denver's altitude). Both work on
//   either source. The cache has no play text, so its bunts are the sacrifice bunts (events) and the bunt flag; a bunt hit or
//   out that isn't a sacrifice stays in (the CSV path drops it by its text).
//   DIR holds Statcast pitch-level days as CSV (Baseball Savant's search, one file a day; no player names are kept or printed):
//   curl -o DIR/2024-06-12.csv "https://baseballsavant.mlb.com/statcast_search/csv?all=true&hfGT=R%7C&game_date_gt=2024-06-12&game_date_lt=2024-06-12&type=details&player_type=pitcher"
//   Session 21 used 12 Wednesdays of 2024 (April 17 to September 18, every second week; 54,043 pitches, 9,374 balls in play).
// flight  every real air ball (10-70 degrees, 70+ mph, fair) through B3.ball.flight with its own exit speed, launch angle and
//         spray: the engine's distance against Statcast's (hit_distance_sc) and its home runs against the real ones, by exit
//         speed and launch angle
// field   every real ball in play through B3.ball.inPlay (average fielders, bases empty, each ball with a batter of its own side
//         from R2.3f1: a left-handed batter runs BALL.lefty quicker to first and the fielders shade to his pull side; --side=mirror
//         is the old way, a right-handed batter and a left-handed batter's ball mirrored): the share that are hits and the total
//         bases against what really happened, by exit speed and launch angle and by R2.3c4's groups, so the fielding is judged
//         on the same balls. --crn draws each ball's play from its own generator (for comparing two settings).
// engine  the engine's own balls in play from games between rated test teams through the same fielding, then the same balls
//         with each one's direction swapped for a real ball's of the same type (ground ball, line drive, fly ball, pop-up):
//         what the engine's exit speeds and launch angles would give with MLB's spray
// Spray from Statcast's hit coordinates: atan((hc_x - 125.42) / (198.27 - hc_y)), minus toward left field, x GBS for ground
// balls (under 10 degrees). For air balls the plain angle gives Savant's own pull / center / opposite shares (2024: line drives
// 38.7 / 36.9 / 24.4, fly balls 27.0 / 37.0 / 35.9). For ground balls Session 21 used 0.75 (Savant's pull shares, 48.9 / 38.6 /
// 12.4); Session 23 found that squeeze wrong on who fielded MLB's grounders (Statcast's hit_location, which needs no coordinates):
// replayed through the engine's fielders at 0.75 the pull-side corner infielder fields 15.9% of them [26.8], at 0.95 about 26%.
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const { averagePair, ratedPair } = require('./lib/testteams');
const cache = require('./lib/audit/cache');

const EVB = [0, 80, 90, 95, 100, 105, 200], LAB = [-90, -10, 0, 10, 20, 25, 30, 35, 40, 50, 90];
const GBS = 0.95; // ground balls' recorded angles x this (Session 23; Session 21 used 0.75)
const TB = { '1B': 1, '2B': 2, '3B': 3, HR: 4, single: 1, double: 2, triple: 3, home_run: 4 };

function parseLine(s) {
  const out = []; let cur = '', q = false;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (q) { if (ch === '"') { if (s[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += ch; }
    else if (ch === '"') q = true; else if (ch === ',') { out.push(cur); cur = ''; } else cur += ch;
  }
  out.push(cur);
  return out;
}

// One real ball in play from its Statcast fields (numbers already parsed): { ev, la, sp, stand, dist, res }.
function ballOf(ev, la, hcx, hcy, stand, res, dist) {
  return { ev: ev, la: la, stand: stand, res: res, dist: dist,
    sp: Math.atan2(hcx - 125.42, 198.27 - hcy) * 180 / Math.PI * (la < 10 ? GBS : 1) };
}
// The --years and --skip-park filters ({ years: [2024], skipPark: ['COL'] }), on a game date and a home team.
const keep = (opts, date, home) => (!opts.years || opts.years.includes(Number(String(date).slice(0, 4)))) &&
  (!opts.skipPark || !opts.skipPark.includes(home));

// Real balls in play from raw Statcast CSV days: { ev, la, sp, stand, dist, res } (bunts left out).
function readReal(dir, opts) {
  opts = opts || {};
  const balls = [];
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.csv'))) {
    const lines = fs.readFileSync(path.join(dir, f), 'utf8').replace(/^﻿/, '').split('\n');
    const ix = {};
    parseLine(lines[0]).forEach((h, i) => { ix[h] = i; });
    for (let li = 1; li < lines.length; li++) {
      if (!lines[li]) continue;
      const r = parseLine(lines[li]);
      if (r[ix.description] !== 'hit_into_play' || /bunt/i.test(r[ix.des])) continue;
      if (r[ix.launch_speed] === '' || r[ix.launch_angle] === '' || r[ix.hc_x] === '') continue;
      if (!keep(opts, r[ix.game_date], r[ix.home_team])) continue;
      balls.push(ballOf(+r[ix.launch_speed], +r[ix.launch_angle], +r[ix.hc_x], +r[ix.hc_y], r[ix.stand], r[ix.events],
        r[ix.hit_distance_sc] === '' ? null : +r[ix.hit_distance_sc]));
    }
  }
  return balls;
}

// The same balls from the audit cache (tools/lib/audit/cache.js; R2.3a). Rejects a cache without hit_distance_sc (v1).
const CACHE_COLS = ['game_date', 'home_team', 'description', 'bunt', 'events', 'stand', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'];
async function readCache(dir, opts) {
  opts = opts || {};
  if (!cache.manifest(dir).columns.some((c) => c.name === 'hit_distance_sc')) {
    throw new Error(dir + ' has no hit_distance_sc column: replay.js --cache needs audit-cache-v2 (docs/overhaul/runbook.md, v2)');
  }
  const balls = [];
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play' || r.bunt || /bunt/.test(r.events || '')) return;
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null) return;
    if (!keep(opts, r.game_date, r.home_team)) return;
    balls.push(ballOf(r.launch_speed, r.launch_angle, r.hc_x, r.hc_y, r.stand, r.events, r.hit_distance_sc));
  }, { years: opts.years, cols: CACHE_COLS });
  return balls;
}

// R2.3c3 (Claude's default, a fix): a ball past the table's last edge (Statcast's launch angle reaches 90 and below -90 on the
// cache's balls) goes in the edge cell; it used to run past the table and stop the field part on audit-cache-v2.
function cellOf(ev, la) {
  let i = 0; while (i < EVB.length - 2 && ev >= EVB[i + 1]) i++;
  let j = 0; while (j < LAB.length - 2 && la >= LAB[j + 1]) j++;
  return [i, j];
}
const f3 = (x) => (Number.isFinite(x) ? x.toFixed(3).replace(/^0/, '') : '  - ');

function flightPart(B3, real) {
  const EV = [70, 85, 95, 100, 105, 125], LA = [10, 20, 25, 30, 35, 40, 50, 70];
  const cells = EV.slice(1).map(() => LA.slice(1).map(() => ({ n: 0, dr: 0, de: 0, dn: 0, hr: 0, ehr: 0 })));
  let sq = 0, n = 0, hr = 0, ehr = 0;
  for (const b of real) {
    if (b.la < 10 || b.la >= 70 || b.ev < 70 || Math.abs(b.sp) > 45) continue;
    // R2.3c3: no carry draws (spinZ, airZ 0): a real ball flies at the spread's middle, so the replay is the same every run.
    const f = B3.ball.flight({ ev: b.ev, la: b.la, sp: b.sp, pull: b.stand === 'R' ? -b.sp : b.sp, L: b.stand === 'L', spinZ: 0, airZ: 0 });
    let i = 0; while (b.ev >= EV[i + 1]) i++;
    let j = 0; while (b.la >= LA[j + 1]) j++;
    const c = cells[i][j];
    c.n++;
    if (b.res === 'home_run') { c.hr++; hr++; }
    if (f.hr) { c.ehr++; ehr++; }
    if (b.dist !== null && f.land) { c.dr += b.dist; c.de += f.land.r; c.dn++; sq += (b.dist - f.land.r) ** 2; n++; }
  }
  console.log('Flight: real air balls (10-70 degrees, 70+ mph, fair) through B3.ball.flight. Home runs: engine ' + ehr + ', real ' + hr +
    '; distance gap ' + Math.sqrt(sq / n).toFixed(1) + ' ft rms');
  console.log('  cells: balls, distance real/engine (ft), home runs % real/engine; rows exit speed from ' + EV.slice(0, -1).join(', ') +
    ' mph, columns launch angle from ' + LA.slice(0, -1).join(', '));
  cells.forEach((row, i) => console.log(String(EV[i]).padStart(5) + ' ' + row.map((c) => (c.n + '').padStart(4) + ' ' +
    (c.dr / c.dn).toFixed(0) + '/' + (c.de / c.dn).toFixed(0) + ' ' + (100 * c.hr / c.n).toFixed(0).padStart(2) + '/' +
    (100 * c.ehr / c.n).toFixed(0).padStart(2)).join(' |')));
}

// The groups R2.3c4 found the in-park gap in (state.md 207; R2.3f1): soft grounders, the other grounders, liners, bloops, the rest.
const GROUPS = ['soft grounders (<90 mph, <10 deg)', 'hard grounders (90+ mph, <10 deg)', 'liners (10-25 deg)', 'bloops (<80 mph, 35-50 deg)', 'other air balls'];
function groupOf(ev, la) { return la < 10 ? (ev < 90 ? 0 : 1) : la < 25 ? 2 : ev < 80 && la >= 35 && la < 50 ? 3 : 4; }

// A game paused at a swing by a batter of this side (average test teams), to play balls in play on.
function gameAt(B3, bats, seed) {
  const g = B3.game.create(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create(seed) }));
  let d = g.pending;
  while (!(d.kind === 'swing' && B3.pitch.who(g).bats === bats)) d = B3.game.answer(g, d.kind === 'swing' ? { swing: false } : B3.manager.cpu[d.kind](d, g));
  return g;
}
const zero = () => ({ n: 0, rh: 0, eh: 0, rtb: 0, etb: 0, r2: 0, e2: 0, rhr: 0, ehr: 0 });
function add(x, r, e) {
  x.n++; x.rh += r ? 1 : 0; x.eh += e ? 1 : 0; x.rtb += r; x.etb += e;
  if (r === 2) x.r2++; if (e === 2) x.e2++; if (r === 4) x.rhr++; if (e === 4) x.ehr++;
}

// Each ball through B3.ball.inPlay `reps` times; real outcomes (res) are counted when present.
// opts.side (R2.3f1): 'batter' (the default) plays each ball with a batter of its own side, so a left-handed batter's shorter run
//   to first (BALL.lefty) and the fielders' shade toward the right side count, and the ball keeps its own direction; 'mirror' is
//   the old way (every ball with a right-handed batter, a left-handed batter's ball mirrored). A ball with no side is right-handed.
// opts.crn: each ball's play draws from its own generator (seeded by its index and rep), so two runs with different constants
//   see the same random numbers. opts.mis(b): the ball's mishit loss (contact.mis; R2.3f5), else B3.ball maps its exit speed.
//   opts.prep(g, B3): called on each game before the balls (inputs for a sweep). opts.onPlay(b,
//   play, contact): called after each fair play.
function field(B3, balls, reps, opts) {
  opts = opts || {};
  const side = opts.side || 'batter';
  const games = { R: gameAt(B3, 'R', 'replay'), L: side === 'batter' ? gameAt(B3, 'L', 'replay-L') : null };
  if (opts.prep) for (const k of ['R', 'L']) if (games[k]) opts.prep(games[k], B3);
  const cells = EVB.slice(1).map(() => LAB.slice(1).map(() => ({ n: 0, rh: 0, eh: 0, rtb: 0, etb: 0 })));
  const t = zero(), groups = GROUPS.map(zero), stand = { R: zero(), L: zero() };
  for (let bi = 0; bi < balls.length; bi++) {
    const b = balls[bi];
    const lefty = b.stand === 'L';
    const g = side === 'batter' && lefty ? games.L : games.R;
    const sp = side === 'batter' || !lefty ? b.sp : -b.sp;
    const pull = side === 'batter' && lefty ? sp : -sp;
    const [i, j] = cellOf(b.ev, b.la);
    const c = cells[i][j], gr = groups[groupOf(b.ev, b.la)], st = stand[lefty ? 'L' : 'R'];
    for (let k = 0; k < reps; k++) {
      g.bases = [null, null, null]; g.outs = 0;
      if (opts.crn) g.rng = B3.rng.create('rpb:' + bi + ':' + k);
      const contact = { ev: b.ev, la: b.la, sp: sp, pull: pull, spinZ: 0, airZ: 0 }; // R2.3c3: no carry draws
      if (opts.mis) contact.mis = opts.mis(b); // R2.3f5: a mapped mishit loss of the fit's own shape (tools/mishitfit.js)
      const play = B3.ball.inPlay(g, contact, null);
      if (play.foul) continue;
      const e = TB[play.code] || 0, r = TB[b.res] || 0;
      c.n++; c.rh += r ? 1 : 0; c.eh += e ? 1 : 0; c.rtb += r; c.etb += e;
      add(t, r, e); add(gr, r, e); add(st, r, e);
      if (opts.onPlay) opts.onPlay(b, play, contact);
    }
  }
  return { cells, t, groups, stand, side };
}

// In-park hits and total bases per in-park ball (home runs out of both sides apart; state.md 204's bar).
function inPark(x) {
  return { rn: x.n - x.rhr, en: x.n - x.ehr, rh: (x.rh - x.rhr) / (x.n - x.rhr), eh: (x.eh - x.ehr) / (x.n - x.ehr),
    rtb: (x.rtb - 4 * x.rhr) / (x.n - x.rhr), etb: (x.etb - 4 * x.ehr) / (x.n - x.ehr) };
}
// Each group's part of the in-park gap: its in-park hits (TB) over all in-park balls, engine minus real; they sum to the gap.
function groupGaps(F) {
  const T = inPark(F.t);
  return F.groups.map((x, k) => ({ name: GROUPS[k], n: x.n, share: x.n / F.t.n, ip: inPark(x),
    dh: (x.eh - x.ehr) / T.en - (x.rh - x.rhr) / T.rn, dtb: (x.etb - 4 * x.ehr) / T.en - (x.rtb - 4 * x.rhr) / T.rn,
    d2: x.e2 / x.n - x.r2 / x.n }));
}

function fieldReport(title, F, real) {
  const t = F.t;
  console.log(title + ': hits per ball ' + (real ? f3(t.rh / t.n) + ' real, ' : '') + f3(t.eh / t.n) + (real ? ' engine' : '') +
    '; total bases ' + (real ? f3(t.rtb / t.n) + ' / ' : '') + f3(t.etb / t.n) + '; doubles ' + (real ? (100 * t.r2 / t.n).toFixed(1) + ' / ' : '') +
    (100 * t.e2 / t.n).toFixed(1) + '%; home runs ' + (real ? (100 * t.rhr / t.n).toFixed(1) + ' / ' : '') + (100 * t.ehr / t.n).toFixed(1) + '%');
  if (!real) return;
  // R2.3c4: the same on the balls kept in the park, each side apart (home runs left out of both the count and the hits;
  // state.md 204's clarified bar).
  const ip = (h, tb, hr) => ((h - hr) / (t.n - hr)).toFixed(4) + ' hits, ' + ((tb - 4 * hr) / (t.n - hr)).toFixed(4) + ' total bases';
  console.log('  kept in the park: real ' + ip(t.rh, t.rtb, t.rhr) + '; engine ' + ip(t.eh, t.etb, t.ehr));
  if (F.groups) {
    // R2.3f1: where the in-park gap lives (each group's in-park hits and TB over all in-park balls, engine minus real) and the sides.
    console.log('  by group (batter side: ' + F.side + '): share of balls; in-park hits and TB per ball real/engine; part of the in-park gap in hits and TB; doubles per ball real/engine');
    for (const x of groupGaps(F)) {
      console.log('    ' + x.name.padEnd(36) + (100 * x.share).toFixed(1).padStart(5) + '%  hits ' + f3(x.ip.rh) + '/' + f3(x.ip.eh) + '  TB ' + f3(x.ip.rtb) + '/' + f3(x.ip.etb) +
        '  gap ' + (x.dh >= 0 ? '+' : '') + x.dh.toFixed(4) + ' / ' + (x.dtb >= 0 ? '+' : '') + x.dtb.toFixed(4) +
        '  2B ' + (100 * F.groups[GROUPS.indexOf(x.name)].r2 / x.n).toFixed(1) + '/' + (100 * F.groups[GROUPS.indexOf(x.name)].e2 / x.n).toFixed(1) + '%');
    }
    for (const k of ['R', 'L']) {
      const p = inPark(F.stand[k]);
      if (F.stand[k].n) console.log('    batters ' + k + ': ' + F.stand[k].n + ' plays; in-park hits ' + p.rh.toFixed(4) + ' / ' + p.eh.toFixed(4) + ', TB ' + p.rtb.toFixed(4) + ' / ' + p.etb.toFixed(4));
    }
  }
  let err = 0;
  for (const row of F.cells) for (const c of row) if (c.n) err += c.n * ((c.eh - c.rh) / c.n) ** 2;
  console.log('  hits per ball, real/engine; rows exit speed from ' + EVB.slice(0, -1).join(', ') + ' mph, columns launch angle from ' +
    LAB.slice(0, -1).join(', ') + ' (weighted rms gap ' + f3(Math.sqrt(err / t.n)) + ')');
  F.cells.forEach((row, i) => console.log(String(EVB[i]).padStart(5) + ' ' + row.map((c) => f3(c.rh / c.n) + '/' + f3(c.eh / c.n)).join(' ')));
}

function engineBalls(B3, games) {
  const out = [];
  for (let n = 0; n < games; n++) {
    const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('bt:1:' + n)), { type: 'regular', rng: B3.rng.create('rp:' + n) }));
    for (const e of g.log) {
      if (e.e !== 'pitch' || e.r !== 'X' || e.ev === undefined || Math.abs(e.sp) > 45) continue;
      const bi = g.teams[e.h].inp[e.b], pi = g.teams[1 - e.h].inp[e.p];
      out.push({ ev: e.ev, la: e.la, sp: e.sp, stand: bi.bats === 'S' ? (pi.throws === 'L' ? 'R' : 'L') : bi.bats });
    }
  }
  return out;
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const cacheDir = opt('cache', null);
  const dir = cacheDir || argv.find((s) => !s.startsWith('--'));
  if (!dir) {
    console.log('usage: node tools/replay.js DIR | --cache=CACHE [--years=2024,2025] [--skip-park=COL] [--part=flight,field,engine] [--games=600] [--reps=2] [--tweak=file.js]');
    process.exit(1);
  }
  const list = (k) => { const v = opt(k, null); return v ? v.split(',').filter(Boolean) : null; };
  const filters = { years: list('years') && list('years').map(Number), skipPark: list('skip-park') };
  let real;
  try { real = cacheDir ? await readCache(cacheDir, filters) : readReal(dir, filters); }
  catch (e) { console.log('replay.js: ' + e.message); process.exit(1); }
  const parts = opt('part', 'flight,field,engine').split(',');
  const B3 = loadCore();
  B3.tune.BALL.live = 1; // real 2024 balls with 2024's ball (the league's livelier ball, BALL.live, is the owner's choice of Session 22)
  const tweak = opt('tweak', null);
  if (tweak) require(path.resolve(tweak))(B3);
  console.log('Real balls in play: ' + real.length + ' (' + (cacheDir ? 'cache ' : '') + dir +
    (filters.years ? '; seasons ' + filters.years.join(', ') : '') + (filters.skipPark ? '; without home games of ' + filters.skipPark.join(', ') : '') + ')\n');
  if (parts.includes('flight')) { flightPart(B3, real); console.log(''); }
  if (parts.includes('field')) {
    const side = opt('side', 'batter');
    fieldReport('Field: real balls through B3.ball.inPlay (' + (side === 'batter' ? "each with its batter's side" : 'right-handed view, left-handed balls mirrored') + ')',
      field(B3, real, +opt('reps', '2'), { side: side, crn: argv.includes('--crn') }), true);
    console.log('');
  }
  if (parts.includes('engine')) {
    const own = engineBalls(B3, +opt('games', '600'));
    fieldReport('Engine: its own ' + own.length + ' balls in play (rated test teams)', field(B3, own, 1), false);
    const type = (la) => (la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3);
    const pools = [[], [], [], []];
    for (const b of real) if (Math.abs(b.sp) <= 45) pools[type(b.la)].push(b.stand === 'L' ? b.sp : -b.sp); // pull side positive
    const rng = B3.rng.create('replay-spray');
    const swapped = own.map((b) => {
      const pool = pools[type(b.la)], pull = pool[rng.int(pool.length)];
      return Object.assign({}, b, { sp: b.stand === 'L' ? pull : -pull });
    });
    fieldReport('  the same balls with real directions', field(B3, swapped, 1), false);
    const sprayStats = (balls, sign) => [0, 1, 2].map((ty) => {
      const xs = balls.filter((b) => type(b.la) === ty).map((b) => (b.stand === 'L' ? b.sp : -b.sp) * sign);
      const m = xs.reduce((s, x) => s + x, 0) / xs.length;
      return ['ground balls', 'line drives', 'fly balls'][ty] + ' ' + m.toFixed(1) + ' / ' + Math.sqrt(xs.reduce((s, x) => s + (x - m) ** 2, 0) / xs.length).toFixed(1);
    }).join(', ');
    console.log('  spray toward the pull side, mean / sd in degrees: engine ' + sprayStats(own, 1) + '; real ' + sprayStats(real.filter((b) => Math.abs(b.sp) <= 45), 1));
  }
}

if (require.main === module) main();
module.exports = { readReal, readCache, field, cellOf, ballOf, groupOf, groupGaps, inPark, GROUPS, gameAt };
