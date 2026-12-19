// R2.4c1 step 4: every arm as coupling rows (tools/lib/audit/coupling/append.js's input), on the head c1 started from (1418ecd,
// checksum 709832db; R1-24). before / after = the head's and the arm's three-seed means (73-75); a single numeric lever gets
// from / to (table levers in their factor s), so append.js computes per_unit; pair and confirm arms are combos (POINT.*).
//   node coupling-rows.js [EXTRA_ARMS_JSON]  -> out/coupling-rows.json
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD, has, armSeed, mean } = require('./lib');
const HEAD = JSON.parse(fs.readFileSync(path.join(OUT, 'head.json'), 'utf8'));
const { SINGLES } = require('./sweep');
const LEVER_ID = { attack: 'SWING.attack', depthPull: 'SWING.depthPull.s', sprayLA: 'SWING.sprayLA', sprayTop: 'SWING.sprayTop', pullAt0: 'SWING.pullAt0',
  pathPull: 'SWING.pathPull', sprayAng: 'SWING.sprayAng', reach: 'TYPE.reach.s', depthLoss: 'SWING.depthLoss.s', depthLA: 'SWING.depthLA.s',
  launchCurve: 'SWING.launchCurve', launchCurveUnder: 'SWING.launchCurveUnder', launchSd: 'BAT.launchSd', liftFull: 'BALL.liftFull',
  infReact: 'POS.inf.react', infXfer: 'POS.inf.xfer', wallBack: 'BALL.wallBack', ofDeep: 'BALL.ofDeep+grassOn.s' };
const NEW_LEVERS = [
  ['SWING.depthPull.s', 'the depth link\'s spray table, factor s on its degrees (c1)', 'tune', 's'],
  ['SWING.sprayTop', 'sprayTop (topped balls pulled)', 'tune', 'deg/deg'], ['SWING.pullAt0', 'pullAt0 (a perfectly timed swing\'s spray)', 'tune', 'deg'],
  ['SWING.sprayAng', 'sprayAng (spray by launch angle)', 'tune', 'deg/deg'], ['TYPE.reach.s', 'TYPE reach, all types: 1 + s (r - 1) (c1)', 'tune', 's'],
  ['SWING.depthLoss.s', 'depthLoss mul and depthDeep: 1 + s (m - 1) (c1)', 'tune', 's'], ['SWING.depthLA.s', 'depthLA degrees x s (c1)', 'tune', 's'],
  ['SWING.launchCurve', 'launchCurve (the over-the-ball side)', 'tune', '1/deg2'], ['BAT.launchSd', 'BAT.launchSd (launch noise)', 'tune', 'deg'],
  ['BALL.liftFull', 'BALL.liftFull (full backspin lift angle)', 'tune', 'deg'], ['POS.inf.react', 'the four infielders\' first step x f (c1)', 'tune', 'x'],
  ['POS.inf.xfer', 'the four infielders\' catch-to-throw x f (c1)', 'tune', 'x'], ['BALL.wallBack', 'BALL.wallBack (speed kept off the wall)', 'tune', 'share'],
  ['BALL.ofDeep+grassOn.s', 'ofDeep 15 s with grassOn 0.72 + s 0.28, capped at 1 (c1)', 'tune', 's'],
  ['POINT.c1pair', 'c1\'s pair arms (two levers at their bounds)', 'combo', ''], ['POINT.c1confirm', 'c1\'s confirm arm (the solve\'s point)', 'combo', '']];
// numbers: existing ids where the definition is the same; new ids for 2.1's measures (definitions: fork.md section 2)
const NUM_ID = { runs: 'runs', hr: 'hr', k_pct: 'k_pct', bb_pct: 'bb_pct', doubles: 'doubles', triples: 'triples', gidp: 'gidp', opp_fb_hr: 'opp_fb_hr',
  lg_soft_gb: 'ledger.group.softGB.conv', lg_hard_gb: 'ledger.group.hardGB.conv' };
