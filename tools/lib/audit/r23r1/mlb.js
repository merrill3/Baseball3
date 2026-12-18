'use strict';
// R2.3r1 (docs/overhaul/phase2-r23.md 6.3 item 1e): errors and wild pitches, measured on MLB (audit cache v2, 2024-26).
// Measuring only: nothing here goes into js/ or tune.js. Usage:
//   node tools/lib/audit/r23r1/mlb.js CACHE [--json=FILE] [--years=2024,2025,2026]
// CACHE is audit-cache-v2's folder (docs/overhaul/runbook.md "Getting the cache"); it also holds the release's raw files read
// here: mlbapi_YYYY.json (primary positions, for the catcher), bref_field.html (league fielding totals by year: E, WP, PB, SB),
// bref_baserun_YYYY.html (teams' ROE), frame_YYYY.csv (Savant framing), pop_YYYY.csv (catchers' pop time and arm),
// pit_YYYY.csv (pitchers' BB %, a check). The engine's side is engine.js beside this file.
//
// ---- PRE-REGISTRATION (written before any number of this packet was computed; Claude's defaults unless marked) ----
// What the cache has and hasn't (looked at before writing this, as format only): no `des` text, no fielder columns, no
//   wild-pitch / passed-ball / balk / steal events (Statcast's `events` is on a PA's last pitch only). So every runner event
//   between pitches is INFERRED from the base-out state of consecutive pitches of one PA (runner ids on_1b..on_3b, outs).
//   The release's bref_field.html table of league totals by year (E, WP, PB, SB a team-game) was seen while checking its
//   format; it is used only as a check on the inference, never to set a cut. statsapi (play-by-play) is not reachable here.
// Team-games = 2 x distinct game_pk. Every rate is a team-game unless said.
//
// (b) WILD PITCHES, PASSED BALLS, BALKS (the inference)
// - A "step" = pitch i and pitch i+1 of the same PA (same game, at_bat_number, pitch_number + 1). Each runner is followed by id:
//   base at i -> base at i+1, or gone (scored if the outs didn't rise when the runner disappeared, out if they did). Steps with any out
//   added (CS, pickoffs, runners out) are kept apart and don't count as advances.
// - A step "advances" when no out is added and at least one runner gains a base. Its pattern = each runner's bases gained.
// - Dead-ball steps: pitch i's description is foul or foul_bunt (the ball is dead, no runner can advance on that pitch). An advance
//   there happened between pitches with no pitch: a balk or an error on a pickoff / return throw. Live steps: every other
//   description (ball, blocked_ball, called_strike, swinging_strike(_blocked), foul_tip, pitchout, missed_bunt, automatic_*).
// - The between-pitch bucket (balks + pickoff-throw errors) = dead-ball advances per dead-ball step with runners on x every step
//   with runners on (the rate assumed not to depend on what the pitch before was). Balks alone can't be told from pickoff
//   errors here; the share of those advances where every runner moved exactly one base (a balk's pattern) is reported.
// - WP + PB on live steps, by location excess: grid of pitch i's plate_x (0.5 ft bins, |x| to 3 ft, beyond pooled) x plate_z
//   (0.5 ft bins from -1 to 6 ft, beyond pooled). Runner context = the occupied bases (7 groups). The steal baseline per context
//   = the advance rate on live steps whose pitch is in the core (|plate_x| <= 1.0, 1.5 <= plate_z <= 3.5). Excess in a cell =
//   advances - sum over its steps of their context's baseline. WP + PB (within-PA) = the sum of positive cell excesses.
//   The "wild region" W = the cells whose excess per step exceeds 5x the league's mean baseline, chosen on 2025 and used for every
//   season. (Steals of a pitch in W count in the baseline, so the excess is WP + PB + anything else location-driven.)
// - PB against WP: the cache can't tell them. Pre-set: excess in cells with plate_z >= 1.0 and |plate_x| <= 1.5 (a pitch the catcher
//   should hold) is "PB-like", the rest "WP-like"; their split is set beside B-Ref's PB / (WP + PB) as a check, not fitted.
// - WP / PB on a PA's last pitch (missed by the steps): (i) ball four with a runner who gains more than the force gives; (ii) strike
//   three (events strikeout) where the batter is on base at the next PA's first pitch (the dropped third strike: reached on a WP,
//   PB or error; the engine has no dropped third strike). Both counted from the next PA's first pitch in the same half-inning.
// - Runners' moves on WP / PB: the patterns of W-region advances minus the core's (steal) pattern shares x W's baseline count:
//   each runner +1 / +2 / scores; scores from second; by the occupied bases. And by the base-out state (8 base states x outs).
// - The WP / PB pitches: the excess by type (FF SI FC SL ST CU CH FS, folded as k1), by count (balls-strikes), by how far below the
//   zone's bottom (sz_bot) and how far wide (|plate_x| - 0.83), each as the excess per step and its share of the total.
// - The run value of a WP / PB advance: MLB's RE24 matrix (built from the cache, as runledger.js does) on the inferred steps.
//
// (a) ERRORS
// - Total errors: B-Ref's league E a team-game by year (bref_field.html). Reached on error (ROE): events field_error a team-game;
//   B-Ref's teams' ROE (bref_baserun) as a check.
// - ROE by batted-ball type (bb_type; bunts apart) x fielder. The fielder isn't in the cache: it's inferred from the spray
//   angle phi (deg, from hc_x, hc_y: atan2(hc_x - 125.42, 198.27 - hc_y), 0 = center, minus = third-base side) and the distance
//   D (ft, 2.5 x the hc distance from home, Savant's scale): an air ball (line, fly, popup) with D > 180 -> LF (phi < -15),
//   CF, RF (phi > 15); a popup with D < 60 -> C; everything else (grounders, short air balls) -> 3B (phi < -28), SS (-28..-5),
//   P (|phi| <= 5 and D < 90), SS / 2B by sign (|phi| <= 5, D >= 90), 2B (5..28), 1B (> 28). Bunts -> P / C / 3B / 1B by the same
//   angles with D < 60 -> C. Chances by fielder = every ball in play so assigned (outs, hits, errors); ROE per chance by fielder x
//   type is the rate r2 can build on.
// - Errors that don't put the batter on = total E - ROE (a team-game, by year). Their kinds, where the cache shows them: (i) the
//   between-pitch bucket above (pickoff-throw errors are inside it, with balks); (ii) a steal with an extra base: a live step on a
//   core pitch where a runner gains 2+ bases with no out (a steal plus a throwing error, or a ball through); (iii) the rest (throws
//   after hits and outs, dropped throws on force plays, errors on a runner's advance) as the remainder, not split.
//   Bases each: (ii) measured; the rest not measurable here (reported as unknown, with r2's default of one base named as such).
// - The earned-run effect: the cache has no earned runs. MLB's earned share (.911-.923, DESIGN.md section 7, from Session 64's
//   sources) is cited, not re-measured; the engine's own split of its unearned runs (ROE vs placed runner) is measured in engine.js.
//
// (c) THE CATCHER'S PART
// - The catcher inferred as k1 did (r23k1/mlb.js): the one batter with MLB primary position C who batted for the fielding side in
//   that game; game-sides with 0 or 2+ are dropped (the kept share reported).
// - Per catcher-season: y = the excess on live W-region steps with runners on (advance minus its context's baseline); the rate =
//   mean y. Also pitcher-adjusted: y minus the pitcher-season's mean y in the same half (k1's way). A second view with a bigger
//   sample: the blocked share = W-region pitches (any base state) described blocked_ball / swinging_strike_blocked.
// - Stability: split halves by game (k1's hash of game_pk); r, Spearman-Brown SB = 2r / (1 + r); year to year r (2024->25 and
//   2025->26 pooled); true SD = sqrt(cov of the halves); 95 % intervals by a bootstrap over units (500, seed 20261218). Floors:
//   80 W steps with runners on a half, 160 a season (blocked share: 150 W pitches a half, 300 a season).
//   Stable = SB's interval and the year-to-year r's interval both exclude 0.
// - Against framing (frame_YYYY rv_tot / pitches x 1000) and arm (pop_YYYY pop_2b_sba; maxeff_arm_2b_3b_sba): Pearson r per
//   catcher-season with a bootstrap interval.
// - The rule (pre-set) for r3: if the catcher's excess is stable AND its size (true SD x W steps with runners a team-game x the run
//   value of an advance x 10 / 12.2 per +10) is at least the floor's 0.05 runs a team-game per +10 * 0.5 (half the floor), blocking
//   reads a catcher rating (Hands the candidate; a link to framing or arm with |r| >= 0.3 and an interval clear of 0 names that one
//   instead). Else blocking is league-wide.
//
// (d) THE PITCHER'S PART
// - Per pitcher-season: the W share of the pitcher's pitches (all base states) and the excess per W step with runners on (catcher-adjusted:
//   y minus the catcher-season's mean, same half). Stability as in (c); floors: 300 pitches a half (W share), 60 W steps with runners
//   on a half (excess); seasons double.
// - Against command: the pitcher's BB % (walks / PA, from the cache) and zone % (zones 1-9 / pitches): Pearson r per pitcher-season (with
//   both floors met), and the W share by thirds of BB % (the Session 37 question: MLB's dirt pitches flat in walks?).
// - The rule (pre-set) for r3: the WP chance per W pitch is league-wide unless the pitcher's excess is stable (as in (c)); the
//   number of W pitches is the pitcher's, from where the pitcher throws (the engine's dirt pitches must then follow MLB's W share by thirds
//   of BB %; engine.js measures the engine's).
//
// Anything added after the first look at the numbers is marked "ADDED AFTER THE FIRST LOOK" where it's computed.
// Execution details fixed while writing the code, before any number was computed (not changes of method):
// - A step is kept only when pitch i+1 is pitch_number + 1 (a gap means an unlogged event); runner ids that can't be
//   matched (a runner appears from nowhere, or goes back a base) make the step 'odd' and it is dropped and counted.
// - W cells need at least 30 live steps with runners on in 2025, so a 1-step cell can't enter W by chance.
// - Excess run value per step = (RE after - RE before + runs) minus the core pitches' mean for the same occupancy,
//   on steps with no out added (the RE24 matrix is runledger's, re_matrix in its JSON; index outs x 8 + occupancy mask).
// - Ball four's forced advances: batter to 1B, each runner moves only if every base behind that runner is filled. "Extra" means
//   any runner (or the batter) beyond that. Its baseline is the extra rate on ball-four pitches outside W.
// - In-zone share for (d) is the cache's attack zone (heart or shadowIn), since the cache has no 1-9 zone numbers.
// - The engine side runs this same file on the engine cache (tools/audit.js engine-cache, seeds 1-3; catchers from
//   players-YYYY.json pos C; no spray columns there, so its ROE by fielder comes from r23r1/engine.js's pa.fl).
// ---- END OF PRE-REGISTRATION ----
const fs = require('fs');
const path = require('path');
const cache = require('../cache');

