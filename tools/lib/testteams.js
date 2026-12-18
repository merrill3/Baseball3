// Test teams for the engine tests and tools. Node only. Names are labels such as "AWY SS", so nothing can
// match a real player. Hands are a fixed mix: 5 right-handed batters, 3 left, 1 switch; 6 right-handed
// pitchers, 3 left.
//   team(code, name), pair()      plain teams: no ratings, so every rating hook has its placeholder
//                                 value (an average big-leaguer). The unit tests use these.
//   average(code, name)           the same players with every rating written out at AVG, 50 (average grades,
//                                 Balanced tendencies; defense and running from step 1.4, Framing for
//                                 the catcher): tools/worth.js and tools/lib/value.js move one rating from here
//   rated(code, name, rng)        players with ratings drawn with a league-like spread (step 1.3)
//   ratedPair(rng)                two rated teams; rng is a B3.rng generator used only for the draws
//   generated(B3, code, name, rng, ctx)  a team of generated players (Session 27: B3.players, M2 step 2.1a): one
//                                 squad's regulars in ORDER's batting order, its first starter and its 8 relievers
//                                 (ids are the generator's; ctx from B3.players.context(), shared by a league)
//   generatedPair(B3, rng)        two generated teams
// The rated spread is Claude's default for testing (each rating about AVG +- 10, independent); M2's player
// generation replaces it (calibrate.js's targets use generated teams from Session 27).
'use strict';

const ORDER = [['CF', 'L'], ['SS', 'R'], ['1B', 'L'], ['DH', 'R'], ['3B', 'R'], ['RF', 'S'], ['LF', 'R'], ['C', 'R'], ['2B', 'L']];
const STAFF = [
  ['SP', 'SP', 'R', ['FF', 'SI', 'SL', 'CH', 'CU']],
  ['CL', 'CL', 'R', ['FF', 'SL', 'FS']],
  ['SU1', 'SU', 'L', ['FF', 'SL', 'CH']],
  ['SU2', 'SU', 'R', ['SI', 'SL', 'FS']],
  ['MR1', 'MR', 'L', ['FF', 'CU', 'CH']],
  ['MR2', 'MR', 'R', ['SI', 'SL', 'FC']],
  ['MR3', 'MR', 'R', ['FF', 'FC', 'CU', 'CH']],
  ['MR4', 'MR', 'L', ['SI', 'SL', 'CH']],
  ['LR', 'LR', 'R', ['FF', 'SL', 'CU', 'CH', 'FS']]
];
// R2.0b, the key reset: Barrel (Contact and Timing), Vision (Recognition), Mastery (a pitch's grade); no Deception or Aim.
const HIT = require('./load').loadCore().ratings.HIT; // R2.2s: the one hitting list (B3.ratings.HIT)
const PIT = ['velocity', 'command'];
// Defense and running (step 1.4): every hitter has them; Framing only catchers.
const DEF = ['range', 'hands', 'arm', 'speed', 'baserunning'];
// Stamina ratings that give the placeholder pitches by role (B3.tune.STAMINA: SP 82, LR 50, others 28; RATE.stamina's rows
// 10 and 20 at 18 and 57 pitches, where relievers sit at about 10-20).
// The average rating (B3.ratings.AVG: 50 from R2.0a, the 50 anchor; 60 before, with every rating here 10 higher). Stamina on the
// same scale from R2.0b (it kept its own, an average starter 60, through R2.0a).
const AVG = 50;
const STAMINA = { SP: 50, LR: 10 + 10 * 32 / 39, other: 10 + 10 * 10 / 39 };

// A team in the shape B3.game.create takes. fill(player, kind) adds ratings ('hitter' or 'pitcher').
function team(code, name, fill) {
  const players = {}, lineup = [];
  for (const [pos, bats] of ORDER) {
    const id = code + '-' + pos;
    players[id] = { id: id, name: code + ' ' + pos, bats: bats, throws: bats === 'L' ? 'L' : 'R' };
    if (fill) fill(players[id], 'hitter');
    lineup.push({ id: id, pos: pos });
  }
  const pitchers = [];
  for (const [slot, role, throws, pitches] of STAFF) {
    const id = code + '-' + slot;
    players[id] = { id: id, name: code + ' ' + slot, role: role, bats: throws, throws: throws, pitches: pitches.slice() };
    if (fill) fill(players[id], 'pitcher');
    pitchers.push(id);
  }
  return { id: code, code: code, name: name, players: players, lineup: lineup, pitcher: pitchers[0], bullpen: pitchers.slice(1) };
}