const NEW_NUM = { gb_pull: 'grounders pulled, % of fair balls (fielded angle)', gb_ctr: 'grounders to center, % of fair balls (fielded angle)',
  gb_opp: 'grounders to the opposite field, % of fair balls (fielded angle)', gb_ev_95_105: 'grounders 95-105 mph, % of fair balls',
  ifh_level: 'infield hits % of balls in play at Speed 50 (speed.js)', ifh_slope: 'infield hits: points a ft/s, Speed 30 to 70 (speed.js)',
  hr_la_lt20: 'HR a team-game, LA < 20', hr_la_20_25: 'HR a team-game, LA 20-25', hr_la_25_30: 'HR a team-game, LA 25-30', hr_la_30_35: 'HR a team-game, LA 30-35',
  hr_la_35p: 'HR a team-game, LA 35+', hardfb_pull: '95+ fly balls pulled, % (spray)', weakfb_hit_c1: 'low tercile weak fly balls hit rate (cut fixed at the head\'s)',
  bloop_hit_c1: 'low tercile bloops hit rate (cut fixed at the head\'s)', 'ledger.group.liners.conv': 'ledger: liners\' conversion part (runs a team-game)',
  'ledger.group.hardFB.conv': 'ledger: 95+ fly balls\' conversion part (runs a team-game)' };
const idOf = (m) => NUM_ID[m] || (m === 'weakfb_hit' ? 'weakfb_hit_c1' : m === 'bloop_hit' ? 'bloop_hit_c1' : m === 'lg_liners' ? 'ledger.group.liners.conv' : m === 'lg_hard_fb' ? 'ledger.group.hardFB.conv' : m);
const SEEDS = [73, 74, 75], cut = HEAD.cut;
const rows = [];
function addArm(arm, lever, from, to, point, seeds) {
  seeds = seeds || SEEDS;
  if (!seeds.every((s) => has(arm, s, 'season'))) return;
  const ms = seeds.map((s) => armSeed(arm, s, cut)), hs = seeds.map((s) => armSeed('head', s, cut));
  for (const m of TARGETS.concat(HELD)) {
    const a = ms.map((x) => x[m]), b = hs.map((x) => x[m]);
    if (!a.every(Number.isFinite) || !b.every(Number.isFinite)) continue;
    const before = +mean(b).toFixed(5), after = +mean(a).toFixed(5), delta = +(after - before).toFixed(5);
    const r = { lever, number: idOf(m), before, after, delta, seeds: seeds[0] + '-' + seeds[seeds.length - 1], source: 'tools/lib/audit/r24c1/out/arms/' + arm + '/' };
    if (point) { r.point = point; r.step = arm; } else { r.from = from; r.to = to; }
    rows.push(r);
  }
}
for (const [lv, lo, hi, v0] of SINGLES) for (const v of [lo, hi]) addArm(lv + '@' + v, LEVER_ID[lv], v0, v, null);
const extra = process.argv[2] ? JSON.parse(fs.readFileSync(process.argv[2], 'utf8')) : [];
for (const e of extra) addArm(e.arm, e.lever, null, null, e.point, e.seeds);
const C = JSON.parse(fs.readFileSync(path.join(__dirname, "../coupling/coupling.json"), "utf8")); // ids already in the map are not re-added (a re-run with --replace)
const out = {
  sweep: { id: 'c1', report: '394', head: '1418ecd', checksum: '709832db', seeds: '73-75', base: 'the head (1418ecd) on the same seeds', source: 'tools/lib/audit/r24c1/out/' },
  new_numbers: Object.entries(NEW_NUM).filter(([id]) => !C.gated_numbers[id]).map(([id, label]) => ({ id, label, unit: '', gate: 'c1 target (phase2-r24.md 2.1, 2.2a)', source: 'state 394' })),
  new_levers: NEW_LEVERS.filter(([id]) => !C.levers[id]).map(([id, label, kind, unit]) => ({ id, label, kind, unit, owner_choice: false })),
  rows
};
fs.writeFileSync(path.join(OUT, 'coupling-rows.json'), JSON.stringify(out, null, 1) + '\n');
console.log('rows', rows.length);