const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'outs_when_up', 'on_1b', 'on_2b', 'on_3b', 'description',
  'events', 'plate_x', 'plate_z', 'sz_bot', 'pitch_type', 'balls', 'strikes', 'pitcher', 'batter', 'bb_type', 'hc_x', 'hc_y', 'bunt', 'zone'];
const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], TI = Object.fromEntries(TY.map((t, i) => [t, i])), FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const DEAD = new Set(['foul', 'foul_bunt']);
const BLOCKED = new Set(['blocked_ball', 'swinging_strike_blocked']);
const INZONE = new Set(['heart', 'shadowIn']); // the cache's attack zones; zones 1-9 aren't in it (a format note, not a change of rule)
const POS = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const BBT = { ground_ball: 'GB', line_drive: 'LD', fly_ball: 'FB', popup: 'PU' };
const REPS = 500, SEED = 20261218;
const F = { cHalf: 80, cSeason: 160, bHalf: 150, bSeason: 300, pShareHalf: 300, pShareSeason: 600, pExHalf: 60, pExSeason: 120 };
const NX = 14, NZ = 16; // plate_x bins: <-3, 12 x 0.5 ft, >3; plate_z bins: <-1, 14 x 0.5 ft, >6

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
function rng(seed) { let s = seed >>> 0; return { int: (n) => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return Math.floor((((t ^ (t >>> 14)) >>> 0) / 4294967296) * n); } }; }
const hashHalf = (pk) => (Math.imul(pk, 2654435761) >>> 16) & 1;
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);
const xBin = (x) => (x < -3 ? 0 : x >= 3 ? NX - 1 : 1 + Math.floor((x + 3) / 0.5));
const zBin = (z) => (z < -1 ? 0 : z >= 6 ? NZ - 1 : 1 + Math.floor((z + 1) / 0.5));
const cellOf = (x, z) => (Number.isFinite(x) && Number.isFinite(z) ? xBin(x) * NZ + zBin(z) : -1);
const cellName = (c) => { const xb = Math.floor(c / NZ), zb = c % NZ; const xs = xb === 0 ? '<-3' : xb === NX - 1 ? '>=3' : ((xb - 1) * 0.5 - 3).toFixed(1); const zs = zb === 0 ? '<-1' : zb === NZ - 1 ? '>=6' : ((zb - 1) * 0.5 - 1).toFixed(1); return 'x ' + xs + ', z ' + zs; };
const core = (x, z) => Math.abs(x) <= 1.0 && z >= 1.5 && z <= 3.5;
const pbLike = (x, z) => z >= 1.0 && Math.abs(x) <= 1.5;

