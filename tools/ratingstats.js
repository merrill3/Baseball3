// Ratings against real stats (M1 step 1.5; DESIGN.md section 10, "Ratings measured against stats").
// Usage: node tools/ratingstats.js [--games=400] [--only=contact,velocity,...] [--seed=1] [--jobs=N]
//                                  [--tweak=file.js] [--json=out.json] [--part=sweep,pop] [--popteams=40]
//                                  [--html=page.html] [--value=calibrate.json] [--popkind=hitter|pitcher] [--version=v.31]
// For each rating it moves one side's players to 20, 30, ... 99 (everyone else at the average, 50, Balanced) and reads:
//   layer 1  the rating's own stat (the one that isolates its job) against the real ladder: the real
//            players' percentiles mirrored around the 50th (owner's choice, Session 8): 20 = the worst
//            player-season, 30 = 1st percentile, 40 = 5th, 50 = 25th, 60 = 50th, 70 = 75th, 80 = 95th,
//            90 = 99th, 99 = the best (tools/lib/real.js, 2024-2026)
//   layer 2  each unit's effect (per mph of fastball, ...) between 50 and 70, against the real slope
//   and the downstream stats (K%, BB%, AVG, OBP, SLG, exit speed ...) for reading.
// Direct physical inputs (bat speed, fastball speed, sprint speed, arm, Stamina) are read from the
// rating hooks without games. --json writes every number for the chart page. It checks nothing (exit 0).
// --part=pop adds the population check (layer 3); --html writes the chart page (tools/lib/ratingspage.js),
// with the equal-value tables from `node tools/calibrate.js --part=value --json=file` when --value=file.
'use strict';
const os = require('os');
const path = require('path');
const fs = require('fs');
const { fork } = require('child_process');

// R2.0a (the 50 anchor): the levels and the real ladder's anchors 10 lower (were 20 min, 30 p1, 40 p5, 50 p25, 60 p50, 70 p75,
// 80 p95, 90 p99, 99 max); the old 20 (MLB's worst) falls under the floor, so the ladder now starts at the 1st percentile.
const AVG = 50;
const LEVELS = [20, 30, 40, 50, 60, 70, 80, 89];
const ANCHOR = { 20: 'p1', 30: 'p5', 40: 'p25', 50: 'p50', 60: 'p75', 70: 'p95', 80: 'p99', 89: 'max' };
const FB = { FF: 1, SI: 1, FC: 1 };
const OFF = { SL: 1, CU: 1, CH: 1, FS: 1 };
// The swing curve (Session 15): bins of feet from the zone's edge (below 0 inside; upper bounds).
const CURVE_BINS = [-0.4, -0.2, 0, 0.2, 0.4, 0.7, 1, Infinity];
const CURVE_LABELS = ['i.4+', 'i.2-.4', 'i0-.2', 'o0-.2', 'o.2-.4', 'o.4-.7', 'o.7-1', 'o1+']; // i: inside the zone, o: off it

// Each rating: the side it changes (kind), its own stats (engine key, real key, sign: + when a higher
// rating means a higher real stat), and its per-unit check (engine x, engine y, real slope key).
const RATINGS = {
  contact: { kind: 'hitter', own: [['zContact', 'bat.iz_contact_percent', 1], ['whiff', 'bat.whiff_percent', -1]] },
  // Timing's job is squaring up (owner's choice, Session 11, from real data: whiff against 95+ mph is fastball whiff, Contact's);
  // whiff against 95+ stays in the report (whiff95) as a check of Contact and Velocity.
  timing: { kind: 'hitter', own: [['squared', 'track.squared_up_per_bat_contact', 1]] },
  launch: { kind: 'hitter', own: [['sweet', 'bat.sweet_spot_percent', 1], ['pu', 'bat.popups_percent', -1]] },
  // Raw Power's per-mph checks (step 1.5, owner's choice, Session 10: a faster bat costs accuracy, so each mph moves
  // whiffs, squared-up % and average exit speed as it does across real hitters).
  rawPower: { kind: 'hitter', own: [['batSpeed', 'track.avg_bat_speed', 1], ['maxEV', 'evbat.max_hit_speed', 1], ['ev50', 'evbat.ev50', 1], ['fast', 'track.hard_swing_rate', 1]],
    units: [['batSpeed', 'maxEV', 'batspeed.max_hit_speed'], ['batSpeed', 'ev50', 'batspeed.ev50'], ['batSpeed', 'ev', 'batspeed.avg_hit_speed'],
      ['batSpeed', 'whiff', 'batspeed.whiff_percent'], ['batSpeed', 'zContact', 'batspeed.iz_contact_percent'], ['batSpeed', 'k', 'batspeed.k_percent'],
      ['batSpeed', 'squared', 'batspeed.squared_up_per_bat_contact'], ['batSpeed', 'hard', 'batspeed.hard_hit_percent'],
      ['batSpeed', 'barrel', 'batspeed.barrel_batted_rate'], ['batSpeed', 'iso', 'batspeed.isolated_power']] },
  recognition: { kind: 'hitter', own: [['offWhiff', 'off.whiff_per_swing', -1], ['offChaseMinusFb', 'off.chase_minus_fb', -1]] },
  discipline: { kind: 'hitter', own: [['zMinusO', 'bat.zswing_minus_chase', 1], ['chase', 'bat.oz_swing_percent', -1]] },
  velocity: { kind: 'pitcher', own: [['fbSpeed', 'pit.ff_avg_speed', 1]],
    units: [['fbSpeed', 'k', 'dvelo.k_percent'], ['fbSpeed', 'whiff', 'velo.whiff_percent'], ['fbSpeed', 'ev', 'velo.exit_velocity_avg'], ['fbSpeed', 'hard', 'velo.hard_hit_percent']] },
  // Command's own stats: walk % and edge % (owner's choice, Session 14: meatball % follows zone %, so it moved to Aim).
  // Session 30 (M2 step 2.1a task 4): with contact over the heart and on the edge (real: tools/lib/real.js's attack, league totals).
  // Session 34 (step 2.1e item 3, owner's choice): first-pitch strike % as a third (a strike called, swung at, fouled or put in play
  // on 0-0, as Savant counts it).
  command: { kind: 'pitcher', own: [['bb', 'pit.bb_percent', -1], ['edge', 'pit.edge_percent', 1], ['fstrike', 'pit.f_strike_percent', 1]],
    extra: [['heart EV', 'heartEV', 1, 'heart.ev'], ['edge EV', 'edgeEV', 1, 'shadow.ev'], ['heart hard%', 'heartHard', 1, 'heart.hard'], ['edge hard%', 'edgeHard', 1, 'shadow.hard'],
      ['heart wOBAcon', 'heartWcon', 3, 'heart.wobacon'], ['edge wOBAcon', 'edgeWcon', 3, 'shadow.wobacon']] },
  deception: { kind: 'pitcher', own: [['chase', 'pit.oz_swing_percent', 1]] },
  // Session 36 (step 2.1g item 4, G2, owner's choice): against MLB's skill ladders (real.skill), not the season ladders.
  grades: { kind: 'pitcher', own: [['whiffSL', 'skill:type.SL.whiff', 1], ['whiffCH', 'skill:type.CH.whiff', 1], ['whiffCU', 'skill:type.CU.whiff', 1]] },
  speed: { kind: 'hitter', own: [['sprint', 'run.sprint_speed', 1], ['hpTo1b', 'run.hp_to_1b', -1]] },
  arm: { kind: 'hitter', own: [['armRF', 'arm.rf', 1], ['armSS', 'arm.ss', 1]] },
  // Stamina (Session 16): only the starter moves; his pitches and innings per start against real starters' (Baseball-Reference
  // 2024-2026, 10+ starts), and the pitches before fatigue it sets.
  stamina: { kind: 'pitcher', only: 'SP', own: [['pps', 'sp.pitches_per_start', 1], ['ipps', 'sp.innings_per_start', 1], ['staminaPitches', null, 1]] }
};

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return {
    games: parseInt(opt('games', '400'), 10),
    seed: opt('seed', '1'),
    jobs: parseInt(opt('jobs', String(os.cpus().length)), 10),
    only: opt('only', null),
    tweak: opt('tweak', null) ? path.resolve(opt('tweak')) : null,
    json: opt('json', null),
    parts: opt('part', 'sweep,pop').split(','),
    html: opt('html', null),
    value: opt('value', null),
    version: opt('version', null), // the chart page's version label (owner's choice, Session 31: v.31 on; one page a version)
    popTeams: parseInt(opt('popteams', '40'), 10),
    popKind: opt('popkind', null), // only the hitters' or the pitchers' population (Session 14)
    // Session 27: the population's players come from the league's generator (B3.players, M2 step 2.1a) unless --pop=test
    // (the test population of Sessions 8-26, kept for comparison).
    popFrom: opt('pop', 'gen')
  };
}

// ---- Measuring one condition (in a worker) ----
function newAcc() {
  return { games: 0, runs: 0, pa: 0, ab: 0, k: 0, bb: 0, hbp: 0, wp: 0, h1: 0, h2: 0, h3: 0, hr: 0, sf: 0,
    n: 0, zone: 0, sw: 0, zsw: 0, osw: 0, out: 0, contact: 0, zcontact: 0, ocontact: 0, whiff: 0, foul: 0,
    heart: 0, shadow: 0, chaseZ: 0, waste: 0, chase2: 0, waste2: 0, meat: 0, shTake: 0, shCalled: 0, fp: 0, fs: 0,
    fbN: 0, fbV: 0, offSw: 0, offWhiff: 0, offOut: 0, offOutSw: 0, fbOut: 0, fbOutSw: 0, sw95: 0, whiff95: 0,
    bySw: {}, byWhiff: {}, paBy: {}, nBy: {}, vBy: {}, curve: {}, zc: {}, azc: {},
    bip: 0, evSum: 0, evs: [], laSum: 0, laSq: 0, hard: 0, barrel: 0, sweet: 0, gb: 0, ld: 0, fb: 0, pu: 0, starts: 0, spPitches: 0, spOuts: 0,
    pull: 0, straight: 0, oppo: 0, squared: 0, blast: 0, fast: 0, batSpeedSum: 0, swings: 0 };
}

function barrel(ev, la) {
  if (ev < 98) return false;
  if (ev >= 116) return la >= 8 && la <= 50;
  const lo = ev < 100 ? 26 - (ev - 98) : 24 - (ev - 100);
  const hi = ev < 100 ? 30 + 1.5 * (ev - 98) : 33 + (ev - 100) * 17 / 16;
  return la >= lo && la <= hi;
}

// wOBA weights for a ball in play's result (2024's, as the stars' check; outs, errors and fielder's choices 0).
const WOBA = { '1B': 0.88, '2B': 1.25, '3B': 1.59, HR: 2.05 };
// Savant's attack zones, from the strike zone's half-width and half-height: heart inside 67%, shadow
// 67-133%, chase 133-200%, waste beyond. Meatball: the middle ninth of the zone (Claude's reading).
function attack(B3, x, z) {
  const Z = B3.data.ZONE, mid = (Z.top + Z.bottom) / 2, hh = (Z.top - Z.bottom) / 2;
  const u = Math.max(Math.abs(x) / Z.halfWidth, Math.abs(z - mid) / hh);
  const meat = Math.abs(x) <= Z.halfWidth / 3 && Math.abs(z - mid) <= hh / 3;
  return { zone: u <= 0.67 ? 'heart' : u <= 1.33 ? 'shadow' : u <= 2 ? 'chase' : 'waste', meat: meat };
}

