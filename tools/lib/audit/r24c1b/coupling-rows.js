// R2.4c1b: every arm as coupling rows (tools/lib/audit/coupling/append.js's input; fork.md 9 step 6), on the head c1b started from
// (b92debc, checksum 709832db). before / after = the arm's base and the arm, three-seed means on 73-75 (and 91-93 for the arms read
// there); a single key gets from / to; prototypes, templates and combinations are POINT rows with the arm as the step.
//   node coupling-rows.js   -> out/coupling-rows.json
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const PA = require('./partA');
const C = JSON.parse(fs.readFileSync(path.join(__dirname, '../coupling/coupling.json'), 'utf8'));
const NUMS = { runs: 'runs', hr: 'hr', k_pct: 'k_pct', bb_pct: 'bb_pct', doubles: 'doubles', triples: 'triples', gidp: 'gidp', earned_share: 'earned_share',
  gb_pull: 'gb_pull', gb_ctr: 'gb_ctr', gb_opp: 'gb_opp', gb_ev_95_105: 'gb_ev_95_105', ifh_level: 'ifh_level', lg_liners: 'ledger.group.liners.conv', lg_hard_fb: 'ledger.group.hardFB.conv',
  ev_95_105: 'ev_95_105', ev_110p: 'ev_110p', babip_ld: 'babip_ld_band', hard_pct: 'hard_hit_pct' };
const NEW_NUM = { ev_95_105: 'balls in play at 95-105 mph, % of balls in play (c1b)', ev_110p: 'balls in play at 110+ mph, % of balls in play (c1b)',
  babip_ld_band: 'liners\' BABIP, the LA band 10-25 (c1 measure.js babip_ld)', hard_hit_pct: 'hard-hit %, 95+ mph, of balls in play (c1b)' };
const LEVER = { batSd: ['SWING.batSd', 'mph'], collision: ['SWING.collision', ''], offLoss: ['SWING.offLoss', ''], offPow: ['SWING.offPow', ''], timeLoss: ['SWING.timeLoss', ''],
  evSd: ['SWING.evSd', 'mph'], batCap: ['SWING.batCap', 'SD'], barLoss: ['SWING.bar.loss', ''], barPow: ['SWING.bar.pow', ''], locLoss: ['SWING.locLoss', '/ft'], soft: ['PIT.soft', ''],
  ofReact: ['POS.OF.react.f', 'x'], route: ['FLD.route', 'share'], catchAt: ['BALL.catchAt', 's'], catchSd: ['BALL.catchSd', 's'], ofDeep: ['BALL.ofDeep+grassOn.s', 's'] };
const POINTS = { pA: ['PROTO.c1b.contract', 'c1b part A: mean-preserving contraction of exit speed by LA group (k)'], pAcap: ['PROTO.c1b.cap', 'c1b part A: top-only cap, EV above c halved'],
  pB: ['PROTO.c1b.gbmap', 'c1b part B: grounders\' pull shift by exit speed (knots 60/85/110)'], tC: ['PROTO.c1b.linerTemplate', 'c1b part C: liner-only outfield templates'],
  combo: ['POINT.c1b.combo', 'c1b combinations (a key or template on A\'s arm; the read arm; the joint arm)'] };
const rows = [];
function add(arm, base, seeds, lever, from, to) {
  if (!seeds.every((s) => X.has(arm, s) && X.has(base, s))) return;
  const a = X.armMean(arm, seeds).mean, b = X.armMean(base, seeds).mean;
  for (const m in NUMS) {
    if (!X.fin(a[m]) || !X.fin(b[m])) continue;
    const before = +b[m].toFixed(5), after = +a[m].toFixed(5), r = { lever, number: NUMS[m], before, after, delta: +(after - before).toFixed(5), seeds: seeds[0] + '-' + seeds[2], source: 'tools/lib/audit/r24c1b/out/arms/' + X.safe(arm) + '/' };
    if (from !== null) { r.from = from; r.to = to; if (base !== 'head') r.point = 'on ' + base; } else { r.point = base === 'head' ? 'from the head' : 'on ' + base; r.step = arm; }
    rows.push(r);
  }
}
const S = [73, 74, 75], F = [91, 92, 93];
for (const [k, hv, lo, hi] of PA.KEYS) for (const v of [lo, hi]) if (v !== null) add(k + '@' + v, 'head', S, LEVER[k][0], hv, v);
const dir = path.join(X.OUT, 'arms');
for (const a of fs.readdirSync(dir)) {
  if (a === 'head' || /^(batSd|collision|offLoss|offPow|timeLoss|evSd|batCap|barLoss|barPow|locLoss|soft)@[0-9.]+$/.test(a)) continue;
  const parts = a.split('+');
  const m = parts.length === 1 ? parts[0].match(/^(ofReact|route|catchAt|catchSd|ofDeep)@([0-9.]+)$/) : null;
  if (m) { const hv = { ofReact: 1, route: 0.915, catchAt: 0.045, catchSd: 0.09, ofDeep: 1 }[m[1]]; add(a, 'head', S, LEVER[m[1]][0], hv, +m[2]); continue; }
  const m2 = parts.length === 2 && parts[0] === 'pAcap@102.5' ? parts[1].match(/^(ofReact|route|catchAt|catchSd|ofDeep)@([0-9.]+)$/) : null;
  if (m2) { const hv = { ofReact: 1, route: 0.915, catchAt: 0.045, catchSd: 0.09, ofDeep: 1 }[m2[1]]; add(a, 'pAcap@102.5', S, LEVER[m2[1]][0], hv, +m2[2]); continue; }
  const kind = parts.length === 1 ? parts[0].split('@')[0] : parts[parts.length - 1].startsWith('pB@') ? 'pB' : parts[parts.length - 1].startsWith('tC_') ? 'tC' : 'combo';
  const lever = (POINTS[kind] || POINTS.combo)[0], base = parts.length === 1 || kind === 'combo' && !a.startsWith('pAcap@102.5+') ? 'head' : 'pAcap@102.5';
  add(a, base, S, lever, null, null);
  if (F.every((s) => X.has(a, s) && X.has(base, s))) add(a, base, F, lever, null, null);
}
const out = {
  sweep: { id: 'c1b', report: '398', head: 'b92debc', checksum: '709832db', seeds: '73-75 (91-93 for the batches)', base: 'the head (b92debc) on the same seeds, or A\'s arm pAcap@102.5 where named', source: 'tools/lib/audit/r24c1b/out/' },
  new_numbers: Object.entries(NEW_NUM).filter(([id]) => !C.gated_numbers[id]).map(([id, label]) => ({ id, label, unit: '', gate: 'c1b target or read (phase2-r24.md 2.3, 2.3a)', source: 'state 398' })),
  new_levers: Object.values(LEVER).filter(([id]) => !C.levers[id]).map(([id, unit]) => ({ id, label: id + ' (c1b sweep)', kind: 'tune', unit, owner_choice: false }))
    .concat(Object.values(POINTS).filter(([id]) => !C.levers[id]).map(([id, label]) => ({ id, label, kind: id.startsWith('PROTO') ? 'emulated' : 'combo', unit: '', owner_choice: false }))),
  rows
};
fs.writeFileSync(path.join(X.OUT, 'coupling-rows.json'), JSON.stringify(out, null, 1) + '\n');
console.log('rows', rows.length, 'new numbers', out.new_numbers.length, 'new levers', out.new_levers.length);