// The fielder from the spray (pre-registered above).
function fielderOf(r) {
  if (r.hc_x === null || r.hc_y === null) return null;
  const dx = r.hc_x - 125.42, dy = 198.27 - r.hc_y, phi = Math.atan2(dx, dy) * 180 / Math.PI, D = 2.5 * Math.hypot(dx, dy);
  const bb = BBT[r.bb_type];
  if (r.bunt) return D < 60 && Math.abs(phi) <= 28 ? (D < 20 ? 'C' : 'P') : phi < 0 ? '3B' : '1B';
  if (bb !== 'GB' && D > 180) return phi < -15 ? 'LF' : phi > 15 ? 'RF' : 'CF';
  if (bb === 'PU' && D < 60) return 'C';
  if (phi < -28) return '3B';
  if (phi > 28) return '1B';
  if (Math.abs(phi) <= 5) return D < 90 ? 'P' : phi < 0 ? 'SS' : '2B';
  return phi < 0 ? 'SS' : '2B';
}

function catchersOf(dir, year) {
  const j = JSON.parse(fs.readFileSync(path.join(dir, 'mlbapi_' + year + '.json'), 'utf8'));
  return new Set(j.people.filter((p) => p.primaryPosition && p.primaryPosition.code === '2').map((p) => p.id));
}

// The release's B-Ref pages: league fielding totals by year, teams' ROE.
function brefRows(file, tableId) {
  const h = fs.readFileSync(file, 'utf8');
  const i = h.indexOf('id="' + tableId + '"'); if (i < 0) return [];
  const t = h.slice(i, h.indexOf('</table>', i));
  return [...t.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/g)].map((m) => Object.fromEntries([...m[1].matchAll(/data-stat="([^"]+)"[^>]*>([\s\S]*?)<\/t[dh]>/g)].map((c) => [c[1], c[2].replace(/<[^>]+>/g, '').trim()])));
}
function csvRows(file) {
  if (!fs.existsSync(file)) return [];
  const L = fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/).filter(Boolean);
  const split = (s) => { const o = []; let cur = '', q = false; for (const ch of s) { if (ch === '"') q = !q; else if (ch === ',' && !q) { o.push(cur); cur = ''; } else cur += ch; } o.push(cur); return o; };
  const H = split(L[0]);
  return L.slice(1).map((l) => { const v = split(l); return Object.fromEntries(H.map((k, i) => [k, v[i]])); });
}

async function readYear(dir, year) {
  const R = [];
  await cache.each(dir, (r) => { R.push(r); }, { years: [year], cols: COLS });
  R.sort((a, b) => a.game_pk - b.game_pk || a.at_bat_number - b.at_bat_number || a.pitch_number - b.pitch_number);
  return R;
}

// Runners at a pitch: [{ id, b }] for bases 1..3.
const runnersAt = (r) => [r.on_1b, r.on_2b, r.on_3b].map((id, k) => (id ? { id, b: k + 1 } : null)).filter(Boolean);
const occ = (r) => (r.on_1b ? 1 : 0) | (r.on_2b ? 2 : 0) | (r.on_3b ? 4 : 0);
const stateOf = (outs, o) => (outs >= 3 ? 24 : outs * 8 + o);

// One step i -> j of a PA: { kind: 'adv' | 'none' | 'out' | 'odd', moves: [{ from, gain }] (gain 4 - from = scored), runs }.
function step(a, b) {
  const A = runnersAt(a), B = runnersAt(b), outs = b.outs_when_up - a.outs_when_up;
  const left = new Map(B.map((x) => [x.id, x.b]));
  const moves = [], gone = [], unA = [];
  for (const x of A) { if (left.has(x.id)) { moves.push({ from: x.b, gain: left.get(x.id) - x.b }); left.delete(x.id); } else unA.push(x); }
  for (const x of unA) { // a pinch runner on the same base
    const sub = [...left].find(([, bb]) => bb === x.b);
    if (sub) { moves.push({ from: x.b, gain: 0 }); left.delete(sub[0]); } else gone.push(x);
  }
  if (left.size || moves.some((m) => m.gain < 0) || outs < 0) return { kind: 'odd' };
  if (outs > 0) return { kind: 'out', outs };
  for (const x of gone) moves.push({ from: x.b, gain: 4 - x.b });
  const adv = moves.some((m) => m.gain > 0);
  return { kind: adv ? 'adv' : 'none', moves: moves.filter((m) => m.gain > 0), runs: gone.length };
}
const pattern = (moves) => moves.slice().sort((x, y) => x.from - y.from).map((m) => m.from + (m.from + m.gain >= 4 ? '-H' : '-' + (m.from + m.gain))).join(',');

function corr(P) { const n = P.length; if (n < 5) return null; let ma = 0, mb = 0; for (const [a, b] of P) { ma += a; mb += b; } ma /= n; mb /= n; let sab = 0, saa = 0, sbb = 0; for (const [a, b] of P) { sab += (a - ma) * (b - mb); saa += (a - ma) ** 2; sbb += (b - mb) ** 2; } return { r: sab / Math.sqrt(saa * sbb), cov: sab / (n - 1), sdA: Math.sqrt(saa / (n - 1)), n }; }
const q = (a, p) => { const s = a.slice().sort((x, y) => x - y); return s[Math.floor(p * (s.length - 1))]; };
function stab(P, rg) {
  const c = corr(P); if (!c) return null;
  const rs = [], cs = []; for (let k = 0; k < REPS; k++) { const B = []; for (let j = 0; j < P.length; j++) B.push(P[rg.int(P.length)]); const b = corr(B); if (b) { rs.push(b.r); cs.push(b.cov); } }
  const sb = (r) => 2 * r / (1 + r);
  return { n: c.n, r: sig(c.r), r_ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))], sb: sig(sb(c.r)), sb_ci: [sig(sb(q(rs, 0.025))), sig(sb(q(rs, 0.975)))], obs_sd: sig(c.sdA),
    true_sd: sig(Math.sqrt(Math.max(0, c.cov))), true_sd_ci: [sig(Math.sqrt(Math.max(0, q(cs, 0.025)))), sig(Math.sqrt(Math.max(0, q(cs, 0.975))))] };
}
function rci(P, rg) { const c = corr(P); if (!c) return null; const rs = []; for (let k = 0; k < REPS; k++) { const B = []; for (let j = 0; j < P.length; j++) B.push(P[rg.int(P.length)]); const b = corr(B); if (b) rs.push(b.r); } return { n: c.n, r: sig(c.r), ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))] }; }
const stable = (s) => !!(s && s.split_half && s.year_to_year && s.split_half.sb_ci[0] > 0 && s.year_to_year.r_ci[0] > 0);

module.exports = { fielderOf, step, pattern, cellOf, cellName, core, pbLike, occ, stateOf, corr, stab, rci, stable, csvRows, brefRows, TY, TI, FOLD, POS, BBT, NX, NZ, DEAD, BLOCKED, INZONE, hashHalf, sig, rng, F, SEED };