// Counts one game's events for the side that bats (side 0: away bats) into accFor(e)'s accumulator.
function addGame(B3, g, side, accFor) {
  const S = B3.tune.SWING;
  const bt = g.teams[side], pt = g.teams[1 - side];
  let last = null; // the type of the last pitch (the one a plate appearance ends on)
  let lastAz = null; // Session 30: the attack zone of a ball put in play, for its result (wOBA on contact by zone)
  for (const e of g.log) {
    if (e.h !== side) continue;
    if (e.e === 'pitch') last = e.t;
    const a = accFor(e);
    if (!a) continue;
    if (e.e === 'pa') {
      a.pa++;
      if (last) a.paBy[last] = (a.paBy[last] || 0) + 1;
      last = null;
      const r = e.res;
      if (r === 'K') a.k++; else if (r === 'BB') a.bb++; else if (r === 'SF') a.sf++; else if (r === 'HBP') a.hbp++; // HBP from Session 37
      if (r === '1B') a.h1++; else if (r === '2B') a.h2++; else if (r === '3B') a.h3++; else if (r === 'HR') a.hr++;
      if (r !== 'BB' && r !== 'SF' && r !== 'HBP') a.ab++;
      if (lastAz) a.azc['w' + lastAz] = (a.azc['w' + lastAz] || 0) + (WOBA[r] || 0);
      lastAz = null;
      continue;
    }
    if (e.e !== 'pitch') continue;
    a.n++;
    const inZ = B3.data.inZone(e.x, e.z);
    const swung = e.r === 'S' || e.r === 'F' || e.r === 'X';
    const az = attack(B3, e.x, e.z);
    a[az.zone === 'chase' ? 'chaseZ' : az.zone]++;
    if (e.c.endsWith('-2') && (az.zone === 'chase' || az.zone === 'waste')) a[az.zone === 'chase' ? 'chase2' : 'waste2']++; // Session 36 (C2)
    if (az.meat) a.meat++;
    if (az.zone === 'shadow' && !swung) { a.shTake++; if (e.r === 'C') a.shCalled++; }
    if (FB[e.t]) { a.fbN++; a.fbV += e.v; }
    if (inZ) a.zone++; else { a.out++; if (OFF[e.t]) a.offOut++; if (FB[e.t]) a.fbOut++; }
    a.zc['n' + e.c] = (a.zc['n' + e.c] || 0) + 1; // zone % by count (Session 16)
    if (e.c === '0-0') { a.fp++; if (e.r !== 'B') a.fs++; } // first-pitch strikes (Session 34)
    a.nBy[e.t] = (a.nBy[e.t] || 0) + 1; // pitches by type (Session 34: usage by quality)
    a.vBy[e.t] = (a.vBy[e.t] || 0) + e.v; // and their speed (Session 34: the change-up's gap, as Savant's arsenal speeds)
    if (inZ) a.zc['z' + e.c] = (a.zc['z' + e.c] || 0) + 1;
    // The swing curve (Session 15): swings by feet from the zone's edge, before two strikes (e) and with two (t).
    const cb = (+e.c.split('-')[1] >= 2 ? 't' : 'e') + CURVE_BINS.findIndex((b) => B3.data.zoneEdge(e.x, e.z) < b);
    a.curve['n' + cb] = (a.curve['n' + cb] || 0) + 1;
    if (swung) a.curve['s' + cb] = (a.curve['s' + cb] || 0) + 1;
    if (!swung) continue;
    a.sw++;
    if (inZ) a.zsw++; else a.osw++;
    a.bySw[e.t] = (a.bySw[e.t] || 0) + 1;
    const bi = bt.inp[e.b];
    a.swings++;
    const bat = e.bat !== undefined ? e.bat : bi.bat.batSpeed; // this swing's bat speed (logged from step 1.5)
    a.batSpeedSum += bat;
    if (bat >= 75) a.fast++; // Savant's fast swing
    // Squared-up and blasts (Savant): exit speed against the most this swing could give (1.23 x bat speed +
    // 0.23 x pitch speed at the plate), on every contact with a measured exit speed (fouls too).
    if (e.ev !== undefined) {
      const sq = e.ev / (S.collision * e.v * S.plateShare + (1 + S.collision) * bat);
      if (sq >= 0.8) a.squared++;
      if (100 * sq + bat >= 164) a.blast++;
    }
    if (e.r === 'S') { a.whiff++; a.byWhiff[e.t] = (a.byWhiff[e.t] || 0) + 1; } else { a.contact++; if (inZ) a.zcontact++; else a.ocontact++; }
    if (e.r === 'F') a.foul++;
    if (OFF[e.t]) { a.offSw++; if (e.r === 'S') a.offWhiff++; }
    if (!inZ && OFF[e.t]) a.offOutSw++;
    if (!inZ && FB[e.t]) a.fbOutSw++;
    if (e.v >= 95) { a.sw95++; if (e.r === 'S') a.whiff95++; }
    if (e.r === 'X' && e.ev !== undefined) {
      // Contact by attack zone (Session 30): balls in play, exit speed, hard-hit; shadow split inside and outside the zone.
      const zk = az.zone === 'shadow' ? (inZ ? 'shadowIn' : 'shadowOut') : az.zone;
      for (const k of az.zone === 'shadow' ? [zk, 'shadow'] : [zk]) {
        a.azc['n' + k] = (a.azc['n' + k] || 0) + 1;
        a.azc['e' + k] = (a.azc['e' + k] || 0) + e.ev;
        if (e.ev >= 95) a.azc['h' + k] = (a.azc['h' + k] || 0) + 1;
      }
      lastAz = az.zone === 'shadow' ? 'shadow' : zk;
      a.bip++;
      a.evSum += e.ev; a.evs.push(e.ev);
      a.laSum += e.la; a.laSq += e.la * e.la;
      if (e.ev >= 95) a.hard++;
      if (barrel(e.ev, e.la)) a.barrel++;
      if (e.la >= 8 && e.la <= 32) a.sweet++;
      if (e.la < 10) a.gb++; else if (e.la < 25) a.ld++; else if (e.la <= 50) a.fb++; else a.pu++;
      const pi = pt.inp[e.p];
      const bats = bi.bats === 'S' ? (pi.throws === 'L' ? 'R' : 'L') : bi.bats;
      const toward = bats === 'R' ? -e.sp : e.sp; // plus is the pull side
      if (toward > 15) a.pull++; else if (toward < -15) a.oppo++; else a.straight++;
    }
  }
}

// The sweep: one side's players of cond.kind at rating cond.k = cond.L, everyone else at the average.
function measure(B3, cond, games, seed) {
  const { averagePair } = require('./lib/testteams');
  const a = newAcc();
  const side = cond.kind === 'hitter' ? 0 : 1; // the half we read: away bats (0) or away pitches (1)
  for (let n = 0; n < games; n++) {
    const teams = averagePair();
    for (const id in teams.away.players) {
      const p = teams.away.players[id];
      const kind = p.pitches ? 'pitcher' : 'hitter';
      if (kind !== cond.kind) continue;
      if (cond.only && p.role !== cond.only) continue; // Stamina moves only the starter (Session 16)
      if (cond.k === 'grades') for (const t in p.arsenal) p.arsenal[t].grade = cond.L;
      else if (cond.k) p.ratings[cond.k] = cond.L;
      if (cond.also) Object.assign(p.ratings, cond.also); // more ratings (the tendencies' payoff checks, Session 11)
      if (cond.tend) p.tendencies = Object.assign({}, p.tendencies, cond.tend);
    }
    const g = B3.game.sim(Object.assign(teams, { type: 'regular', rng: B3.rng.create('rs:' + seed + ':' + n) }));
    a.games++;
    a.runs += g.score[side === 0 ? 0 : 1];
    if (side === 1) { const sp = g.teams[0].live[g.teams[0].used[0]]; a.starts++; a.spPitches += sp.pitches; a.spOuts += sp.outs; }
    addGame(B3, g, side, () => a);
  }
  return a;
}

