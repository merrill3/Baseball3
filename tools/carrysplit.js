// The carry spread, measured (R2.3c2 step 1; docs/overhaul/phase2-r23.md section 2, R2.3c2; state.md 200, "The carry spread"):
// every 2024-2026 air ball in audit-cache-v2 (flightfit.js's set), the real distance less the engine's carry under a set of
// flight constants, split into a park part, a game part (the day's air: the balls of one game share it) and a ball part
// (how it was struck, plus hit_distance_sc's own measuring noise, named here and not removed). Measures; changes no file.
// Usage: node tools/carrysplit.js --cache=V2 [--consts=c1|today|FILE.json] [--json=FILE]
//   --consts: c1 (default: R2.3c1's proposed constants, tools/lib/audit/v2/flightfit-r23c1.json, as the plan says "after
//   c1's model"), today (tune.js), or a JSON file whose `proposed` (or top level) holds the eight flight constants.
// The engine's carry (the old flight's, before state.md 513): flightfit.js's airFlight with no fence (the ball's first landing at the league's mean park, air 1).
// The set split (Claude's defaults): balls whose engine carry falls 40+ ft short of the fence at their direction, so a wall
//   neither stops the real ball nor bounces the engine's (selected on the engine's carry, not on the real distance, so the
//   residual isn't cut); the deeper balls are reported apart (their real distance is cut by the wall unless they left).
// The systematic part (the model's form, not a spread) is each fine bin's mean residual (exit speed 2 mph x launch angle 2
//   degrees x direction 10 degrees; bins of 8+ balls), taken out before the split (tools/lib/audit/carry/split.js).
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const cache = require('./lib/audit/cache');
const { airFlight, readBalls, oldBall, KEYS } = require('./flightfit');
const C = require('./lib/audit/carry/split');

const MARGIN = 40;
const LA_BANDS = [6, 15, 25, 35, 50, 70], CARRY_BANDS = [0, 200, 250, 300, 350, 1e9];

function constsOf(arg, B3) {
  const today = oldBall(B3);
  if (arg === 'today') return today;
  const f = arg === 'c1' || !arg ? path.join(__dirname, 'lib/audit/v2/flightfit-r23c1.json') : arg;
  const j = JSON.parse(fs.readFileSync(f, 'utf8')), src = j.proposed || j;
  const P = Object.assign({}, today);
  for (const k of KEYS) if (src[k] !== undefined) P[k] = src[k];
  return P;
}

// The engine's carry (no fence) for every ball under P; sets b.carry and b.e (real less engine).
function carryAll(balls, P) {
  for (const b of balls) { b.carry = airFlight(Object.assign({}, b, { fence: Infinity }), P).r; b.e = b.dist - b.carry; }
}

const sd = (v) => Math.sqrt(Math.max(0, v));
const r1 = (x) => +x.toFixed(1), r3 = (x) => +x.toFixed(3);

// The whole split on one set of balls. -> plain numbers (ft, or shares of carry for rel).
function splitAll(set) {
  const kept = C.demean(set, 8);
  const ft = C.nested(kept, (b) => b.u);
  for (const b of kept) b.ur = b.u / b.carry;
  const rel = C.nested(kept, (b) => b.ur);
  const py = C.nested(kept.map((b) => ({ u: b.u, park: b.park + b.year, game: b.game })));
  // The batter (info): within-game residual (park and game taken out), batter-seasons with 20+ balls.
  const gm = new Map();
  for (const b of kept) { const g = gm.get(b.game) || { n: 0, s: 0 }; g.n++; g.s += b.u; gm.set(b.game, g); }
  const bat = C.oneWay(kept.filter((b) => gm.get(b.game).n >= 2), (b) => b.batter + ':' + b.year, (b) => { const g = gm.get(b.game); return (b.u - g.s / g.n) * Math.sqrt(g.n / (g.n - 1)); }, 20);
  return { kept: kept.length, left: set.length - kept.length, ft, rel, parkYear: py, batter: bat };
}

function report(name, s) {
  const f = s.ft, r = s.rel;
  console.log(name + ': ' + s.kept + ' balls (' + s.left + ' in thin bins left out), ' + f.games + ' games, ' + f.parks + ' parks');
  console.log('  SD (ft):    park ' + sd(f.park).toFixed(2) + '   game ' + sd(f.game).toFixed(2) + '   ball ' + sd(f.ball).toFixed(2) + '   (total ' + sd(f.park + f.game + f.ball).toFixed(2) + ')' +
    (f.rawGame < 0 || f.rawPark < 0 ? '  [raw game ' + f.rawGame.toFixed(1) + ', park ' + f.rawPark.toFixed(1) + ' ft^2]' : ''));
  console.log('  SD (share of carry): park ' + (100 * sd(r.park)).toFixed(2) + '%   game ' + (100 * sd(r.game)).toFixed(2) + '%   ball ' + (100 * sd(r.ball)).toFixed(2) + '%');
  console.log('  parks by park-season (info): park ' + sd(s.parkYear.park).toFixed(2) + '   game ' + sd(s.parkYear.game).toFixed(2) + '   ball ' + sd(s.parkYear.ball).toFixed(2));
  console.log('  batter-season inside the ball part (info, 20+ balls, ' + s.batter.groups + ' batter-seasons): SD ' + sd(s.batter.between).toFixed(2) + ' ft of the within-game ' + sd(s.batter.within).toFixed(2));
}