// ---------------------------------------------------------------- one season of pitches -> steps and tallies
function engineCatchers(dir, year) {
  const f = path.join(dir, 'players-' + year + '.json');
  if (!fs.existsSync(f)) return new Set();
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  return new Set(Object.values(j.players).filter((p) => p.pos === 'C').map((p) => Number(String(p.id).replace(/^\D+/, ''))));
}
function engineCommand(dir, year) {
  const f = path.join(dir, 'players-' + year + '.json'), m = new Map();
  if (!fs.existsSync(f)) return m;
  for (const p of Object.values(JSON.parse(fs.readFileSync(f, 'utf8')).players)) if (p.ratings && p.ratings.command !== undefined) m.set(Number(String(p.id).replace(/^\D+/, '')), p.ratings.command);
  return m;
}

async function collect(dir, year, engine, RE) {
  const R = await readYear(dir, year);
  const C = engine ? engineCatchers(dir, year) : catchersOf(dir, year);
  const cBat = new Map(), games = new Set();
  for (const r of R) {
    games.add(r.game_pk);
    if (C.has(r.batter)) { const k = r.game_pk * 2 + (r.inning_topbot === 'Bot' ? 1 : 0); let s = cBat.get(k); if (!s) cBat.set(k, (s = new Set())); s.add(r.batter); }
  }
  const catcherOf = (r) => { const s = cBat.get(r.game_pk * 2 + (r.inning_topbot === 'Top' ? 1 : 0)); return s && s.size === 1 ? s.values().next().value : 0; };
  const Y = { year, engine, games: games.size, tg: 2 * games.size, pitches: R.length, live: [], dead: [], outs: { live: 0, dead: 0 }, odd: 0, gap: 0, runnerSteps: 0,
    walks: [], ks: [], bip: {}, roe: {}, roeNoSpray: 0, roeAll: 0, rows: null, pitcherBB: new Map() };
  // per-row compact arrays for the W share and the blocked share (all pitches, runners or not)
  const n = R.length, rows = { cell: new Int16Array(n), pit: new Int32Array(n), cat: new Int32Array(n), half: new Int8Array(n), blocked: new Int8Array(n), inz: new Int8Array(n) };
  Y.rows = rows;
  const sameHalf = (a, b) => a.game_pk === b.game_pk && a.inning === b.inning && a.inning_topbot === b.inning_topbot;
  for (let i = 0; i < n; i++) {
    const r = R[i];
    rows.cell[i] = cellOf(r.plate_x, r.plate_z); rows.pit[i] = r.pitcher; rows.cat[i] = catcherOf(r); rows.half[i] = hashHalf(r.game_pk);
    rows.blocked[i] = BLOCKED.has(r.description) ? 1 : 0; rows.inz[i] = INZONE.has(r.zone) ? 1 : 0;
    if (r.events) { // a PA's last pitch
      const pb = Y.pitcherBB.get(r.pitcher) || { pa: 0, bb: 0 }; pb.pa++; if (r.events === 'walk') pb.bb++; Y.pitcherBB.set(r.pitcher, pb);
      if (r.description === 'hit_into_play') {
        const kind = r.bunt === 1 ? 'bunt' : BBT[r.bb_type] || 'unk', f = fielderOf(r) || 'unk', k = f + '|' + kind;
        Y.bip[k] = (Y.bip[k] || 0) + 1;
        if (r.events === 'field_error') { Y.roe[k] = (Y.roe[k] || 0) + 1; Y.roeAll++; if (f === 'unk') Y.roeNoSpray++; }
      } else if (r.events === 'field_error') Y.roeAll++;
    }
    const nx = R[i + 1];
    if (!nx || !sameHalf(r, nx)) continue;
    const samePA = nx.at_bat_number === r.at_bat_number;
    if (samePA) {
      if (nx.pitch_number !== r.pitch_number + 1) { Y.gap++; continue; }
      const o = occ(r); if (!o) continue;
      const s = step(r, nx);
      if (s.kind === 'odd') { Y.odd++; continue; }
      Y.runnerSteps++;
      const dead = DEAD.has(r.description);
      if (s.kind === 'out') { Y.outs[dead ? 'dead' : 'live']++; continue; }
      const rv = RE[stateOf(nx.outs_when_up, occ(nx))] - RE[stateOf(r.outs_when_up, o)] + (s.runs || 0);
      const adv = s.kind === 'adv' ? 1 : 0, bases = adv ? s.moves.reduce((a, m) => a + m.gain, 0) : 0, pat = adv ? pattern(s.moves) : '';
      if (dead) { Y.dead.push({ ctx: o, adv, one: adv && s.moves.every((m) => m.gain === 1) && s.moves.length === runnersAt(r).length ? 1 : 0, rv, pat }); continue; }
      const t = TI[r.pitch_type] !== undefined ? r.pitch_type : FOLD[r.pitch_type] || 'oth';
      Y.live.push({ ctx: o, cell: rows.cell[i], adv, bases, rv, pat, two: adv && s.moves.some((m) => m.gain >= 2) ? 1 : 0,
        x: r.plate_x, z: r.plate_z, szb: r.sz_bot, t, cnt: r.balls + '-' + r.strikes, pit: r.pitcher, cat: rows.cat[i], half: rows.half[i], blk: rows.blocked[i] });
    } else if (r.events === 'walk' || r.events === 'strikeout') {
      if (nx.pitch_number !== 1) continue;
      if (r.events === 'strikeout') {
        const reached = [nx.on_1b, nx.on_2b, nx.on_3b].includes(r.batter) && nx.outs_when_up === r.outs_when_up;
        Y.ks.push({ cell: rows.cell[i], reached: reached ? 1 : 0, pit: r.pitcher, cat: rows.cat[i] });
      } else {
        if (nx.outs_when_up !== r.outs_when_up) continue;
        const before = [r.on_1b, r.on_2b, r.on_3b], forced = [r.batter, null, null], scoredForced = [];
        // forced chain: a runner moves only if every base behind that runner is filled
        if (before[0]) { forced[1] = before[0]; if (before[1]) { forced[2] = before[1]; if (before[2]) scoredForced.push(before[2]); } else forced[2] = before[2]; }
        else { forced[1] = before[1]; forced[2] = before[2]; }
        const after = [nx.on_1b, nx.on_2b, nx.on_3b];
        const where = (id, arr) => arr.indexOf(id);
        let extra = 0;
        for (let b = 0; b < 3; b++) { const id = forced[b]; if (!id) continue; const w = where(id, after); if (w > b || (w < 0 && !scoredForced.includes(id))) extra = 1; }
        Y.walks.push({ cell: rows.cell[i], extra, o: occ(r) });
      }
    }
  }
  return Y;
}