function pair() {
  return { away: team('AWY', 'Away Testers'), home: team('HOM', 'Home Testers') };
}

function average(code, name) {
  return team(code, name, (p, kind) => {
    p.ratings = {};
    if (kind === 'hitter') {
      for (const k of HIT.concat(DEF)) p.ratings[k] = AVG;
      if (p.id.endsWith('-C')) p.ratings.framing = AVG;
      p.tendencies = { aggressiveness: AVG, swingPath: AVG };
    } else {
      for (const k of PIT) p.ratings[k] = AVG;
      p.ratings.stamina = STAMINA[p.role] || STAMINA.other;
      p.arsenal = {};
      for (const type of p.pitches) p.arsenal[type] = { mastery: AVG, shape: 0 };
      if (p.arsenal.CH) p.arsenal.CH.gap = 8.1; // Session 34: the league's mean change-up gap (B3.players GEN.chGap)
      p.tendencies = { armSlot: AVG, zoneIntent: AVG };
    }
  });
}

function averagePair() {
  return { away: average('AWY', 'Away Testers'), home: average('HOM', 'Home Testers') };
}

function rated(code, name, rng) {
  const draw = (mean, sd) => Math.round(Math.min(99, Math.max(1, rng.normal(mean, sd)))); // the scale's 1-99 (R2.0b; was 20-99)
  // A tendency (continuous from R2.0b) from the old 1 : 2 : 1 pick: the bucket's middle value, so the draws stay as they were.
  const style = () => [35, AVG, 65][rng.weighted([1, 2, 1])];
  return team(code, name, (p, kind) => {
    p.ratings = {};
    if (kind === 'hitter') {
      for (const k of HIT.concat(DEF)) p.ratings[k] = draw(AVG, 10);
      if (p.id.endsWith('-C')) p.ratings.framing = draw(AVG, 10);
      p.tendencies = { aggressiveness: style(), swingPath: style() };
    } else {
      const reliever = p.role !== 'SP';
      p.ratings.velocity = draw(reliever ? AVG + 3 : AVG, 10);
      p.ratings.command = draw(AVG, 10);
      // Stamina (relievers at about 10-20; 10 lower from R2.0b): about the same pitches as before (LR 49 +- 5, others 28 +- 5);
      // starters at 52 +- 6 (about 88 +- 4 pitches a start).
      p.ratings.stamina = p.role === 'SP' ? draw(52, 6) : p.role === 'LR' ? draw(17.9, 1.3) : draw(12.6, 1.3);
      p.arsenal = {};
      for (const type of p.pitches) {
        p.arsenal[type] = { mastery: draw(AVG, 10), shape: Math.round(Math.max(-1, Math.min(1, rng.normal(0, 0.4))) * 10) / 10 };
      }
      p.tendencies = { armSlot: AVG, zoneIntent: AVG };
    }
  });
}

function ratedPair(rng) {
  return { away: rated('AWY', 'Away Testers', rng), home: rated('HOM', 'Home Testers', rng) };
}

function generated(B3, code, name, rng, ctx) {
  const sq = B3.players.squad(rng, ctx || B3.players.context());
  const players = {}, lineup = [];
  const byPos = {};
  for (const p of sq.regulars) byPos[p.pos] = p;
  for (const [pos] of ORDER) { const p = byPos[pos]; players[p.id] = p; lineup.push({ id: p.id, pos: pos }); }
  const staff = [sq.starters[0]].concat(sq.relievers);
  for (const p of staff) players[p.id] = p;
  return { id: code, code: code, name: name, players: players, lineup: lineup, pitcher: staff[0].id, bullpen: staff.slice(1).map((p) => p.id) };
}

function generatedPair(B3, rng) {
  const ctx = B3.players.context();
  return { away: generated(B3, 'AWY', 'Away Testers', rng, ctx), home: generated(B3, 'HOM', 'Home Testers', rng, ctx) };
}

module.exports = { AVG, team, pair, average, averagePair, rated, ratedPair, generated, generatedPair, HIT, PIT, DEF, STAMINA };