async function main() {
  const argv = process.argv.slice(2);
  const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  const dir = opt('cache', null);
  if (!dir) { console.error('usage: node tools/carrysplit.js --cache=V2 [--consts=c1|today|FILE.json] [--json=FILE]'); process.exit(2); }
  const B3 = loadCore();
  B3.tune.BALL.live = 1;
  const P = constsOf(opt('consts', 'c1'), B3);
  const { balls } = await readBalls(dir, B3, { years: [2024, 2025, 2026], extra: ['batter'] });
  for (const b of balls) { b.park = b.home; b.game = b.pk; }
  carryAll(balls, P);
  const short = balls.filter((b) => b.carry < b.fence - MARGIN), deep = balls.filter((b) => b.carry >= b.fence - MARGIN);
  console.log('constants: ' + KEYS.map((k) => k + ' ' + P[k]).join(', '));
  console.log('air balls ' + balls.length + ': carry 40+ ft short of the fence ' + short.length + ', deeper ' + deep.length + '\n');
  const res = { tool: 'carrysplit', built: new Date().toISOString().slice(0, 10), cache: cache.manifestHash(dir), consts: Object.fromEntries(KEYS.map((k) => [k, P[k]])),
    rule: { margin: MARGIN, bins: C.BIN, minBin: 8, batterMin: 20 }, sets: {}, bands: { la: [], carry: [] } };
  const pack = (s) => ({ balls: s.kept, games: s.ft.games, parks: s.ft.parks,
    ft: { park: r1(sd(s.ft.park)), game: r1(sd(s.ft.game)), ball: r1(sd(s.ft.ball)) }, rel: { park: r3(100 * sd(s.rel.park)), game: r3(100 * sd(s.rel.game)), ball: r3(100 * sd(s.rel.ball)) },
    parkSeason: { park: r1(sd(s.parkYear.park)), game: r1(sd(s.parkYear.game)), ball: r1(sd(s.parkYear.ball)) }, batter: { sd: r1(sd(s.batter.between)), of: r1(sd(s.batter.within)), groups: s.batter.groups } });
  const main1 = splitAll(short); report('the main set (carry 40+ ft short of the fence)', main1); res.sets.main = pack(main1);
  const all1 = splitAll(balls.slice()); report('\nevery air ball (info; the wall cuts the deep ones)', all1); res.sets.all = pack(all1);
  // By launch angle and by carry, on the main set: the parts in feet and as a share of carry (does the spread scale with carry?).
  console.log('\nby launch angle (main set): band  balls  mean carry  game ft / %  ball ft / %');
  for (let i = 0; i + 1 < LA_BANDS.length; i++) {
    const set = short.filter((b) => b.la >= LA_BANDS[i] && b.la < LA_BANDS[i + 1]);
    if (set.length < 2000) continue;
    const s = splitAll(set), mc = set.reduce((a, b) => a + b.carry, 0) / set.length;
    console.log('  ' + (LA_BANDS[i] + '-' + LA_BANDS[i + 1]).padEnd(6) + String(s.kept).padStart(7) + mc.toFixed(0).padStart(10) + (sd(s.ft.game).toFixed(1) + ' / ' + (100 * sd(s.rel.game)).toFixed(2)).padStart(14) + (sd(s.ft.ball).toFixed(1) + ' / ' + (100 * sd(s.rel.ball)).toFixed(2)).padStart(14));
    res.bands.la.push(Object.assign({ from: LA_BANDS[i], to: LA_BANDS[i + 1], carry: r1(mc) }, pack(s)));
  }
  console.log('by engine carry (main set): band  balls  game ft / %  ball ft / %');
  for (let i = 0; i + 1 < CARRY_BANDS.length; i++) {
    const set = short.filter((b) => b.carry >= CARRY_BANDS[i] && b.carry < CARRY_BANDS[i + 1]);
    if (set.length < 2000) continue;
    const s = splitAll(set);
    console.log('  ' + (CARRY_BANDS[i] + '-' + (CARRY_BANDS[i + 1] > 1e8 ? '' : CARRY_BANDS[i + 1])).padEnd(8) + String(s.kept).padStart(7) + (sd(s.ft.game).toFixed(1) + ' / ' + (100 * sd(s.rel.game)).toFixed(2)).padStart(14) + (sd(s.ft.ball).toFixed(1) + ' / ' + (100 * sd(s.rel.ball)).toFixed(2)).padStart(14));
    res.bands.carry.push(Object.assign({ from: CARRY_BANDS[i], to: CARRY_BANDS[i + 1] > 1e8 ? null : CARRY_BANDS[i + 1] }, pack(s)));
  }
  // The owner's side check's cell (100 mph, 28 degrees; here 98-102 mph x 26-30 degrees, every direction).
  const cell = balls.filter((b) => b.ev >= 98 && b.ev < 102 && b.la >= 26 && b.la < 30);
  const sdv = (xs) => { const m = xs.reduce((a, b) => a + b, 0) / xs.length; return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1)); };
  const strt = cell.filter((b) => Math.abs(b.sp) <= 10);
  res.sideCheck = { balls: cell.length, real: r1(sdv(cell.map((b) => b.dist))), engine: r1(sdv(cell.map((b) => b.carry))), resid: r1(sdv(cell.map((b) => b.e))),
    straight: { balls: strt.length, real: r1(sdv(strt.map((b) => b.dist))), engine: r1(sdv(strt.map((b) => b.carry))), resid: r1(sdv(strt.map((b) => b.e))) } };
  console.log('\nthe side check\'s cell (98-102 mph, 26-30 degrees; engine carry with no fence): ' + JSON.stringify(res.sideCheck));
  if (opt('json', null)) fs.writeFileSync(opt('json', null), JSON.stringify(res, null, 1) + '\n');
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { constsOf, carryAll, splitAll, MARGIN };