// ---------------------------------------------------------------- the baseline, W, and the league's numbers
function baselines(Y) {
  const B = { adv: new Float64Array(8), rv: new Float64Array(8), n: new Float64Array(8), pat: Array.from({ length: 8 }, () => ({})) };
  for (const s of Y.live) if (core(s.x, s.z)) { B.n[s.ctx]++; B.adv[s.ctx] += s.adv; B.rv[s.ctx] += s.rv; if (s.adv) B.pat[s.ctx][s.pat] = (B.pat[s.ctx][s.pat] || 0) + 1; }
  for (let c = 1; c < 8; c++) { B.adv[c] /= B.n[c] || 1; B.rv[c] /= B.n[c] || 1; for (const k in B.pat[c]) B.pat[c][k] /= B.n[c]; }
  let a = 0, m = 0; for (let c = 1; c < 8; c++) { a += B.adv[c] * B.n[c]; m += B.n[c]; } B.mean = a / m;
  return B;
}
function chooseW(Y, B, mult) {
  mult = mult || 5;
  const S = new Map();
  for (const s of Y.live) { if (s.cell < 0) continue; const c = S.get(s.cell) || { n: 0, e: 0 }; c.n++; c.e += s.adv - B.adv[s.ctx]; S.set(s.cell, c); }
  const W = new Set(), table = [];
  for (const [cell, c] of S) { const ex = c.e / c.n; if (c.n >= 30 && ex > mult * B.mean) W.add(cell); if (c.n >= 30) table.push([cell, c.n, ex]); }
  return { W, table };
}
const DEPTH = (s) => { const d = s.z - s.szb; return !Number.isFinite(d) ? 'na' : d < -1.5 ? '<-1.5' : d < -1 ? '-1.5..-1' : d < -0.5 ? '-1..-0.5' : d < 0 ? '-0.5..0' : '>=0 (above sz_bot)'; };
const WIDE = (s) => { const w = Math.abs(s.x) - 0.83; return !Number.isFinite(w) ? 'na' : w < 0 ? 'over the plate' : w < 0.5 ? '0-0.5 ft off' : w < 1 ? '0.5-1' : w < 1.5 ? '1-1.5' : '>=1.5'; };

function league(Y, B, W) {
  const tg = Y.tg, per = (x) => sig(x / tg), o = { year: Y.year, games: Y.games, team_games: tg, pitches: Y.pitches };
  o.steps = { runner_steps: Y.runnerSteps, live: Y.live.length, dead: Y.dead.length, out_live: Y.outs.live, out_dead: Y.outs.dead, odd_dropped: Y.odd, gap_dropped: Y.gap };
  o.baseline = { core_adv_rate_mean: sig(B.mean), by_occ: Array.from({ length: 7 }, (_, k) => ({ occ: k + 1, n: B.n[k + 1], adv: sig(B.adv[k + 1]), rv: sig(B.rv[k + 1]) })) };
  // live: W excess, all non-core excess, PB-like split
  let nW = 0, eW = 0, rW = 0, eAll = 0, rAll = 0, ePB = 0, two = 0, nWblk = 0;
  const grp = { type: {}, count: {}, depth: {}, wide: {} }, patW = {}, patExp = {};
  const add = (g, k, e) => { const c = g[k] || (g[k] = { n: 0, e: 0 }); c.n++; c.e += e; };
  for (const s of Y.live) {
    const e = s.adv - B.adv[s.ctx], er = s.rv - B.rv[s.ctx];
    if (core(s.x, s.z)) { if (s.two) two++; continue; }
    eAll += e; rAll += er;
    if (!W.has(s.cell)) continue;
    nW++; eW += e; rW += er; nWblk += s.blk;
    if (pbLike(s.x, s.z)) ePB += e;
    add(grp.type, s.t, e); add(grp.count, s.cnt, e); add(grp.depth, DEPTH(s), e); add(grp.wide, WIDE(s), e);
    if (s.adv) patW[s.pat] = (patW[s.pat] || 0) + 1;
    for (const k in B.pat[s.ctx]) patExp[k] = (patExp[k] || 0) + B.pat[s.ctx][k];
  }
  const fin = (g) => Object.fromEntries(Object.entries(g).sort((a, b) => b[1].e - a[1].e).map(([k, c]) => [k, { n: c.n, excess: sig(c.e), per_step: sig(c.e / c.n) }]));
  o.live = { W_steps_tg: per(nW), W_excess_events_tg: per(eW), W_excess_runs_tg: per(rW), W_excess_per_step: sig(eW / nW), W_runs_per_excess_event: sig(rW / eW),
    noncore_excess_events_tg: per(eAll), noncore_excess_runs_tg: per(rAll), pb_like_share_of_W_excess: sig(ePB / eW), W_steps_blocked_share: sig(nWblk / nW),
    by: { type: fin(grp.type), count: fin(grp.count), depth_below_sz_bot: fin(grp.depth), how_far_wide: fin(grp.wide) },
    patterns: Object.entries(Object.assign({}, ...Object.keys(Object.assign({}, patW, patExp)).map((k) => ({ [k]: (patW[k] || 0) - (patExp[k] || 0) }))))
      .sort((a, b) => b[1] - a[1]).slice(0, 10).map(([k, v]) => ({ pattern: k, excess: sig(v), share: sig(v / eW) })) };
  o.steal_core_two_bases_tg = per(two);
  // ADDED AFTER THE FIRST LOOK: the excess over every non-core pitch by depth below sz_bot x how far wide (r3's form),
  // and the steps a team-game in each cell (the engine's are read against MLB's per-step chance in main).
  const G = {};
  for (const s of Y.live) { if (core(s.x, s.z)) continue; const k = DEPTH(s) + ' | ' + WIDE(s); const c = G[k] || (G[k] = { n: 0, e: 0, r: 0, blk: 0 }); c.n++; c.e += s.adv - B.adv[s.ctx]; c.r += s.rv - B.rv[s.ctx]; c.blk += s.blk; }
  o.grid_noncore = Object.fromEntries(Object.keys(G).sort().map((k) => [k, { steps_tg: sig(G[k].n / tg), excess_per_step: sig(G[k].e / G[k].n), runs_per_step: sig(G[k].r / G[k].n), blocked_share: sig(G[k].blk / G[k].n), n: G[k].n }]));
  let bn = [0, 0], be = [0, 0]; for (const s of Y.live) { if (core(s.x, s.z)) continue; bn[s.blk]++; be[s.blk] += s.adv - B.adv[s.ctx]; }
  o.noncore_by_blocked = { not_blocked: { steps_tg: sig(bn[0] / tg), excess_per_step: sig(be[0] / bn[0]) }, blocked: { steps_tg: sig(bn[1] / tg), excess_per_step: sig(be[1] / bn[1]) } };
  let ta = 0; for (const s of Y.live) ta += s.adv; o.live_adv_events_tg = per(ta);
  // dead-ball steps: the between-pitch bucket (balks + pickoff-throw errors)
  let dn = 0, da = 0, d1 = 0, dr = 0; for (const s of Y.dead) { dn++; da += s.adv; d1 += s.one; dr += s.rv; }
  o.between_pitch = { dead_steps: dn, adv_rate: sig(da / dn), events_tg: per((da / dn) * Y.runnerSteps), every_runner_one_base_share: sig(d1 / da), runs_tg: per((dr / dn) * Y.runnerSteps) };
  // last pitches
  const wk = { w: [0, 0], o: [0, 0] }; for (const s of Y.walks) { const k = W.has(s.cell) ? 'w' : 'o'; wk[k][0]++; wk[k][1] += s.extra; }
  const kr = { w: [0, 0], o: [0, 0] }; for (const s of Y.ks) { const k = W.has(s.cell) ? 'w' : 'o'; kr[k][0]++; kr[k][1] += s.reached; }
  const wEx = wk.w[1] - wk.w[0] * (wk.o[1] / Math.max(1, wk.o[0]));
  o.last_pitch = { walks_in_W: wk.w[0], walk_extra_rate_W: sig(wk.w[1] / wk.w[0]), walk_extra_rate_outside: sig(wk.o[1] / wk.o[0]), walk_excess_tg: per(wEx),
    k_reached_tg: per(kr.w[1] + kr.o[1]), k_reached_in_W_share: sig(kr.w[1] / (kr.w[1] + kr.o[1])) };
  o.wp_pb_estimate_tg = per(eW + wEx + kr.w[1] + kr.o[1]);
  // W share and the blocked share of W pitches, all pitches
  let wp = 0, wb = 0; const rows = Y.rows; for (let i = 0; i < rows.cell.length; i++) if (W.has(rows.cell[i])) { wp++; wb += rows.blocked[i]; }
  o.W_pitch_share = sig(wp / Y.pitches); o.W_pitches_tg = per(wp); o.W_pitches_blocked_share = sig(wb / wp);
  // errors that put the batter on
  const fl = {};
  for (const k of Object.keys(Y.bip)) { const [f, kind] = k.split('|'); (fl[f] = fl[f] || {})[kind] = { ch: Y.bip[k], roe: Y.roe[k] || 0, per_1000: sig(1000 * (Y.roe[k] || 0) / Y.bip[k]) }; }
  const roeBip = Object.values(Y.roe).reduce((a, b) => a + b, 0);
  o.roe = { tg: per(Y.roeAll), on_bip_tg: per(roeBip), no_spray: Y.roeNoSpray, by_fielder_kind: fl };
  return o;
}