// The population check (layer 3): test players with realistic mixed ratings (Claude's default: about 12.2
// points per standard deviation around 60, so 40 and 80 are the 5th and 95th percentiles; the correlations below),
// each playing about a season against average
// opponents. Returns one accumulator per player (with his innings pitched for pitchers).
// The owner's choice (Session 10): ratings independent, except Raw Power and Contact lean opposite (POP_PC -0.3: power
// hitters tend to whiff more); pitchers independent too (Claude's reading). POPR and POPPC override them for experiments.
let POP_FROM = 'gen'; // set by main (Session 27)
const POP_SD = 12.2, POP_R = process.env.POPR !== undefined ? +process.env.POPR : 0;
// POP_PC: the correlation between Raw Power and Contact.
const POP_PC = process.env.POPPC !== undefined ? +process.env.POPPC : -0.3;
const POP_DC = process.env.POPDC !== undefined ? +process.env.POPDC : 0;
// How pitchers' traits go together (Session 19, the owner's choice: linked as MLB's are, "but not too much that star players
// don't exist"; the sizes are Claude's defaults, the largest that keep MLB starters' share of aces, K% 27+ with BB% 6.5 or
// less, 5.1% [5.9]): stuff leans against Command (POP_SC, the link between Command and his Velocity and grades taken together;
// about -0.08 with each one), and pitchers whose stuff gets chases lean Nibbler (POP_AIM). MLB starters 2024-2026: whiff % with
// walks +0.16, zone % with chase % -0.21 (selection: poor stuff with poor command doesn't stick; strategy: chase-getters nibble).
// POPSC and POPAIM override them for experiments.
const POP_SC = process.env.POPSC !== undefined ? +process.env.POPSC : -0.2;
const POP_AIM = process.env.POPAIM !== undefined ? +process.env.POPAIM : 0.4;
// Pitch shapes (Session 19): the spread of a pitch's shape and the share of it his own tilt carries (POPSHAPE and POPSHAPER for
// experiments).
const POP_SHAPE = process.env.POPSHAPE !== undefined ? +process.env.POPSHAPE : 0.35;
const POP_SHAPE_R = process.env.POPSHAPER !== undefined ? +process.env.POPSHAPER : 0.8;
function popRatings(rng, keys) {
  const common = rng.normal(0, 1), z = {}, out = {};
  for (const k of keys) z[k] = Math.sqrt(POP_R) * common + Math.sqrt(1 - POP_R) * rng.normal(0, 1);
  if (POP_PC && z.rawPower !== undefined && z.contact !== undefined) z.rawPower = POP_PC * z.contact + Math.sqrt(1 - POP_PC * POP_PC) * z.rawPower;
  // POPDC (experiments only, Session 15): a link between Discipline and Contact.
  if (POP_DC && z.discipline !== undefined && z.contact !== undefined) z.discipline = POP_DC * z.contact + Math.sqrt(1 - POP_DC * POP_DC) * z.discipline;
  // Session 19 (POP_SC): his Command leans against his stuff (his Velocity and grades together).
  if (POP_SC && z.command !== undefined) {
    const st = keys.filter((k) => k === 'velocity' || k.startsWith('g:'));
    const zs = st.reduce((t, k) => t + z[k], 0) / Math.sqrt(st.length);
    z.command = POP_SC * zs + Math.sqrt(1 - POP_SC * POP_SC) * z.command;
  }
  for (const k of keys) out[k] = Math.round(Math.max(20, Math.min(99, AVG + POP_SD * z[k])));
  return out;
}
function measurePop(B3, spec) {
  const { averagePair, HIT, PIT } = require('./lib/testteams');
  const rng = B3.rng.create('pop:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  const teams = averagePair();
  const draws = {};
  // Tendencies as in the rated test teams (step 1.5 task 4, Claude's default): Patient / Balanced / Aggressive hitters and
  // Nibbler / Balanced / Attacker pitchers at 1 : 2 : 1, from their own stream so the ratings draws stay the same.
  const srng = B3.rng.create('popstyle:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  const style = (words) => words[srng.weighted([1, 2, 1])];
  const prng = B3.rng.create('poppath:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  for (const id in teams.away.players) {
    const p = teams.away.players[id];
    if (spec.kind === 'hitter' && !p.pitches) p.tendencies = { aggressiveness: style(['Patient', 'Balanced', 'Aggressive']) };
    // Swing path (Session 11) from a third stream, so the other draws stay the same.
    if (spec.kind === 'hitter' && !p.pitches) p.tendencies.swingPath = ['Ground-ball', 'Level', 'Lift'][prng.weighted([1, 2, 1])];
    if (spec.kind === 'pitcher' && p.pitches) p.tendencies = { aim: style(['Nibbler', 'Balanced', 'Attacker']) };
  }
  // The starter's Stamina (Session 16) from a fourth stream, about 50 +- 12.2 (60 on Stamina's own scale before R2.0b); relievers keep the placeholders.
  const strng = B3.rng.create('popstam:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  for (const id in teams.away.players) {
    const p = teams.away.players[id];
    if (spec.kind === 'pitcher' && p.role === 'SP') p.ratings.stamina = Math.round(Math.max(10, Math.min(89, B3.ratings.AVG + POP_SD * strng.normal(0, 1))));
  }
  // Pitch shapes (Session 19, Claude's default; the rated test teams have them, the population had none): a pitcher's own tilt
  // shared by his pitches (POP_SHAPE_R of each pitch's variance) plus each pitch's own, POP_SHAPE x a standard normal, rounded to
  // 0.1 and kept within -1 to 1, from a fifth stream so the other draws stay the same.
  const shrng = B3.rng.create('popshape:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  for (const id in teams.away.players) {
    const p = teams.away.players[id];
    if (spec.kind !== 'pitcher' || !p.pitches || !POP_SHAPE) continue;
    const own = shrng.normal(0, 1);
    for (const t of p.pitches) {
      const z = Math.sqrt(POP_SHAPE_R) * own + Math.sqrt(1 - POP_SHAPE_R) * shrng.normal(0, 1);
      p.arsenal[t].shape = Math.round(Math.max(-1, Math.min(1, POP_SHAPE * z)) * 10) / 10;
    }
  }
  if (spec.from === 'gen') return measureGen(B3, spec, teams);
  for (const id in teams.away.players) {
    const p = teams.away.players[id];
    if (spec.kind === 'hitter' && !p.pitches) Object.assign(p.ratings, draws[id] = popRatings(rng, HIT));
    if (spec.kind === 'pitcher' && p.pitches) {
      const r = popRatings(rng, PIT.concat(p.pitches.map((t) => 'g:' + t)));
      for (const t of p.pitches) { p.arsenal[t].grade = r['g:' + t]; delete r['g:' + t]; }
      Object.assign(p.ratings, r);
      draws[id] = r;
    }
  }
  // Session 19 (POP_AIM): pitchers whose stuff gets chases (Deception and grades together) lean Nibbler; Aim comes from that lean
  // plus noise, cut at the 25th and 75th percentiles (still 1 : 2 : 1).
  if (POP_AIM && spec.kind === 'pitcher') {
    const arng = B3.rng.create('popaim:' + spec.seed + ':' + spec.team);
    for (const id in teams.away.players) {
      const p = teams.away.players[id];
      if (!p.pitches) continue;
      const zs = [(p.ratings.deception - AVG) / POP_SD].concat(p.pitches.map((t) => (p.arsenal[t].grade - AVG) / POP_SD));
      const st = zs.reduce((a, b) => a + b, 0) / Math.sqrt(zs.length);
      const za = -POP_AIM * st + Math.sqrt(1 - POP_AIM * POP_AIM) * arng.normal(0, 1);
      p.tendencies.aim = za < -0.674 ? 'Nibbler' : za > 0.674 ? 'Attacker' : 'Balanced';
    }
  }
  return playPop(B3, spec, teams, draws);
}

// Session 27 (M2 step 2.1a task 2): the population's players from the league's generator, as the league gets them: the
// test team's away side takes generated regulars at its lineup positions (hitters) or a generated starter and relievers
// in its staff's roles (pitchers), with their own hands, arsenals, shapes, tendencies, defense and running; everyone else
// stays average, as before. The generator's numbers are B3.players.GEN (--tweak can change them).
function measureGen(B3, spec, teams) {
  const ctx = B3.players.context(), grng = B3.rng.create('popgen:' + spec.seed + ':' + spec.kind + ':' + spec.team);
  const draws = {};
  const t = teams.away;
  if (spec.kind === 'hitter') {
    for (const slot of t.lineup) {
      const g = B3.players.hitter(grng, ctx, { pos: slot.pos }), p = t.players[slot.id];
      Object.assign(p, { bats: g.bats, throws: g.throws, ratings: g.ratings, tendencies: g.tendencies });
      draws[slot.id] = Object.assign({ age: g.age, pos: g.pos }, g.ratings);
    }
  } else {
    for (const id of [t.pitcher].concat(t.bullpen)) {
      const p = t.players[id], g = B3.players.pitcher(grng, ctx, { role: p.role });
      Object.assign(p, { bats: g.bats, throws: g.throws, pitches: g.pitches, arsenal: g.arsenal, ratings: g.ratings, tendencies: g.tendencies });
      const d = Object.assign({ age: g.age }, g.ratings);
      for (const ty of g.pitches) d['g:' + ty] = g.arsenal[ty].grade;
      draws[id] = d;
    }
  }
  return playPop(B3, spec, teams, draws);
}

function playPop(B3, spec, teams, draws) {
  // Each player's games are cut into "player-seasons" of CHUNK plate appearances (batters faced), so the
  // spread carries the same sampling noise as real seasons; a last piece of 250 or more counts too.
  const CHUNK = 500, side = spec.kind === 'hitter' ? 0 : 1;
  const chunks = {};
  const cur = (id) => {
    const list = chunks[id] = chunks[id] || [];
    if (!list.length || list[list.length - 1].pa >= CHUNK) { const a = newAcc(); a.outs = 0; a.er = 0; list.push(a); }
    return list[list.length - 1];
  };
  for (let n = 0; n < spec.games; n++) {
    const g = B3.game.sim(Object.assign(JSON.parse(JSON.stringify(teams)), { type: 'regular', rng: B3.rng.create('pg:' + spec.seed + ':' + spec.kind + ':' + spec.team + ':' + n) }));
    // Outs and runs first (they go to the chunk the plate appearance belongs to, before addGame counts it). Session 24 (the
    // review): a player's whole game goes to the chunk open when it starts, so a chunk closes only between games (it had moved
    // the rest of a game's plate appearances and pitches to a new chunk, mixing FIP's and pitches per start's games), and
    // caught-stealing outs count for the pitcher (they had been left out: about 0.9% of his outs).
    const starter = g.teams[0].used[0];
    const mine = {}, pick = (id) => mine[id] || (mine[id] = cur(id));
    let started = false;
    for (const e of g.log) {
      if (e.h !== side) continue;
      if (e.e === 'cs' && spec.kind === 'pitcher') { pick(e.p).outs++; continue; }
      if (e.e !== 'pa') continue;
      const a = pick(spec.kind === 'hitter' ? e.b : e.p);
      if (spec.kind === 'pitcher' && e.p === starter && !started) { a.starts++; started = true; }
      a.outs += e.out;
      if (spec.kind === 'pitcher') for (const sc of e.sc) { const r = pick(sc.p); r.runs++; r.er += sc.er; }
      a.games = 1;
    }
    addGame(B3, g, side, (e) => pick(spec.kind === 'hitter' ? e.b : e.p));
  }
  const out = [];
  for (const id in chunks) for (const a of chunks[id]) {
    if (a.starts) { a.spPitches = a.n; a.spOuts = a.outs; } // a starter's pitches and outs all come in his starts
    if (a.pa >= 250) out.push({ id: id, acc: a, ratings: draws[id] || null });
  }
  return out;
}

// Summary stats from an accumulator.
function stats(a) {
  const pc = (x, y) => (y ? 100 * x / y : NaN);
  const evs = a.evs.slice().sort((x, y) => x - y);
  const half = evs.slice(Math.floor(evs.length / 2));
  // Max exit speed per 400 batted balls (a regular's season), averaged over chunks.
  let maxSum = 0, chunks = 0;
  for (let i = 0; i + 400 <= a.evs.length; i += 400) { maxSum += Math.max.apply(null, a.evs.slice(i, i + 400)); chunks++; }
  if (!chunks && a.evs.length >= 100) { maxSum = Math.max.apply(null, a.evs); chunks = 1; } // a shorter season: its own max
  const h = a.h1 + a.h2 + a.h3 + a.hr;
  const laMean = a.laSum / a.bip;
  const out = {
    runs: a.runs / a.games, pa: a.pa,
    k: pc(a.k, a.pa), bb: pc(a.bb, a.pa), hbp: pc(a.hbp, a.pa), wp: pc(a.wp, a.pa), avg: h / a.ab, obp: (h + a.bb + a.hbp) / (a.pa), slg: (a.h1 + 2 * a.h2 + 3 * a.h3 + 4 * a.hr) / a.ab,
    iso: (a.h2 + 2 * a.h3 + 3 * a.hr) / a.ab,
    hrPa: pc(a.hr, a.pa), babip: (h - a.hr) / (a.ab - a.k - a.hr + a.sf),
    swing: pc(a.sw, a.n), zone: pc(a.zone, a.n), zSwing: pc(a.zsw, a.zone), chase: pc(a.osw, a.out),
    zMinusO: pc(a.zsw, a.zone) - pc(a.osw, a.out),
    whiff: pc(a.whiff, a.sw), zContact: pc(a.zcontact, a.zsw), oContact: pc(a.ocontact, a.osw), contactPct: pc(a.contact, a.sw),
    edge: pc(a.shadow, a.n), meatball: pc(a.meat, a.n), heart: pc(a.heart, a.n), framingStrike: pc(a.shCalled, a.shTake),
    fstrike: pc(a.fs, a.fp),
    // Session 36 (step 2.1g item 5, C2): the waste band's share of his pitches beyond the shadow, all counts and two strikes
    wasteShare: pc(a.waste, a.waste + a.chaseZ), wasteShare2: pc(a.waste2, a.waste2 + a.chase2),
    fbSpeed: a.fbV / a.fbN,
    offWhiff: pc(a.offWhiff, a.offSw), offChase: pc(a.offOutSw, a.offOut), fbChase: pc(a.fbOutSw, a.fbOut),
    offChaseMinusFb: pc(a.offOutSw, a.offOut) - pc(a.fbOutSw, a.fbOut), whiff95: pc(a.whiff95, a.sw95),
    ev: a.evSum / a.bip, ev50: half.reduce((x, y) => x + y, 0) / half.length, maxEV: chunks ? maxSum / chunks : NaN,
    ev90: evs[Math.floor(0.9 * evs.length)],
    hard: pc(a.hard, a.bip), barrel: pc(a.barrel, a.bip), sweet: pc(a.sweet, a.bip), la: laMean,
    pps: a.starts >= 10 ? a.spPitches / a.starts : NaN, ipps: a.starts >= 10 ? a.spOuts / 3 / a.starts : NaN, // per start (Session 16)
    laSd: Math.sqrt(a.laSq / a.bip - laMean * laMean),
    gb: pc(a.gb, a.bip), ld: pc(a.ld, a.bip), fb: pc(a.fb, a.bip), pu: pc(a.pu, a.bip),
    pull: pc(a.pull, a.bip), straight: pc(a.straight, a.bip), oppo: pc(a.oppo, a.bip),
    squared: pc(a.squared, a.contact), blast: pc(a.blast, a.contact), fast: pc(a.fast, a.swings), batSpeed: a.batSpeedSum / a.swings
  };
  // Contact by attack zone (Session 30): exit speed, hard-hit % and wOBA on contact over the heart and on the edge (shadow).
  const az = (k, z) => (a.azc['n' + z] ? (k === 'e' ? a.azc['e' + z] / a.azc['n' + z] : k === 'w' ? (a.azc['w' + z] || 0) / a.azc['n' + z] : pc(a.azc[k + z] || 0, a.azc['n' + z])) : NaN);
  Object.assign(out, { heartEV: az('e', 'heart'), edgeEV: az('e', 'shadow'), heartHard: az('h', 'heart'), edgeHard: az('h', 'shadow'),
    heartWcon: az('w', 'heart'), edgeWcon: az('w', 'shadow') });
  out.edgeGapEV = out.heartEV - out.edgeEV; out.edgeGapHard = out.heartHard - out.edgeHard; out.edgeGapWcon = out.heartWcon - out.edgeWcon;
  // Whiff % by pitch type, when 50+ plate appearances end on the type (as Savant's arsenal table).
  for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) out['whiff' + t] = (a.paBy[t] || 0) >= 50 ? pc(a.byWhiff[t] || 0, a.bySw[t]) : NaN;
  // Session 34 (step 2.1e item 5): his breaking and off-speed pitches' usage (share of his pitches) and whiff, 50+ PA ending on each.
  // Session 34 (step 2.1e item 8): his change-up's gap under the faster of his four-seam and sinker, as Savant measures it.
  const sp = (t) => (a.nBy[t] ? a.vBy[t] / a.nBy[t] : 0);
  out.fbTop = Math.max(sp('FF'), sp('SI'));
  out.chGap = (a.paBy.CH || 0) >= 50 && out.fbTop > 0 && a.nBy.CH ? out.fbTop - sp('CH') : NaN;
  out.offUse = ['SL', 'CU', 'CH', 'FS'].filter((t) => (a.paBy[t] || 0) >= 50 && a.bySw[t]).map((t) => ({ t: t, use: pc(a.nBy[t] || 0, a.n), whiff: pc(a.byWhiff[t] || 0, a.bySw[t]) }));
  return out;
}

// Change-ups by speed gap (Session 34, step 2.1e item 8): whiff % by mph of gap under his fastball, and whiff points per mph of
// gap at the same fastball, as tools/lib/realbuild.js measures MLB's (pitchingOnly).
function changeupReport(seasons, real) {
  const ch = seasons.filter((s) => Number.isFinite(s.chGap) && Number.isFinite(s.whiffCH)).map((s) => ({ gap: s.chGap, fb: s.fbTop, whiff: s.whiffCH }));
  const R = real.changeup || {};
  if (ch.length < 20) return null;
  const reg = (xs, ys) => { const n = xs.length, mx = xs.reduce((x, y) => x + y, 0) / n, my = ys.reduce((x, y) => x + y, 0) / n; let u = 0, v = 0; for (let i = 0; i < n; i++) { u += (xs[i] - mx) * (ys[i] - my); v += (xs[i] - mx) * (xs[i] - mx); } return u / v; };
  const resid = (k) => { const b = reg(ch.map((x) => x.fb), ch.map((x) => x[k])), mf = ch.reduce((x, y) => x + y.fb, 0) / ch.length, m = ch.reduce((x, y) => x + y[k], 0) / ch.length; return ch.map((x) => x[k] - m - b * (x.fb - mf)); };
  const out = { n: ch.length, perMph: reg(resid('gap'), resid('whiff')), gapPerFbMph: reg(ch.map((x) => x.fb), ch.map((x) => x.gap)), bins: [] };
  const mean = ch.reduce((x, y) => x + y.gap, 0) / ch.length, sd = Math.sqrt(ch.reduce((x, y) => x + (y.gap - mean) * (y.gap - mean), 0) / ch.length);
  for (const [lo, hi] of [[0, 6], [6, 8], [8, 10], [10, 12], [12, 99]]) { const l = ch.filter((x) => x.gap >= lo && x.gap < hi); out.bins.push({ lo: lo, hi: hi, n: l.length, whiff: l.length ? l.reduce((x, y) => x + y.whiff, 0) / l.length : NaN }); }
  const rb = R.bins || [];
  console.log('  change-ups by speed gap (' + ch.length + ' with 50+ PA ending on them): gap ' + fmt(mean, 1) + ' +- ' + fmt(sd, 1) + ' mph [' + fmt((R.gap || {}).mean, 1) + ']; whiff by gap ' +
    out.bins.map((b, i) => (b.hi > 50 ? b.lo + '+' : b.lo + '-' + b.hi) + ' ' + fmt(b.whiff, 1) + ' [' + fmt((rb[i] || {}).whiff, 1) + ']').join(', ') +
    '; per mph of gap at the same fastball ' + fmt(out.perMph, 2) + ' [' + fmt(R.perMph, 2) + ']; gap per mph of fastball ' + fmt(out.gapPerFbMph, 2) + ' [' + fmt(R.gapPerFbMph, 2) + ']');
  return out;
}

// Usage by quality (Session 34, step 2.1e item 5): how much more pitchers throw their better breaking and off-speed pitches, measured
// as tools/lib/realbuild.js measures MLB's (pitchingOnly): within each pitcher-season with two or more such pitches (50+ PA ending
// on each), log usage on whiff %, both against the type's mean and the pitcher's own; and the share of them his best one takes.
function usageReport(seasons, real) {
  const rows = [];
  seasons.forEach((s, i) => { for (const x of s.offUse || []) rows.push({ who: i, g: x.t, lu: Math.log(x.use), use: x.use, whiff: x.whiff }); });
  const mean = (k) => { const m = {}, n = {}; for (const x of rows) { m[x.g] = (m[x.g] || 0) + x[k]; n[x.g] = (n[x.g] || 0) + 1; } for (const g in m) m[g] /= n[g]; return m; };
  const mw = mean('whiff'), ml = mean('lu'), by = {};
  for (const x of rows) (by[x.who] = by[x.who] || []).push(x);
  let sxy = 0, sxx = 0, groups = 0, best = 0;
  for (const k in by) {
    const l = by[k];
    if (l.length < 2) continue;
    groups++;
    const w = l.map((x) => x.whiff - mw[x.g]), u = l.map((x) => x.lu - ml[x.g]);
    const aw = w.reduce((a, b) => a + b, 0) / w.length, au = u.reduce((a, b) => a + b, 0) / u.length;
    for (let i = 0; i < l.length; i++) { sxy += (w[i] - aw) * (u[i] - au); sxx += (w[i] - aw) * (w[i] - aw); }
    best += l[w.indexOf(Math.max.apply(null, w))].use / l.reduce((a, x) => a + x.use, 0);
  }
  const R = real.usage || {};
  const out = { groups: groups, perWhiff: sxy / sxx, bestShare: best / groups, byType: {} };
  const qs = (xs, p) => { const v = xs.slice().sort((a, b) => a - b); return v.length ? v[Math.min(v.length - 1, Math.floor(p * v.length))] : NaN; };
  const line = [];
  for (const t of ['SL', 'CU', 'CH', 'FS']) {
    const xs = rows.filter((x) => x.g === t).map((x) => x.use), rr = real.pct['type.' + t + '.usage'] || {};
    out.byType[t] = [qs(xs, 0.05), qs(xs, 0.5), qs(xs, 0.95)];
    line.push(t + ' ' + out.byType[t].map((x) => fmt(x, 1)).join(' / ') + ' [' + [rr.p5, rr.p50, rr.p95].map((x) => fmt(x, 1)).join(' / ') + ']');
  }
  console.log('  usage % of his pitches, 5th / 50th / 95th, when 50+ PA end on the pitch: ' + line.join('; '));
  console.log('  usage by quality (' + groups + ' pitcher-seasons with two or more breaking or off-speed pitches): log usage per whiff point ' + fmt(out.perWhiff, 3) +
    ' [' + fmt(R.perWhiff, 3) + ']; his best one\'s share of them ' + fmt(100 * out.bestShare, 1) + '% [' + fmt(100 * R.bestShare, 1) + ']');
  return out;
}

// Direct inputs, no games: what one rating sets in the physics.
function direct(B3, k, L) {
  const inp = B3.ratings.inputs({ id: 'x', pitches: ['FF'], ratings: { [k]: L } });
  const P = B3.tune.POS;
  const out = {};
  if (k === 'rawPower') out.batSpeed = inp.bat.batSpeed;
  if (k === 'velocity') out.fbSpeed = inp.pit.velo;
  // Home to first (Session 20): both sides together, 40% from the left (Savant's leaderboard pools both)
  if (k === 'speed') { const v = inp.run.speed; out.sprint = v; out.hpTo1b = 0.6 * B3.ball.boxTime(v, 'R') + 0.4 * B3.ball.boxTime(v, 'L') + B3.ball.runTime(90, v, 0); }
  if (k === 'arm') { out.armRF = P.RF[1] + (inp.fld.armPlus || 0); out.armSS = P.SS[1] + (inp.fld.armPlus || 0); }
  if (k === 'stamina') out.staminaPitches = B3.ratings.stamina(B3.ratings.curve(L));
  return out;
}

// ---- Workers ----
function worker() {
  const { loadCore } = require('./lib/load');
  const B3 = loadCore();
  const tweak = process.argv[3];
  if (tweak && tweak !== '-') require(tweak)(B3);
  process.on('message', (m) => {
    if (m.done) process.exit(0);
    process.send({ id: m.id, out: m.pop ? measurePop(B3, m.pop) : measure(B3, m.cond, m.games, m.seed) });
  });
  process.send({ ready: true });
}

function pool(jobs, n, tweak, onDone) {
  const res = {};
  if (!jobs.length) { onDone(res); return; }
  let next = 0, active = 0;
  for (let w = 0; w < Math.min(n, jobs.length); w++) {
    const c = fork(__filename, ['--worker', tweak || '-']);
    active++;
    const give = () => { if (next < jobs.length) c.send(jobs[next++]); else c.send({ done: true }); };
    c.on('message', (m) => { if (m.ready) return give(); res[m.id] = m.out; give(); });
    c.on('exit', (code) => { if (code) console.error('a worker stopped with code ' + code); if (--active === 0) onDone(res); });
  }
}

function merge(list) {
  const a = newAcc();
  for (const b of list) {
    for (const k in a) {
      if (Array.isArray(a[k])) a[k] = a[k].concat(b[k]);
      else if (typeof a[k] === 'object') { for (const t in b[k]) a[k][t] = (a[k][t] || 0) + b[k][t]; }
      else a[k] += b[k];
    }
  }
  return a;
}

// ---- The ladder ----
// A key 'skill:K' reads real.skill[K] (Session 36, step 2.1g item 4, G2, owner's choice: the grades judged against MLB's skill
// ladders, each type's season ladder shrunk to its year-to-year part), else real.pct[K] (MLB's season ladders).
function ladder(real, key, sign) {
  const s = key.startsWith('skill:') ? (real.skill || {})[key.slice(6)] : real.pct[key];
  if (!s) return null;
  const t = {};
  for (const L of LEVELS) {
    const q = ANCHOR[L];
    const mirror = { min: 'max', p1: 'p99', p5: 'p95', p25: 'p75', p50: 'p50', p75: 'p25', p95: 'p5', p99: 'p1', max: 'min' };
    t[L] = s[sign > 0 ? q : mirror[q]];
  }
  return t;
}

// Layer 3: the spread (5th to 95th percentile) of combined stats over the test population's
// player-seasons against real ones.
const POP_STATS = {
  hitter: [['K%', 'k', 'bat.k_percent', 1], ['BB%', 'bb', 'bat.bb_percent', 1], ['AVG', 'avg', 'bat.batting_avg', 3], ['OBP (real with HBP)', 'obp', 'bat.on_base_percent', 3],
    ['SLG', 'slg', 'bat.slg_percent', 3], ['ISO', 'iso', 'bat.isolated_power', 3], ['BABIP', 'babip', 'bat.babip', 3], ['exit speed', 'ev', 'bat.exit_velocity_avg', 1],
    ['hard-hit %', 'hard', 'bat.hard_hit_percent', 1], ['barrel %', 'barrel', 'bat.barrel_batted_rate', 1], ['whiff %', 'whiff', 'bat.whiff_percent', 1],
    ['swing %', 'swing', 'bat.swing_percent', 1], ['zone swing %', 'zSwing', 'bat.z_swing_percent', 1],
    ['chase %', 'chase', 'bat.oz_swing_percent', 1], ['zone swing - chase', 'zMinusO', 'bat.zswing_minus_chase', 1], ['zone contact %', 'zContact', 'bat.iz_contact_percent', 1], ['chase contact %', 'oContact', 'bat.oz_contact_percent', 1], ['sweet-spot %', 'sweet', 'bat.sweet_spot_percent', 1],
    ['pull %', 'pull', 'bat.pull_percent', 1], ['oppo %', 'oppo', 'bat.opposite_percent', 1], ['ground-ball %', 'gb', 'bat.groundballs_percent', 1],
    ['max exit speed', 'maxEV', 'evbat.max_hit_speed', 1], ['bat speed', 'batSpeed', 'track.avg_bat_speed', 1], ['fast-swing %', 'fast', 'track.hard_swing_rate', 1],
    ['squared-up %', 'squared', 'track.squared_up_per_bat_contact', 1], ['blasts %', 'blast', 'track.blast_per_bat_contact', 1],
    // Plate discipline by pitch group (step 1.5 task 4: the owner's ladder rule, Session 10, matches these spreads first)
    // (whiff against 95+ mph is left out: the test pitchers are average, so few of their pitches reach 95)
    ['off-speed whiff %', 'offWhiff', 'off.whiff_per_swing', 1], ['off-speed chase - FB', 'offChaseMinusFb', 'off.chase_minus_fb', 1],
    // Session 37: wOBA (2024's weights, with hit-by-pitches; Savant's) for the hitters' spread
    ['wOBA', 'woba', 'bat.woba', 3]],
  pitcher: [['K%', 'k', 'pit.k_percent', 1], ['BB%', 'bb', 'pit.bb_percent', 1], ['ERA', 'era', 'pit.p_era', 2], ['AVG against', 'avg', 'pit.batting_avg', 3],
    ['SLG against', 'slg', 'pit.slg_percent', 3], ['exit speed against', 'ev', 'pit.exit_velocity_avg', 1], ['hard-hit % against', 'hard', 'pit.hard_hit_percent', 1],
    ['ground-ball %', 'gb', 'pit.groundballs_percent', 1], ['whiff %', 'whiff', 'pit.whiff_percent', 1], ['chase % against', 'chase', 'pit.oz_swing_percent', 1],
    ['edge %', 'edge', 'pit.edge_percent', 1], ['meatball %', 'meatball', 'pit.meatball_percent', 1], ['zone %', 'zone', 'pit.in_zone_percent', 1],
    ['first-pitch strike %', 'fstrike', 'pit.f_strike_percent', 1],
    // Session 37 (step 2.1h): hit batters per batter faced (real: Baseball-Reference 2024-2026, 250+ batters faced)
    ['hit-batter %', 'hbp', 'pit.hbp_percent', 2],
    // Starters only (Session 16): Stamina about 60 +- 12.2; real Baseball-Reference 2024-2026, 10+ starts.
    ['pitches per start', 'pps', 'sp.pitches_per_start', 1], ['innings per start', 'ipps', 'sp.innings_per_start', 2],
    // Whiff % by pitch type (Session 13: the pitch grades' spread; real: Savant's arsenal table, 50+ PA ending on the pitch)
    ['FF whiff %', 'whiffFF', 'type.FF.whiff', 1], ['SL whiff %', 'whiffSL', 'type.SL.whiff', 1], ['CH whiff %', 'whiffCH', 'type.CH.whiff', 1],
    ['CU whiff %', 'whiffCU', 'type.CU.whiff', 1]]
};
// How Command's stats go together across pitchers (Session 14). Real: Savant's custom leaderboard 2024-2026, pitchers with
// 250+ PA (843 player-seasons). Meatball % mostly follows zone % and, once zone % is known, hardly moves with walks.
const POP_CORR = {
  // Hitters: Savant's custom leaderboard 2024-2026, 250+ PA (951 player-seasons). Chasing doesn't add strikeouts (chasers
  // swing at strikes too and end at-bats early) but costs walks.
  hitter: [['chase', 'zSwing', 0.53], ['chase', 'k', -0.03], ['chase', 'bb', -0.71], ['zSwing', 'k', 0.12], ['zSwing', 'bb', -0.41],
    ['zMinusO', 'k', 0.15], ['zMinusO', 'bb', 0.33], ['swing', 'bb', -0.70], ['chase', 'oContact', 0.09], ['oContact', 'zContact', 0.71],
    // Session 37: zone contact against wOBA and exit speed (Savant 2024-2026, 951 hitter-seasons): contact hitters are about as good
    ['zContact', 'woba', -0.04], ['zContact', 'ev', -0.43], ['zContact', 'batSpeed', -0.52]],
  pitcher: [['edge', 'bb', -0.35], ['meatball', 'bb', -0.29], ['zone', 'bb', -0.52], ['meatball', 'zone', 0.71], ['edge', 'zone', 0.34], ['edge', 'meatball', -0.07],
    ['zone', 'chase', -0.22], ['chase', 'bb', -0.28]]
};
// Per-point effects across the population (least squares), against the same fit on real player-seasons (Session 14; hitters:
// Savant 2024-2026, 250+ PA, 951 seasons): K% and BB% on chase %, zone swing % and zone contact %.
const POP_FIT = {
  hitter: [['k', ['chase', 'zSwing', 'zContact'], [0.076, -0.213, -1.057], 0.74],
    ['k', ['chase', 'zSwing', 'zContact', 'oContact'], [0.162, -0.279, -0.670, -0.295], 0.85], // Session 15: with chase contact %
    ['bb', ['chase', 'zSwing', 'zContact'], [-0.321, -0.067, -0.128], 0.56],
    // Session 37 (step 2.1h item 3, H-a): squared-up % per bat contact against zone contact % (Contact's stat) and bat speed (Raw
    // Power's), Savant 2024-2026 (951 hitter-seasons with 250+ PA and the bat-tracking minimum): what they leave (sd 3.4 of 4.2)
    // repeats year to year (r 0.55): Timing's part.
    ['squared', ['zContact', 'batSpeed'], [0.226, -0.596], 0.34],
    // and exit speed and hard-hit % against the same two (the same seasons): a contact hitter puts slightly weaker balls in play
    ['ev', ['zContact', 'batSpeed'], [-0.041, 0.536], null], ['hard', ['zContact', 'batSpeed'], [-0.175, 2.02], null]]
};
function fitLine(ys, X) {
  const ok = ys.map((y, i) => [y, X[i]]).filter(([y, x]) => Number.isFinite(y) && x.every(Number.isFinite));
  const p = X[0].length + 1, A = Array.from({ length: p }, () => new Array(p).fill(0)), v = new Array(p).fill(0);
  for (const [y, x] of ok) { const r = [1, ...x]; for (let a = 0; a < p; a++) { v[a] += r[a] * y; for (let b = 0; b < p; b++) A[a][b] += r[a] * r[b]; } }
  for (let c = 0; c < p; c++) {
    let m = c; for (let r = c + 1; r < p; r++) if (Math.abs(A[r][c]) > Math.abs(A[m][c])) m = r;
    [A[c], A[m]] = [A[m], A[c]]; [v[c], v[m]] = [v[m], v[c]];
    for (let r = 0; r < p; r++) { if (r === c) continue; const f = A[r][c] / A[c][c]; for (let k = c; k < p; k++) A[r][k] -= f * A[c][k]; v[r] -= f * v[c]; }
  }
  const beta = v.map((x, i) => x / A[i][i]);
  const my = ok.reduce((t, q) => t + q[0], 0) / ok.length;
  let ss = 0, st = 0;
  for (const [y, x] of ok) { const f = [1, ...x].reduce((t, z, j) => t + z * beta[j], 0); ss += (y - f) ** 2; st += (y - my) ** 2; }
  return { beta: beta.slice(1), r2: 1 - ss / st };
}
function corr(xs, ys) {
  const ok = xs.map((x, i) => [x, ys[i]]).filter(([x, y]) => Number.isFinite(x) && Number.isFinite(y));
  const mx = ok.reduce((s, p) => s + p[0], 0) / ok.length, my = ok.reduce((s, p) => s + p[1], 0) / ok.length;
  let sxy = 0, sxx = 0, syy = 0;
  for (const [x, y] of ok) { sxy += (x - mx) * (y - my); sxx += (x - mx) ** 2; syy += (y - my) ** 2; }
  return sxy / Math.sqrt(sxx * syy);
}
// MLB 2024 swing curves (Session 15): Statcast pitches on 24 days, a Wednesday each week from April 10 to September 25
// (109,184 pitches, bunts, pitchouts and hit-by-pitches left out), feet from the zone padded by the ball's radius on every
// side (the batter's own top and bottom), before two strikes (e) and with two (t); hitters in thirds by their 2024 season
// (Savant custom leaderboard, 250+ PA): chase %, chase % + zone swing % (overall), zone swing % - chase % (sharp).
const REAL_CURVE = {
  note: '109,184 pitches, 24 days of 2024',
  // K%, BB%, chase %, zone swing %, zone contact %, chase contact % by the same thirds of hitters (2024-2026, 951 seasons).
  thirds: {
    chase: [[21.9, 10.8, 23.0, 63.9, 83.8, 56.1], [22.2, 8.5, 28.8, 67.6, 83.2, 55.9], [21.4, 6.3, 35.6, 70.7, 83.7, 58.1]],
    overall: [[21.6, 10.6, 23.6, 62.0, 84.6, 57.6], [21.8, 8.4, 28.9, 67.3, 83.5, 57.0], [22.2, 6.5, 34.8, 72.9, 82.5, 55.5]],
    sharp: [[20.5, 7.5, 32.5, 64.7, 85.5, 60.9], [22.4, 8.7, 28.5, 66.9, 83.3, 55.9], [22.6, 9.4, 26.3, 70.5, 81.8, 53.3]]
  },
  all: { e: [68.3, 60.4, 50.6, 37.5, 27.4, 16.5, 8.3, 4.1], t: [95.1, 88.5, 81.4, 67.2, 53.7, 35, 20.1, 7.3] },
  // Session 18: the share of pitches in each bin, from 8 other Wednesdays of 2024 (April 17 to September 11, 35,393 pitches,
  // the same method; their swing curves within about 1 point of the 24 days')
  share: { e: [21.4, 15.9, 15.8, 14.1, 10.8, 10.9, 6.0, 5.2], t: [17.3, 13.3, 14.1, 13.0, 11.4, 13.3, 8.0, 9.5] },
  chase: [{ e: [65.8, 55, 43.9, 31.3, 20.7, 11.4, 3.8, 1.6], t: [94.8, 86.6, 80.4, 62.2, 48.9, 27.1, 13.8, 5] }, { e: [67.6, 61.4, 51.5, 36.3, 27.2, 15.9, 8.1, 4.6], t: [95.1, 88, 80.8, 67.9, 51.4, 33.3, 16.9, 6.7] }, { e: [71.7, 64.6, 57.6, 46.4, 34.9, 22, 12.1, 5.6], t: [96.1, 93.7, 85.5, 73.7, 62.5, 45.3, 28.8, 9.3] }],
  overall: [{ e: [62.3, 53.3, 43.3, 30.6, 20.6, 11.7, 4.5, 1.8], t: [94.5, 86.1, 80.8, 62.4, 49.9, 29.1, 14.6, 5.9] }, { e: [68.6, 60.3, 50.2, 37.2, 26.6, 15.9, 8.2, 4.1], t: [95.4, 89.7, 81.1, 69.3, 53.3, 34.6, 20.2, 7.3] }, { e: [74.6, 67.8, 59.7, 46.2, 35.6, 21.6, 11.3, 6.1], t: [96.1, 92.6, 84.6, 71.8, 59.1, 41.7, 25.1, 8] }],
  sharp: [{ e: [62.6, 56.2, 50.6, 39.5, 29.8, 18.1, 10.8, 4.4], t: [96.1, 90.2, 82.8, 71.6, 60.4, 44.5, 26.2, 10] }, { e: [67.6, 59.5, 48, 37.8, 26, 15.7, 7.3, 4.3], t: [94.7, 89.7, 82.1, 67.4, 54, 33.4, 18.6, 6.1] }, { e: [74, 65, 53.9, 36, 26.8, 15.1, 6, 3.2], t: [95.1, 88, 81.4, 64.6, 48.3, 28.1, 14.9, 5.3] }]
};
function popReport(res, real) {
  const q = (xs, p) => { const v = xs.filter(Number.isFinite).sort((a, b) => a - b); return v.length ? v[Math.min(v.length - 1, Math.floor(p * v.length))] : NaN; };
  const rep = {};
  for (const kind of ['hitter', 'pitcher']) {
    if (!Object.keys(res).some((id) => id.startsWith('pop:' + kind[0] + ':'))) continue;
    const seasons = [];
    for (const id in res) if (id.startsWith('pop:' + kind[0] + ':')) for (const x of res[id]) {
      const st = stats(x.acc);
      st.era = x.acc.outs ? 27 * x.acc.er / x.acc.outs : NaN;
      // Starters beyond ERA (Session 21, the owner's note 5; the stats are Claude's choice): K-BB% and FIP (13 HR + 3 BB - 2 K per
      // inning, no hit-by-pitches in either; its constant is set below so the population's pooled FIP is its pooled ERA, as
      // MLB's is set to the league's).
      st.kbb = 100 * (x.acc.k - x.acc.bb) / x.acc.pa;
      // Session 27: wOBA (2024's weights; hit-by-pitches from Session 37) and his ratings, for the stars' check.
      st.woba = (0.69 * x.acc.bb + 0.72 * x.acc.hbp + 0.88 * x.acc.h1 + 1.25 * x.acc.h2 + 1.59 * x.acc.h3 + 2.05 * x.acc.hr) / x.acc.pa;
      st.ratings = x.ratings;
      st.fipRaw = x.acc.outs ? 3 * (13 * x.acc.hr + 3 * x.acc.bb - 2 * x.acc.k) / x.acc.outs : NaN;
      st.acc = x.acc;
      st.curve = x.acc.curve;
      st.zc = x.acc.zc;
      seasons.push(st);
    }
    if (kind === 'pitcher') {
      const sum = (f) => seasons.reduce((t, st) => t + f(st.acc), 0);
      const outs = sum((a) => a.outs), C = 27 * sum((a) => a.er) / outs - 3 * sum((a) => 13 * a.hr + 3 * a.bb - 2 * a.k) / outs;
      for (const st of seasons) st.fip = st.fipRaw + C;
    }
    const rows = [];
    console.log('\nPopulation check, ' + kind + 's: ' + seasons.length + (POP_FROM === 'gen' ? ' generated player-seasons (B3.players: 250+ PA)' : ' test player-seasons (250+ PA; ratings about 50 +- ' + POP_SD + ', r ' + POP_R + ', Raw Power-Contact ' + POP_PC + (kind === 'pitcher' ? ', stuff-Command ' + POP_SC + ', Aim lean ' + POP_AIM + ', shapes ' + POP_SHAPE : '') + '; tendencies 1:2:1)') + ' against real 2024-2026');
    console.log('  stat                   engine p5    p25    p50    p75    p95  |   real p5    p25    p50    p75    p95');
    for (const [lab, key, rk, d] of POP_STATS[kind]) {
      const xs = seasons.map((s2) => s2[key]);
      const e = [0.05, 0.25, 0.5, 0.75, 0.95].map((p) => q(xs, p));
      const r = real.pct[rk];
      const rr = r ? [r.p5, r.p25, r.p50, r.p75, r.p95] : [NaN, NaN, NaN, NaN, NaN];
      rows.push({ label: lab, key: key, real: rk, engine: e, target: rr });
      const n = xs.filter(Number.isFinite).length;
      console.log('  ' + lab.padEnd(22) + e.map((x) => fmt(x, d).padStart(7)).join('') + '  |' + rr.map((x) => fmt(x, d).padStart(7)).join('') + (n < seasons.length ? '   (' + n + ')' : ''));
    }
    const cs = (POP_CORR[kind] || []).map(([a, b, rv]) => ({ a: a, b: b, engine: corr(seasons.map((s2) => s2[a]), seasons.map((s2) => s2[b])), real: rv }));
    if (cs.length) console.log('  correlations (engine [real]): ' + cs.map((c) => c.a + '-' + c.b + ' ' + fmt(c.engine, 2) + ' [' + fmt(c.real, 2) + ']').join(', '));
    for (const [y, xs, rb, rr2] of POP_FIT[kind] || []) {
      const f = fitLine(seasons.map((s2) => s2[y]), seasons.map((s2) => xs.map((x) => s2[x])));
      console.log('  ' + y + ' per point of ' + xs.map((x, i) => x + ' ' + fmt(f.beta[i], 3) + ' [' + fmt(rb[i], 3) + ']').join(', ') + '; R2 ' + fmt(f.r2, 2) + ' [' + fmt(rr2 === null ? NaN : rr2, 2) + ']');
    }
    rep.stars = Object.assign(rep.stars || {}, starsReport(kind, seasons, real, q));
    rep.joint = Object.assign(rep.joint || {}, { [kind]: jointReport(kind === 'hitter' ? 'hitter' : 'starter', kind === 'hitter' ? seasons : seasons.filter((s2) => Number.isFinite(s2.pps))) });
    if (kind === 'hitter') rep.curves = curveReport(seasons);
    if (kind === 'pitcher') rep.aim = aimReport(seasons);
    if (kind === 'pitcher') rep.usage = usageReport(seasons, real);
    if (kind === 'pitcher') rep.changeup = changeupReport(seasons, real);
    if (kind === 'pitcher') rep.starters = startersReport(seasons, q);
    rep[kind] = { n: seasons.length, rows: rows, corr: cs };
  }
  return rep;
}

// How the stats go together (Session 28, the calibration on the generated league; Claude's default): each stat's spread with
// the sampling noise taken out (the variance of a season of this many plate appearances, as a binomial for the rates and about
// 0.27 per plate appearance for wOBA), as a multiple of MLB's measured the same way, and the correlations that set how the
// parts add up, against MLB 2024-2026 (Savant's custom leaderboard: 951 hitter-seasons with 250+ PA; 528 starter-seasons with
// 250+ batters faced and 10+ starts). MLB's hitters' parts come in trade-offs (strikeouts with walks and power, contact
// against power), so their wOBA spreads much less than independent parts would.
const REAL_JOINT = {
  hitter: { sd: { woba: 0.0234, k: 5.646, bb: 2.560, avg: 0.0180, iso: 0.0458, babip: 0.0195 },
    corr: [['k', 'bb', 0.17], ['k', 'iso', 0.32], ['k', 'babip', 0.11], ['k', 'woba', -0.08], ['bb', 'iso', 0.32], ['bb', 'woba', 0.46],
      ['babip', 'iso', 0.06], ['zContact', 'iso', -0.39], ['zContact', 'woba', -0.04], ['zContact', 'ev', -0.43], ['zContact', 'chase', -0.01],
      ['chase', 'k', -0.03], ['ev', 'bb', 0.32]] },
  starter: { sd: { k: 4.269, bb: 1.679, hrPa: 0.589 }, hrMean: 3.207,
    corr: [['k', 'bb', 0.02], ['k', 'hrPa', -0.29], ['bb', 'hrPa', -0.06], ['k', 'fip', -0.69], ['bb', 'fip', 0.29], ['hrPa', 'fip', 0.81]] }
};
const NOISE = { woba: () => 0.27, k: (s) => s.k * (100 - s.k), bb: (s) => s.bb * (100 - s.bb), hrPa: (s) => s.hrPa * (100 - s.hrPa),
  avg: (s) => s.avg * (1 - s.avg) / 0.89, iso: () => 0.21 / 0.89, babip: (s) => s.babip * (1 - s.babip) / 0.62 };
function jointReport(kind, seasons) {
  const R = REAL_JOINT[kind], list = seasons.filter((s) => Object.keys(R.sd).every((k) => Number.isFinite(s[k])));
  if (list.length < 20) return null;
  const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
  const sd = {};
  for (const k in R.sd) {
    const m = mean(list.map((s) => s[k])), tv = mean(list.map((s) => (s[k] - m) * (s[k] - m))), nv = mean(list.map((s) => NOISE[k](s) / s.pa));
    sd[k] = Math.sqrt(Math.max(0, tv - nv)) / R.sd[k];
    if (k === 'hrPa') sd.hrPaLevel = sd[k] / (m / R.hrMean); // against MLB's relative to the level (the livelier ball)
  }
  const cs = R.corr.map(([a, b, rv]) => ({ a: a, b: b, engine: corr(list.map((s) => s[a]), list.map((s) => s[b])), real: rv }));
  console.log('  how the stats go together (' + kind + 's): spread without the sampling noise, x MLB\'s: ' + Object.keys(R.sd).map((k) => k + ' ' + fmt(sd[k], 2)).join(', ') +
    (sd.hrPaLevel ? ' (home runs against the level ' + fmt(sd.hrPaLevel, 2) + ')' : ''));
  console.log('  correlations (engine [MLB]): ' + cs.map((c) => c.a + '-' + c.b + ' ' + fmt(c.engine, 2) + ' [' + c.real + ']').join(', '));
  return { sd: sd, corr: cs };
}

// Stars (Session 27, M2 step 2.1a task 2; Claude's default): how many player-seasons stand out by as much as MLB's top 5%
// and 1% do, measured from each side's own median (so the engine's level, such as wOBA without hit-by-pitches, doesn't
// count), and how many of the engine's top 5% have a real hole (a skill rating of 45 or lower). Pitchers: starters with
// 10+ starts, against MLB's starters (REAL_STARTERS), plus MLB's aces, K% 27+ with BB% 6.5 or less (5.9% of MLB's).
function starsReport(kind, seasons, real, q) {
  const pc = (n, d) => (d ? 100 * n / d : NaN);
  const out = {};
  const tail = (list, key, real5, real1, real50, up) => {
    const xs = list.map((s) => s[key]).filter(Number.isFinite), med = q(xs, 0.5);
    const beyond = (gap) => xs.filter((x) => (up ? x >= med + gap : x <= med - gap)).length;
    return { med: med, p5: pc(beyond(Math.abs(real5 - real50)), xs.length), p1: real1 === null ? NaN : pc(beyond(Math.abs(real1 - real50)), xs.length) };
  };
  const holes = (list, keys) => {
    const r = list.filter((s) => s.ratings);
    return { n: r.length, hole: pc(r.filter((s) => keys.some((k) => s.ratings[k] !== undefined && s.ratings[k] <= 45)).length, r.length),
      high: r.length ? r.reduce((t, s) => t + keys.filter((k) => s.ratings[k] >= 70).length, 0) / r.length : NaN };
  };
  if (kind === 'hitter') {
    const w = real.pct['bat.woba'];
    const t = tail(seasons, 'woba', w.p95, w.p99, w.p50, true);
    const top = seasons.slice().sort((a, b) => b.woba - a.woba).slice(0, Math.max(1, Math.round(seasons.length / 20)));
    const hk = ['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline'];
    const h = holes(top, hk);
    console.log('  stars: wOBA (no hit-by-pitches) median ' + fmt(t.med, 3) + ' [' + fmt(w.p50, 3) + ']; seasons as far above the median as MLB\'s top 5% / 1%: ' +
      fmt(t.p5, 1) + '% / ' + fmt(t.p1, 1) + '% [5 / 1]; the top 5% (' + h.n + '): ' + fmt(h.hole, 0) + '% with a hitting rating of 45 or lower, ' + fmt(h.high, 1) + ' hitting ratings of 70+ each');
    out.hitter = { woba: t, top: h };
  } else {
    const sp = seasons.filter((s) => Number.isFinite(s.pps));
    const R = {}; for (const [, key, , v] of REAL_STARTERS.rows) R[key] = v;
    const era = tail(sp, 'era', R.era[0], null, R.era[2], false), fip = tail(sp, 'fip', R.fip[0], null, R.fip[2], false), k = tail(sp, 'k', R.k[4], null, R.k[2], true);
    // Session 28: ERA and FIP also against the gap scaled to the league's level (MLB's best 5% sit 35% and 30% below their median):
    // the livelier ball (owner's choice, Session 22) gives about 27% more home runs than MLB's, which widens FIP's and ERA's
    // spreads in runs without making the best starters stand out more.
    const scaled = (key, r5, r50) => { const xs = sp.map((s) => s[key]).filter(Number.isFinite), med = q(xs, 0.5); return pc(xs.filter((x) => x <= med * r5 / r50).length, xs.length); };
    era.p5scaled = scaled('era', R.era[0], R.era[2]); fip.p5scaled = scaled('fip', R.fip[0], R.fip[2]);
    const aces = pc(sp.filter((s) => s.k >= 27 && s.bb <= 6.5).length, sp.length);
    // Session 28: the aces' bars moved by the engine's K% and BB% medians against MLB starters' (21.5 and 7.7), so the league's
    // level (the owner's livelier ball, the walk band) doesn't count as fewer or more aces.
    const kMed = q(sp.map((s) => s.k), 0.5), bbMed = q(sp.map((s) => s.bb), 0.5);
    const acesLevel = pc(sp.filter((s) => s.k >= 27 + kMed - R.k[2] && s.bb <= 6.5 + bbMed - R.bb[2]).length, sp.length);
    const top = sp.slice().sort((a, b) => a.fip - b.fip).slice(0, Math.max(1, Math.round(sp.length / 20)));
    const h = holes(top, ['velocity', 'command', 'deception']);
    console.log('  stars (starters): as far below the median as MLB\'s best 5%: ERA ' + fmt(era.p5, 1) + '%, FIP ' + fmt(fip.p5, 1) + '% (scaled to the level: ' + fmt(era.p5scaled, 1) + '%, ' + fmt(fip.p5scaled, 1) + '%); K% as far above: ' + fmt(k.p5, 1) +
      '% [5 each]; aces (K% 27+, BB% 6.5 or less) ' + fmt(aces, 1) + '% (at the league\'s level ' + fmt(acesLevel, 1) + '%) [5.9]; the top 5% by FIP (' + h.n + '): ' + fmt(h.hole, 0) + '% with Velocity, Command or Deception 45 or lower');
    out.pitcher = { era: era, fip: fip, k: k, aces: aces, acesLevel: acesLevel, top: h };
  }
  return out;
}

// The swing curve by thirds of hitters (Session 15): swing % by feet from the zone's edge, before two strikes and with two,
// for the lowest and highest third of hitters by chase %, by their overall swing (chase % + zone swing %) and by their
// sharpness (zone swing % - chase %), against the same on real pitches (REAL_CURVE).
function curveReport(seasons) {
  const by = { chase: (s) => s.chase, overall: (s) => s.chase + s.zSwing, sharp: (s) => s.zSwing - s.chase };
  const curve = (list) => {
    const c = {};
    for (const s of list) for (const k in s.curve) c[k] = (c[k] || 0) + s.curve[k];
    const pc = (t) => CURVE_BINS.map((_, i) => (c['n' + t + i] ? 100 * (c['s' + t + i] || 0) / c['n' + t + i] : NaN));
    // Session 18: the share of pitches in each bin (where the pitches are, before two strikes and with two)
    const sh = (t) => { const n = CURVE_BINS.reduce((q, _, i) => q + (c['n' + t + i] || 0), 0); return CURVE_BINS.map((_, i) => 100 * (c['n' + t + i] || 0) / n); };
    return { e: pc('e'), t: pc('t'), ne: sh('e'), nt: sh('t') };
  };
  const out = { all: curve(seasons), thirds: {} };
  const avg = (list, k) => list.reduce((t, s) => t + s[k], 0) / list.length;
  for (const g in by) {
    const v = seasons.slice().sort((a, b) => by[g](a) - by[g](b)), n3 = Math.floor(v.length / 3);
    const parts = [v.slice(0, n3), v.slice(n3, v.length - n3), v.slice(v.length - n3)];
    out[g] = parts.map(curve);
    out.thirds[g] = parts.map((l) => ['k', 'bb', 'chase', 'zSwing', 'zContact', 'oContact'].map((k) => avg(l, k)));
  }
  console.log('  thirds of hitters: K% / BB% / chase % / zone swing % / zone contact % / chase contact %, engine [MLB 2024-2026]');
  for (const g in by) console.log('  ' + g.padEnd(8) + out.thirds[g].map((t, i) => t.map((x) => fmt(x, 1)).join('/') + ' [' + REAL_CURVE.thirds[g][i].join('/') + ']').join('  '));
  const row = (lab, e, r) => console.log('  ' + lab.padEnd(22) + e.map((x) => fmt(x, 1).padStart(6)).join('') + '  |' + r.map((x) => fmt(x, 1).padStart(6)).join(''));
  console.log('  swing % by feet from the zone edge, engine | MLB 2024 (' + REAL_CURVE.note + ')');
  console.log('  ' + ''.padEnd(22) + CURVE_LABELS.map((x) => x.padStart(6).slice(-6)).join('') + '  |' + CURVE_LABELS.map((x) => x.padStart(6).slice(-6)).join(''));
  for (const t of ['e', 't']) {
    const w = t === 'e' ? 'before 2 strikes' : 'two strikes';
    row('all, ' + w, out.all[t], REAL_CURVE.all[t]);
    row('  share of pitches', out.all['n' + t], REAL_CURVE.share[t]);
    for (const g in by) for (const i of [0, 2]) row(g + (i ? ' high' : ' low') + ' third', out[g][i][t], REAL_CURVE[g][i][t]);
  }
  return out;
}

// MLB starters (Session 19): the population's pitcher-seasons are starters' (about 97%), while real.pct pools every pitcher
// with 250+ batters faced (about 40% of them relievers, whose ERA is lower). Savant's custom leaderboard 2024-2026, 250+
// batters faced and 10+ starts (528 seasons); percentiles 5 / 25 / 50 / 75 / 95.
const REAL_STARTERS = {
  note: 'Savant 2024-2026, 250+ batters faced and 10+ starts, 528 seasons',
  rows: [['K%', 'k', 1, [15.3, 18.6, 21.5, 24.9, 30.0]], ['BB%', 'bb', 1, [4.8, 6.4, 7.7, 9.3, 11.4]], ['ERA', 'era', 2, [2.66, 3.46, 4.08, 4.87, 6.08]],
    ['AVG against', 'avg', 3, [0.195, 0.225, 0.246, 0.263, 0.295]], ['SLG against', 'slg', 3, [0.318, 0.367, 0.404, 0.440, 0.510]],
    ['exit speed against', 'ev', 1, [86.9, 88.4, 89.3, 90.1, 91.2]], ['hard-hit % against', 'hard', 1, [33.2, 37.2, 40.0, 42.6, 46.5]],
    ['ground-ball %', 'gb', 1, [32.9, 37.8, 41.5, 45.3, 53.4]], ['whiff %', 'whiff', 1, [18.1, 21.6, 24.0, 27.3, 31.2]],
    ['chase % against', 'chase', 1, [24.3, 27.1, 29.0, 31.1, 34.3]], ['zone %', 'zone', 1, [44.3, 47.3, 49.5, 51.4, 54.6]],
    // Session 21 (the owner's note 5: starters beyond ERA): the same 528 seasons from Savant's custom leaderboard (strikeouts, walks,
    // home runs, innings); FIP without hit-by-pitches, its constant (3.16-3.24) set each season so the pitchers' (50+ innings) pooled
    // FIP is their ERA. Innings per start are Baseball-Reference's (sp.innings_per_start, above).
    ['K-BB%', 'kbb', 1, [7.0, 10.8, 13.6, 17.3, 23.2]], ['FIP', 'fip', 2, [2.85, 3.59, 4.05, 4.62, 5.40]]]
};
function startersReport(seasons, q) {
  const sp = seasons.filter((s) => Number.isFinite(s.pps)); // 10+ starts in the season
  console.log('  starters only: ' + sp.length + ' engine seasons with 10+ starts, against MLB starters (' + REAL_STARTERS.note + ')');
  const rows = [];
  for (const [lab, key, d, real] of REAL_STARTERS.rows) {
    const e = [0.05, 0.25, 0.5, 0.75, 0.95].map((p) => q(sp.map((s) => s[key]), p));
    rows.push({ label: lab, key: key, engine: e, target: real });
    console.log('  ' + lab.padEnd(22) + e.map((x) => fmt(x, d).padStart(7)).join('') + '  |' + real.map((x) => fmt(x, d).padStart(7)).join(''));
  }
  // Session 24 (the owner's question: the median against the average): the ERA's mean over seasons and its innings-weighted pool,
  // against MLB's (Savant 2024-2026, the same 528 seasons: median 4.08, mean 4.18, pooled 4.06; the league's ERA 4.12, all pitchers).
  const eras = sp.map((s) => s.era).filter(Number.isFinite);
  const er = sp.reduce((t, s) => t + s.acc.er, 0), outs = sp.reduce((t, s) => t + s.acc.outs, 0);
  const all = seasons.reduce((t, s) => [t[0] + s.acc.er, t[1] + s.acc.outs], [0, 0]);
  const era = { median: q(eras, 0.5), mean: eras.reduce((t, x) => t + x, 0) / eras.length, pooled: 27 * er / outs, league: 27 * all[0] / all[1] };
  console.log('  ERA median / mean / pooled (innings-weighted) / every pitcher pooled ' + [era.median, era.mean, era.pooled, era.league].map((x) => fmt(x, 2)).join(' / ') + '  | MLB 4.08 / 4.18 / 4.06 / 4.12');
  return { n: sp.length, rows: rows, era: era };
}

// The Aim level by count (Session 16): MLB 2024-2025 (Statcast searches grouped by pitcher, by count and in the zone; 566
// pitcher-seasons with 250+ batters faced, Savant's leaderboard). Pitchers in thirds by the zone % their walks don't explain
// (the residual of zone % on BB%): the gap is ahead and even in the count, none with three balls, and costs nothing.
const COUNTS = ['0-0', '0-1', '0-2', '1-0', '1-1', '1-2', '2-0', '2-1', '2-2', '3-0', '3-1', '3-2'];
const REAL_AIM = {
  note: 'Statcast 2024-2025, 566 pitcher-seasons with 250+ batters faced',
  league: [54.4, 45.5, 32.4, 55.7, 50.5, 38.2, 59.5, 56.8, 47.1, 63.2, 62.2, 58.9],
  thirds: [[52.5, 41.1, 26.9, 53.7, 47.1, 33.2, 59.6, 54.9, 43.6, 64.9, 63.6, 58.8], [54.5, 45.7, 32.2, 56.0, 50.6, 38.5, 60.0, 57.6, 47.5, 64.9, 63.2, 59.8],
    [57.5, 50.0, 36.6, 58.5, 54.7, 42.9, 61.5, 60.4, 51.2, 64.1, 63.4, 60.5]],
  // zone %, BB%, K%, chase %, meatball %, edge % of the same thirds
  stats: [[47.4, 8.0, 23.4, 29.9, 6.9, 43.1], [50.4, 8.1, 22.6, 28.3, 7.7, 43.3], [53.3, 7.9, 22.7, 27.7, 8.5, 43.1]]
};
function aimReport(seasons) {
  const ok = seasons.filter((s) => Number.isFinite(s.zone) && Number.isFinite(s.bb));
  const f = fitLine(ok.map((s) => s.zone), ok.map((s) => [s.bb]));
  const res = ok.map((s) => ({ s: s, r: s.zone - f.beta[0] * s.bb }));
  res.sort((a, b) => a.r - b.r);
  const n3 = Math.floor(res.length / 3), parts = [res.slice(0, n3), res.slice(n3, res.length - n3), res.slice(res.length - n3)].map((l) => l.map((x) => x.s));
  const byCount = (l) => COUNTS.map((c) => { let n = 0, z = 0; for (const s of l) { n += s.zc['n' + c] || 0; z += s.zc['z' + c] || 0; } return n ? 100 * z / n : NaN; });
  const avg = (l, k) => l.reduce((t, s) => t + s[k], 0) / l.length;
  const out = { all: byCount(ok), thirds: parts.map(byCount), stats: parts.map((l) => ['zone', 'bb', 'k', 'chase', 'meatball', 'edge'].map((k) => avg(l, k))) };
  console.log('  Aim level: thirds of pitchers by the zone % their walks don\'t explain; zone % by count, engine | MLB (' + REAL_AIM.note + ')');
  console.log('  ' + ''.padEnd(10) + COUNTS.map((c) => c.padStart(6)).join('') + '  |' + COUNTS.map((c) => c.padStart(6)).join(''));
  const row = (lab, e, r) => console.log('  ' + lab.padEnd(10) + e.map((x) => fmt(x, 1).padStart(6)).join('') + '  |' + r.map((x) => fmt(x, 1).padStart(6)).join(''));
  row('all', out.all, REAL_AIM.league);
  ['low', 'middle', 'high'].forEach((lab, i) => row(lab, out.thirds[i], REAL_AIM.thirds[i]));
  console.log('  thirds: zone % / BB% / K% / chase % / meatball % / edge %, engine [MLB]');
  console.log('  ' + out.stats.map((t, i) => t.map((x) => fmt(x, 1)).join('/') + ' [' + REAL_AIM.stats[i].join('/') + ']').join('  '));
  // Session 36 (step 2.1g item 5, C2): the waste band's share of his pitches beyond the shadow by thirds of BB%, all counts and
  // with two strikes, with the slope in waste points per walk point, against MLB's (real.js bury: the attack days, pooled).
  const RB = (require('./lib/real').bury) || null;
  const wb = (key) => {
    const l = ok.filter((x) => Number.isFinite(x[key])).sort((a, b) => a.bb - b.bb), t = Math.floor(l.length / 3);
    const th = [l.slice(0, t), l.slice(t, 2 * t), l.slice(2 * t)].map((xs) => [avg(xs, 'bb'), avg(xs, key)]);
    const ft = fitLine(l.map((x) => x[key]), l.map((x) => [x.bb]));
    return { thirds: th, per: ft.beta[0] };
  };
  out.bury = { all: wb('wasteShare'), two: wb('wasteShare2') };
  const rr = (r) => (r ? ' [' + r.thirds.map((x) => fmt(x.bb, 1) + ': ' + fmt(x.waste, 1)).join(', ') + '; ' + fmt(r.per, 2) + ']' : '');
  console.log('  waste share of pitches beyond the shadow by thirds of BB% (BB%: waste %; per walk point), engine [MLB]:');
  console.log('    all counts   ' + out.bury.all.thirds.map((x) => fmt(x[0], 1) + ': ' + fmt(x[1], 1)).join(', ') + '; ' + fmt(out.bury.all.per, 2) + rr(RB && RB.all));
  console.log('    two strikes  ' + out.bury.two.thirds.map((x) => fmt(x[0], 1) + ': ' + fmt(x[1], 1)).join(', ') + '; ' + fmt(out.bury.two.per, 2) + rr(RB && RB.two));
  // Session 37 (step 2.1h items 1-2): hit batters and wild pitches per batter faced by thirds of BB%, with the slope per walk point,
  // against MLB's (real.js hbp and wp: Baseball-Reference 2024-2026, 250+ batters faced, the thirds pooled by batters faced).
  const RL = require('./lib/real');
  for (const [key, lab, R] of [['hbp', 'hit batters', RL.hbp], ['wp', 'wild pitches', RL.wp]]) {
    const l = ok.filter((x) => Number.isFinite(x[key])).sort((a, b) => a.bb - b.bb), t = Math.floor(l.length / 3);
    if (!l.length || !l.some((x) => x[key] > 0)) continue;
    const pool = (xs) => { let n = 0, b = 0, h = 0; for (const x of xs) { n += x.pa; b += x.bb * x.pa; h += x[key] * x.pa; } return [b / n, h / n]; };
    const th = [l.slice(0, t), l.slice(t, 2 * t), l.slice(2 * t)].map(pool);
    const ft = fitLine(l.map((x) => x[key]), l.map((x) => [x.bb]));
    out[key] = { thirds: th, per: ft.beta[0] };
    console.log('  ' + lab + ' % of batters faced by thirds of BB% (BB%: rate; per walk point), engine [MLB]: ' + th.map((x) => fmt(x[0], 1) + ': ' + fmt(x[1], 2)).join(', ') + '; ' + fmt(ft.beta[0], 3) +
      (R ? ' [' + R.thirds.map((x) => fmt(x.bb, 1) + ': ' + fmt(x.rate, 2)).join(', ') + '; ' + fmt(R.per, 3) + ', skill ' + fmt(R.perSkill, 3) + ']' : ''));
  }
  return out;
}

function fmt(x, d) { return Number.isFinite(x) ? x.toFixed(d === undefined ? 1 : d) : '-'; }

function main() {
  const o = args();
  const real = require('./lib/real');
  const { loadCore } = require('./lib/load');
  const B3 = loadCore();
  if (o.tweak) require(o.tweak)(B3);
  const names = o.only ? o.only.split(',') : Object.keys(RATINGS);
  const chunk = Math.max(1, Math.ceil(o.games / 4));
  const jobs = [];
  for (const k of (o.parts.indexOf('sweep') >= 0 ? names : [])) {
    const R = RATINGS[k];
    if (!R) { console.error('unknown rating ' + k); process.exit(1); }
    if (k === 'speed' || k === 'arm') continue; // direct only for now
    for (const L of LEVELS) {
      for (let c = 0; c * chunk < o.games; c++) {
        jobs.push({ id: k + ':' + L + ':' + c, cond: { k: k, L: L, kind: R.kind, only: R.only }, games: Math.min(chunk, o.games - c * chunk), seed: o.seed + ':' + c });
      }
    }
  }
  POP_FROM = o.popFrom;
  if (o.parts.indexOf('pop') >= 0) {
    // Hitters: 9 per team, about 118 games for a 500-PA season each. Pitchers: three times the teams at
    // 40 games each (the starter's two seasons; relievers rarely reach 250 batters faced).
    if (o.popKind !== 'pitcher') for (let t = 0; t < o.popTeams; t++) jobs.push({ id: 'pop:h:' + t, pop: { kind: 'hitter', team: t, games: 118, seed: o.seed, from: o.popFrom } });
    if (o.popKind !== 'hitter') for (let t = 0; t < 3 * o.popTeams; t++) jobs.push({ id: 'pop:p:' + t, pop: { kind: 'pitcher', team: t, games: 40, seed: o.seed, from: o.popFrom } });
  }
  const t0 = Date.now();
  pool(jobs, o.jobs, o.tweak, (res) => {
    const out = { games: o.games, levels: LEVELS, ratings: {}, pop: null };
    if (o.parts.indexOf('pop') >= 0) out.pop = popReport(res, real);
    for (const k of (o.parts.indexOf('sweep') >= 0 ? names : [])) {
      const R = RATINGS[k];
      const rows = {};
      for (const L of LEVELS) {
        const parts = Object.keys(res).filter((id) => id.startsWith(k + ':' + L + ':')).map((id) => res[id]);
        rows[L] = Object.assign(parts.length ? stats(merge(parts)) : {}, direct(B3, k, L));
      }
      const own = R.own.map(([ek, rk, sign]) => ({ engine: ek, real: rk, sign: sign, target: rk ? ladder(real, rk, sign) : null,
        values: LEVELS.map((L) => rows[L][ek]) }));
      out.ratings[k] = { kind: R.kind, rows: rows, own: own, direct: !jobs.some((j) => j.cond && j.cond.k === k), units: [] };
      console.log('\n' + k + ' (' + R.kind + 's; ' + (jobs.some((j) => j.cond && j.cond.k === k) ? o.games + ' games per level' : 'direct') + ')');
      console.log('  level ' + LEVELS.map((L) => String(L).padStart(7)).join(''));
      for (const ow of own) {
        console.log('  ' + ow.engine.padEnd(16).slice(0, 16) + LEVELS.map((L) => fmt(rows[L][ow.engine], 2).padStart(7)).join(''));
        if (ow.target) console.log('  real ' + (ow.real.padEnd(11).slice(0, 11)) + LEVELS.map((L) => fmt(ow.target[L], 2).padStart(7)).join(''));
      }
      if (jobs.some((j) => j.cond && j.cond.k === k)) {
        for (const [lab, key, d] of [['whiff%', 'whiff', 1], ['whiff 95+', 'whiff95', 1], ['squared-up%', 'squared', 1], ['K%', 'k', 1], ['BB%', 'bb', 1], ['AVG', 'avg', 3], ['SLG', 'slg', 3], ['EV', 'ev', 1], ['hard%', 'hard', 1], ['runs', 'runs', 2]]) {
          console.log('  ' + lab.padEnd(16) + LEVELS.map((L) => fmt(rows[L][key], d).padStart(7)).join(''));
        }
        // Session 37 (step 2.1h): Command's hit batters and wild pitches by level, against MLB's at the same walk rates (the mean
        // plus MLB's slope per point of walk skill, real.js hbp and wp: across pitchers they follow walks only weakly).
        if (k === 'command') {
          const RL = require('./lib/real');
          for (const [lab, key, R2] of [['HBP%', 'hbp', RL.hbp], ['WP% of BF', 'wp', RL.wp]]) {
            if (!R2 || !LEVELS.some((L) => rows[L][key] > 0)) continue;
            const mlb = LEVELS.map((L) => R2.mean + R2.perSkill * (rows[L].bb - R2.at));
            out.ratings[k][key + 'Mlb'] = mlb;
            console.log('  ' + lab.padEnd(16) + LEVELS.map((L) => fmt(rows[L][key], 2).padStart(7)).join('') + '   [MLB at these walk rates ' + mlb.map((x) => fmt(x, 2)).join(' / ') + ']');
          }
        }
        for (const [lab, key, d, rk] of R.extra || []) {
          const [zn, st] = rk.split('.'), rv = real.attack && real.attack.zones[zn] ? real.attack.zones[zn][st] : NaN;
          console.log('  ' + lab.padEnd(16) + LEVELS.map((L) => fmt(rows[L][key], d).padStart(7)).join('') + '   [MLB ' + fmt(rv, d) + ']');
        }
      }
      const units = R.units || (R.unit ? [R.unit] : []);
      for (const [ex, ey, rk] of units) {
        const a = rows[50], b = rows[70];
        const per = (b[ey] - a[ey]) / (b[ex] - a[ex]);
        const rs = real.slope[rk];
        if (Number.isFinite(per)) out.ratings[k].units.push({ label: ey + ' per ' + ex, engine: per, real: rk });
        if (Number.isFinite(per)) console.log('  per unit of ' + ex + ', ' + ey + ' (50 to 70): engine ' + fmt(per, 3) + ', real ' + (rs ? fmt(rs.per, 3) + ' +- ' + fmt(rs.se, 3) + ' (' + rk + ')' : 'n/a'));
      }
    }
    console.log('\n(' + Math.round((Date.now() - t0) / 1000) + ' s, ' + o.jobs + ' processes)');
    if (o.json) fs.writeFileSync(o.json, JSON.stringify(out));
    if (o.html) {
      const value = o.value ? JSON.parse(fs.readFileSync(o.value, 'utf8')) : null;
      let engine = 'working tree';
      try { engine = 'commit ' + require('child_process').execSync('git rev-parse --short HEAD', { cwd: __dirname }).toString().trim(); } catch (e) { /* not a git checkout */ }
      fs.writeFileSync(o.html, require('./lib/ratingspage').page(out, value, { date: new Date().toISOString().slice(0, 10), engine: engine, real: real, version: o.version }));
      console.log('wrote ' + o.html);
    }
  });
}

if (process.argv[2] === '--worker') worker();
else if (require.main === module) main();
module.exports = { RATINGS, LEVELS, ANCHOR, ladder, stats, measure, measurePop, measureGen, playPop, newAcc, merge, barrel, attack };