// ---------------------------------------------------------------- the catcher's and the pitcher's parts
// e: excess events per W step with runners on; r: the same in runs. adj: the other side's leave-one-out mean taken out.
function unitTables(Ys, Bs, W) {
  const cat = new Map(), pit = new Map(); // key id|year -> { h: [half0, half1] } with n, e, r, ea, ra, wp, wpn, blk, pitches, inz
  const cell = (m, id, y) => { const k = id + '|' + y; let u = m.get(k); if (!u) m.set(k, (u = { id, y, h: [0, 1].map(() => ({ n: 0, e: 0, r: 0, ea: 0, ra: 0, wp: 0, blk: 0, p: 0, inz: 0 })) })); return u; };
  for (const Y of Ys) {
    const B = Bs[Y.year], ws = Y.live.filter((s) => W.has(s.cell) && !core(s.x, s.z));
    const mE = ws.reduce((a, s) => a + s.adv - B.adv[s.ctx], 0) / ws.length, mR = ws.reduce((a, s) => a + s.rv - B.rv[s.ctx], 0) / ws.length;
    const P = new Map(), Cm = new Map(), PC = new Map();
    const acc = (m, k, e, r) => { const c = m.get(k) || [0, 0, 0]; c[0]++; c[1] += e; c[2] += r; m.set(k, c); };
    for (const s of ws) { const e = s.adv - B.adv[s.ctx], r = s.rv - B.rv[s.ctx]; acc(P, s.pit, e, r); if (s.cat) { acc(Cm, s.cat, e, r); acc(PC, s.pit + '|' + s.cat, e, r); } }
    const loo = (tot, part, i) => { const n = tot[0] - (part ? part[0] : 0); return n >= 20 ? (tot[i] - (part ? part[i] : 0)) / n : i === 1 ? mE : mR; };
    for (const s of ws) {
      const e = s.adv - B.adv[s.ctx], r = s.rv - B.rv[s.ctx], pc = s.cat ? PC.get(s.pit + '|' + s.cat) : null;
      if (s.cat) { const h = cell(cat, s.cat, Y.year).h[s.half]; h.n++; h.e += e; h.r += r; h.ea += e - loo(P.get(s.pit), pc, 1) + mE; h.ra += r - loo(P.get(s.pit), pc, 2) + mR; }
      const hp = cell(pit, s.pit, Y.year).h[s.half]; hp.n++; hp.e += e; hp.r += r;
      if (s.cat) { hp.ea += e - loo(Cm.get(s.cat), pc, 1) + mE; hp.ra += r - loo(Cm.get(s.cat), pc, 2) + mR; } else { hp.ea += e; hp.ra += r; }
    }
    const R = Y.rows;
    for (let i = 0; i < R.cell.length; i++) {
      const w = W.has(R.cell[i]) ? 1 : 0;
      const hp = cell(pit, R.pit[i], Y.year).h[R.half[i]]; hp.p++; hp.wp += w; hp.inz += R.inz[i];
      if (R.cat[i] && w) { const h = cell(cat, R.cat[i], Y.year).h[R.half[i]]; h.wp++; h.blk += R.blocked[i]; }
    }
  }
  return { cat, pit };
}
const sumH = (u) => u.h.reduce((a, h) => { for (const k in h) a[k] = (a[k] || 0) + h[k]; return a; }, {});
function stability(m, val, nOf, fHalf, fSeason, rg) {
  const halves = [], seasons = new Map();
  for (const u of m.values()) {
    if (nOf(u.h[0]) >= fHalf && nOf(u.h[1]) >= fHalf) halves.push([val(u.h[0]), val(u.h[1])]);
    const s = sumH(u); if (nOf(s) >= fSeason) seasons.set(u.id + '|' + u.y, val(s));
  }
  const yy = []; for (const [k, v] of seasons) { const [id, y] = k.split('|'); const nx = seasons.get(id + '|' + (Number(y) + 1)); if (nx !== undefined) yy.push([v, nx]); }
  const out = { split_half: stab(halves, rg), year_to_year: rci(yy, rg) };
  if (out.year_to_year) out.year_to_year = { n: out.year_to_year.n, r: out.year_to_year.r, r_ci: out.year_to_year.ci };
  out.stable = stable(out);
  return out;
}

// ---------------------------------------------------------------- main
function thirds(list, key, val, wt) {
  const s = list.slice().sort((a, b) => key(a) - key(b)), n = s.length, out = [];
  for (let k = 0; k < 3; k++) { const part = s.slice(Math.floor(k * n / 3), Math.floor((k + 1) * n / 3)); let a = 0, w = 0; for (const u of part) { a += val(u) * wt(u); w += wt(u); } out.push({ n: part.length, key_range: [sig(key(part[0])), sig(key(part[part.length - 1]))], value: sig(a / w) }); }
  return out;
}
async function side(dir, years, engine, RE, Wfixed, rg, mult) {
  const Ys = [], Bs = {}, L = [];
  for (const y of years) { const Y = await collect(dir, y, engine, RE); Bs[y] = baselines(Y); Ys.push(Y); console.error((engine ? 'engine ' : 'MLB ') + y + ': ' + Y.pitches + ' pitches, ' + Y.live.length + ' live steps'); }
  const Wsel = Wfixed || chooseW(Ys.find((Y) => Y.year === 2025), Bs[2025], mult);
  for (const Y of Ys) L.push(league(Y, Bs[Y.year], Wsel.W));
  const U = unitTables(Ys, Bs, Wsel.W);
  const res = { years, league: L, W: Wsel };
  const wStepsTg = L.reduce((a, l) => a + l.live.W_steps_tg, 0) / L.length, pTg = L.reduce((a, l) => a + l.pitches / l.team_games, 0) / L.length;
  const runsPerWpitch = L.reduce((a, l) => a + l.live.W_excess_runs_tg / l.W_pitches_tg, 0) / L.length;
  // catcher
  if (!engine) {
    const C = {};
    C.excess_events = stability(U.cat, (h) => h.e / h.n, (h) => h.n, F.cHalf, F.cSeason, rg);
    C.excess_events_pitcher_adj = stability(U.cat, (h) => h.ea / h.n, (h) => h.n, F.cHalf, F.cSeason, rg);
    C.excess_runs_pitcher_adj = stability(U.cat, (h) => h.ra / h.n, (h) => h.n, F.cHalf, F.cSeason, rg);
    C.blocked_share = stability(U.cat, (h) => h.blk / h.wp, (h) => h.wp, F.bHalf, F.bSeason, rg);
    const ts = C.excess_runs_pitcher_adj.split_half;
    C.size_per10_tg = ts ? sig(ts.true_sd * wStepsTg * 10 / 12.2) : null;
    C.size_per10_tg_ci = ts ? ts.true_sd_ci.map((x) => sig(x * wStepsTg * 10 / 12.2)) : null;
    // links to framing and arm
    const fr = {}, pop = {};
    for (const y of years) {
      fr[y] = new Map(csvRows(path.join(dir, 'frame_' + y + '.csv')).filter((r) => Number(r.pitches) > 0).map((r) => [Number(r.id), 1000 * Number(r.rv_tot) / Number(r.pitches)]));
      pop[y] = new Map(csvRows(path.join(dir, 'pop_' + y + '.csv')).map((r) => [Number(r.entity_id), { pop: r.pop_2b_sba === '' ? NaN : Number(r.pop_2b_sba), arm: r.maxeff_arm_2b_3b_sba === '' ? NaN : Number(r.maxeff_arm_2b_3b_sba) }]));
    }
    const link = (val, nOf, floor, other) => { const P = []; for (const u of U.cat.values()) { const s = sumH(u); if (nOf(s) < floor) continue; const o = other(u.id, u.y); if (Number.isFinite(o)) P.push([val(s), o]); } return rci(P, rg); };
    const fA = (id, y) => fr[y].get(id), pA = (id, y) => (pop[y].get(id) || {}).pop, aA = (id, y) => (pop[y].get(id) || {}).arm;
    C.links = {
      excess_vs_framing: link((s) => s.ea / s.n, (s) => s.n, F.cSeason, fA), excess_vs_pop: link((s) => s.ea / s.n, (s) => s.n, F.cSeason, pA), excess_vs_arm: link((s) => s.ea / s.n, (s) => s.n, F.cSeason, aA),
      blocked_vs_framing: link((s) => s.blk / s.wp, (s) => s.wp, F.bSeason, fA), blocked_vs_pop: link((s) => s.blk / s.wp, (s) => s.wp, F.bSeason, pA), blocked_vs_arm: link((s) => s.blk / s.wp, (s) => s.wp, F.bSeason, aA),
      excess_vs_blocked: link((s) => s.ea / s.n, (s) => (s.n >= F.cSeason && s.wp >= F.bSeason ? s.n : 0), F.cSeason, (id, y) => { const u = U.cat.get(id + '|' + y); const s = sumH(u); return s.blk / s.wp; }),
    };
    const big = Object.entries(C.links).filter(([k, v]) => k.startsWith('excess_vs_') && k !== 'excess_vs_blocked' && v && Math.abs(v.r) >= 0.3 && (v.ci[0] > 0 || v.ci[1] < 0));
    C.rule = !C.excess_runs_pitcher_adj.stable || C.size_per10_tg < 0.025 ? 'league-wide blocking (catcher excess not stable or under 0.025 per +10)'
      : big.length ? 'blocking reads the linked rating: ' + big.map((b) => b[0]).join(', ') : 'blocking reads a catcher rating (candidate: Hands)';
    res.catcher = C;
  }
  // pitcher
  const Pp = {};
  Pp.W_share = stability(U.pit, (h) => h.wp / h.p, (h) => h.p, F.pShareHalf, F.pShareSeason, rg);
  Pp.excess_events_catcher_adj = stability(U.pit, (h) => h.ea / h.n, (h) => h.n, F.pExHalf, F.pExSeason, rg);
  Pp.excess_runs_catcher_adj = stability(U.pit, (h) => h.ra / h.n, (h) => h.n, F.pExHalf, F.pExSeason, rg);
  const ws = Pp.W_share.split_half, ex = Pp.excess_runs_catcher_adj.split_half;
  Pp.size_per10_tg = { W_share: ws ? sig(ws.true_sd * pTg * runsPerWpitch * 10 / 12.2) : null, excess: ex ? sig(ex.true_sd * wStepsTg * 10 / 12.2) : null };
  const seasons = [];
  for (const u of U.pit.values()) { const s = sumH(u); if (s.p < F.pShareSeason) continue; seasons.push({ id: u.id, y: u.y, p: s.p, wp: s.wp, inz: s.inz, n: s.n, ea: s.ea }); }
  res._seasons = seasons;
  res._U = U;
  res.Ys = Ys.map((Y) => ({ year: Y.year, pitcherBB: Y.pitcherBB }));
  Object.assign(res, { pitcher: Pp, wStepsTg, pTg, runsPerWpitch });
  return res;
}

function pitcherLinks(res, rg, cmd) {
  const BB = new Map(); for (const Y of res.Ys) for (const [id, v] of Y.pitcherBB) BB.set(id + '|' + Y.year, v.pa >= 50 ? v.bb / v.pa : NaN);
  const S = res._seasons.map((s) => Object.assign(s, { bb: BB.get(s.id + '|' + s.y), zone: s.inz / s.p, share: s.wp / s.p, cmd: cmd ? cmd(s.id, s.y) : NaN })).filter((s) => Number.isFinite(s.bb));
  const o = { seasons: S.length,
    W_share_vs_BB: rci(S.map((s) => [s.share, s.bb]), rg), W_share_vs_zone: rci(S.map((s) => [s.share, s.zone]), rg),
    W_share_by_BB_thirds: thirds(S, (s) => s.bb, (s) => s.share, (s) => s.p),
    excess_per_W_step_by_BB_thirds: thirds(S.filter((s) => s.n > 0), (s) => s.bb, (s) => s.ea / s.n, (s) => s.n) };
  const Sc = S.filter((s) => Number.isFinite(s.cmd));
  if (Sc.length) { o.W_share_vs_command = rci(Sc.map((s) => [s.share, s.cmd]), rg); o.W_share_by_command_thirds = thirds(Sc, (s) => s.cmd, (s) => s.share, (s) => s.p); }
  return o;
}

async function main() {
  const dir = arg('cache', path.join(process.env.HOME || '/root', 'b3-audit/cache2'));
  const edir = arg('engine', null), out = arg('out', path.join(__dirname, 'out'));
  const RE = JSON.parse(fs.readFileSync(arg('ledger', '/root/r1work/ledger.json'), 'utf8')).re_matrix.concat([0]);
  const rg = rng(SEED);
  const M = await side(dir, [2024, 2025, 2026], false, RE, null, rg);
  const PL = pitcherLinks(M, rg, null);
  const bref = brefRows(path.join(dir, 'bref_field.html'), 'teams_standard_fielding').filter((r) => /^20\d\d$/.test(r.year_ID))
    .map((r) => ({ year: Number(r.year_ID), E: Number(r.E_def), WP: Number(r.WP), PB: Number(r.PB), SB: Number(r.SB), CS: Number(r.CS), PO: Number(r.pickoffs), RG: Number(r.runs_per_game) }));
  const roeBref = [2024, 2025, 2026].map((y) => { const t = brefRows(path.join(dir, 'bref_baserun_' + y + '.html'), 'teams_baserunning_batting').find((r) => r.team_name === ''); return { year: y, ROE: Number(t.ROE), bases_taken: Number(t.bases_taken), POCS: Number(t.POCS), pickoffs: Number(t.pickoffs) }; });
  const result = { method: 'pre-registered at the top of this file (commit c3a0d14)', mlb: { league: M.league, W_cells: [...M.W.W].sort((a, b) => a - b).map(cellName), W_table_2025: M.W.table.sort((a, b) => b[2] - a[2]).slice(0, 40).map(([c, n, e]) => ({ cell: cellName(c), n, excess_per_step: sig(e) })),
    catcher: M.catcher, pitcher: M.pitcher, pitcher_links: PL, W_steps_with_runners_tg: sig(M.wStepsTg), pitches_tg: sig(M.pTg), runs_per_W_pitch_excess: sig(M.runsPerWpitch) }, bref, bref_baserun: roeBref };
  // ADDED AFTER THE FIRST LOOK: the pre-registered W (5x the baseline) holds 0.09 of MLB's ~0.30 excess advances a
  // team-game against B-Ref's 0.34 WP + PB, and too few W steps for any catcher to reach the floors. W1 = the same
  // rule at 1x the baseline (chosen on 2025 the same way); every part is re-run on it with the same floors and seed.
  const M1 = await side(dir, [2024, 2025, 2026], false, RE, null, rng(SEED), 1);
  result.mlb_W1 = { league: M1.league.map((l) => ({ year: l.year, live: { W_steps_tg: l.live.W_steps_tg, W_excess_events_tg: l.live.W_excess_events_tg, W_excess_runs_tg: l.live.W_excess_runs_tg, W_excess_per_step: l.live.W_excess_per_step, pb_like_share_of_W_excess: l.live.pb_like_share_of_W_excess, W_steps_blocked_share: l.live.W_steps_blocked_share, by: l.live.by, patterns: l.live.patterns }, last_pitch: l.last_pitch, wp_pb_estimate_tg: l.wp_pb_estimate_tg, W_pitch_share: l.W_pitch_share, W_pitches_tg: l.W_pitches_tg, W_pitches_blocked_share: l.W_pitches_blocked_share })),
    W_cells: M1.W.W.size, catcher: M1.catcher, pitcher: M1.pitcher, pitcher_links: pitcherLinks(M1, rng(SEED), null), W_steps_with_runners_tg: sig(M1.wStepsTg), runs_per_W_pitch_excess: sig(M1.runsPerWpitch) };
  if (edir) {
    const cmdMap = {}; for (const y of [2027, 2028, 2029]) cmdMap[y] = engineCommand(edir, y);
    const E = await side(edir, [2027, 2028, 2029], true, RE, M.W, rg);
    result.engine = { league: E.league, pitcher: E.pitcher, pitcher_links: pitcherLinks(E, rg, (id, y) => cmdMap[y].get(id)), W_steps_with_runners_tg: sig(E.wStepsTg), pitches_tg: sig(E.pTg) };
    const E1 = await side(edir, [2027, 2028, 2029], true, RE, M1.W, rng(SEED));
    result.engine_W1 = { W_pitch_share: E1.league.map((l) => l.W_pitch_share), W_steps_tg: E1.league.map((l) => l.live.W_steps_tg), pitcher: E1.pitcher, pitcher_links: pitcherLinks(E1, rng(SEED), (id, y) => cmdMap[y].get(id)) };
    // ADDED AFTER THE FIRST LOOK: MLB's per-step excess by depth x width (pooled 2024-26) applied to the engine's own
    // non-core steps with runners on: the WP + PB a team-game the engine's locations would give at MLB's chance.
    const pool = {}; for (const l of M.league) for (const [k, v] of Object.entries(l.grid_noncore)) { const c = pool[k] || (pool[k] = { n: 0, e: 0 }); c.n += v.n; c.e += v.excess_per_step * v.n; }
    result.engine_at_mlb_chance = E.league.map((l) => { let x = 0; for (const [k, v] of Object.entries(l.grid_noncore)) if (pool[k] && pool[k].n >= 30) x += v.steps_tg * Math.max(0, pool[k].e / pool[k].n); return { year: l.year, wp_pb_tg: sig(x) }; });
    result.mlb_at_own_chance = M.league.map((l) => { let x = 0; for (const [k, v] of Object.entries(l.grid_noncore)) if (pool[k] && pool[k].n >= 30) x += v.steps_tg * Math.max(0, pool[k].e / pool[k].n); return { year: l.year, wp_pb_tg: sig(x) }; });
  }
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'r23r1.json'), JSON.stringify(result, null, 1) + '\n');
  console.log('wrote ' + path.join(out, 'r23r1.json'));
}
if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
Object.assign(module.exports, { collect, baselines, chooseW, league, unitTables, stability, side, pitcherLinks, sumH, DEPTH, WIDE, readYear });
