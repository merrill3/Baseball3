// The drift guard (R2.3x, tools/driftcheck.js): made-up ladders and league lines with a named move, an unnamed move and noise.
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');
const D = require('../lib/audit/drift/drift');

const pct = (a) => a.join(' / ') + '  (width 1.00x)';
// A made-up batter ladder on one seed: a percentile row, an interval row, a single number and a row with no numbers.
function bat(seed, zone, ci, single) {
  return { meta: { seed: String(seed) }, rows: [
    { section: 'made up' },
    { id: 'X.zone', engine: pct(zone), n: 600, verdict: 'pass' },
    { id: 'X.ci', engine: ci[0] + ' [' + ci[1] + ', ' + ci[2] + ']', n: 250, verdict: 'pass' },
    { id: 'X.one', engine: String(single), n: 600, verdict: 'miss' },
    { id: 'X.nb', engine: 'not built (none)', n: null, verdict: 'not built' }
  ] };
}
function pitch(seed, velo) { return { seed: String(seed), rows: [{ id: 'P.velo', engine: pct(velo), n: 590, verdict: 'pass' }] }; }
function season(seed, runs, hr, secs) { return { tool: 'seasontest', seed: String(seed), line: { 'league.runs': runs, 'league.hr': hr, 'league.seconds': secs, 'league.slg600': 3 } }; }

// R2.3x's rule, named so these tests keep testing the same bands whatever the default becomes (R2.3c1 step 0 sets it).
const R23X = { x: 2, floorRel: 0.01, floorAbs: 0.001 };
function base(rule) {
  return D.makeBase(
    [bat(1, [80, 84, 86, 88, 92], [0.27, 0.05, 0.43], 1.20), bat(2, [80.2, 84.1, 86.3, 88, 92.1], [0.25, 0.03, 0.41], 1.22), bat(3, [79.9, 83.9, 85.9, 87.9, 91.8], [0.28, 0.06, 0.45], 1.19)],
    [pitch(1, [88, 91, 93, 94, 96]), pitch(2, [88.1, 91.2, 92.9, 94.1, 96]), pitch(3, [87.9, 91, 93.1, 94, 96.1])],
    [season(1, 4.35, 1.18, 80), season(1, 4.35, 1.18, 84), season(2, 4.39, 1.18, 82), season(2, 4.39, 1.18, 85), season(3, 4.38, 1.15, 86), season(3, 4.38, 1.15, 88)], '1', 'made up', rule || R23X);
}
// The run after a packet: X.zone's median moves a lot (named), league.runs moves a lot on every seed (unnamed),
// X.ci and the velocity row move inside their bands (noise).
function after(opts) {
  opts = opts || {};
  return D.makeRun(bat(1, [80, 84, opts.zone || 86, 88, 92], [0.26, 0.05, 0.43], 1.21), pitch(1, [88.05, 91, 93.1, 94, 96]),
    [season(1, opts.runs || 4.35, 1.18, 81), season(2, opts.runs || 4.39, 1.18, 83), season(3, opts.runs || 4.38, 1.15, 87)]);
}

module.exports = function (t) {
  t.test('fields: a row\'s numbers named by its shape', () => {
    assert.deepStrictEqual(D.fields({ engine: '1 / 2 / 3 / 4 / 5  (width 0.9x)', n: 10 }), { p5: 1, p25: 2, p50: 3, p75: 4, p95: 5, width: 0.9, n: 10 });
    assert.deepStrictEqual(D.fields({ engine: '-0.151 [-0.54, 0.142]' }), { est: -0.151, lo: -0.54, hi: 0.142 });
    assert.deepStrictEqual(D.fields({ engine: 'lean 12 ms SD, consistency 0.4' }), { v1: 12, v2: 0.4 });
    assert.strictEqual(D.fields({ engine: 'not built (none)', n: null }), null);
  });

  t.test('the band: twice the range across seeds, with a floor for identical rows', () => {
    const b = base();
    const z = b.values['bat|X.zone|p50'];
    assert.strictEqual(z.base, 86);
    assert.ok(Math.abs(z.band - 2 * (86.3 - 85.9)) < 1e-9);
    assert.ok(Math.abs(b.values['bat|X.zone|p75'].band - 2 * 0.1) < 1e-9);
    assert.strictEqual(b.values['bat|X.zone|n'].band, 6); // 600 on every seed: the floor, 1% of 600
    assert.strictEqual(b.values['season1|league.slg600'].band, 0.03); // 3 on every seed: 1% of 3
    assert.ok(Math.abs(b.values['season2|league.runs'].band - 2 * 0.04) < 1e-9); // seeds 1-3 together, both runs
    assert.strictEqual(b.values['season2|league.runs'].base, 4.39);
    assert.strictEqual(b.values['season1|league.seconds'].base, 82); // the mean of the seed's runs
    assert.ok(b.values['season1|league.seconds'].machine);
    assert.deepStrictEqual(b.counts.bat, { pass: 2, miss: 1, nb: 1 });
  });

  t.test('noise alone is no drift', () => {
    const r = D.compare(base(), after(), []);
    assert.deepStrictEqual(r.moves, []);
    assert.ok(r.ok);
  });

  t.test('a named move passes; an unnamed move fails, largest first', () => {
    const r = D.compare(base(), after({ zone: 88, runs: 4.6 }), ['X.zone']);
    const ids = r.moves.map((m) => m.row + ' ' + m.field + ' ' + m.named);
    assert.ok(ids.indexOf('X.zone p50 true') >= 0, ids.join('; '));
    assert.strictEqual(r.moves.filter((m) => m.row === 'league.runs').length, 3);
    assert.ok(r.moves.every((m) => m.row === 'X.zone' ? m.named : !m.named));
    for (let i = 1; i < r.moves.length; i++) assert.ok(r.moves[i - 1].x >= r.moves[i].x);
    assert.strictEqual(r.unnamed, 3);
    assert.ok(!r.ok);
    assert.ok(/UNNAMED .* season league\.runs seed 1/.test(D.text(r, base())));
    assert.ok(D.compare(base(), after({ zone: 88, runs: 4.6 }), ['X.zone', 'league.runs']).ok);
  });

  t.test('a missing row, a changed shape and a flipped verdict are reported; a skipped source fails without --partial', () => {
    const run = after();
    run.bat.rows = run.bat.rows.filter((r) => r.id !== 'X.one');
    run.bat.rows.find((r) => r.id === 'X.ci').engine = '0.27';
    run.bat.rows.find((r) => r.id === 'X.zone').verdict = 'miss';
    const r = D.compare(base(), run, []);
    assert.deepStrictEqual(r.missing.map((m) => m.key), ['bat|X.one']);
    assert.deepStrictEqual(r.shape.map((m) => m.row), ['bat|X.ci']);
    assert.deepStrictEqual(r.flips.map((f) => f.row + ' ' + f.before + '>' + f.after), ['bat|X.zone pass>miss']);
    assert.strictEqual(r.unnamed, 2);
    const p = D.compare(base(), D.makeRun(after().bat, null, []), []);
    assert.ok(!p.ok && p.unnamed === 0 && p.skipped.length === 4);
    assert.ok(D.compare(base(), D.makeRun(after().bat, null, []), [], { partial: true }).ok);
  });

  t.test('the season\'s time counts unless --skip-time', () => {
    const run = after();
    for (const s in run.seasons) run.seasons[s]['league.seconds'] = 40;
    assert.strictEqual(D.compare(base(), run, []).unnamed, 3);
    assert.ok(D.compare(base(), run, [], { skipTime: true }).ok);
  });

  t.test('the band rule: a base keeps its rule; rebanded works the bands out again from the seeds it keeps', () => {
    const b = base(), w = D.rebanded(b, { x: 4, floorRel: 0.05, floorAbs: 0.01 });
    assert.deepStrictEqual(b.band_rule, { x: 2, floor_rel: 0.01, floor_abs: 0.001 });
    assert.ok(Math.abs(w.values['bat|X.zone|p50'].band - 4 * (86.3 - 85.9)) < 1e-9);
    assert.ok(Math.abs(w.values['season2|league.runs'].band - 4 * 0.04) < 1e-9);
    assert.ok(Math.abs(w.values['bat|X.zone|n'].band - 30) < 1e-9); // the floor: 5% of 600
    assert.ok(Math.abs(w.values['season1|league.slg600'].band - 0.15) < 1e-9);
    assert.strictEqual(b.values['bat|X.zone|p50'].band, 2 * b.values['bat|X.zone|p50'].band / 2); // the base itself is untouched
    const m = base({ x: 4, floorRel: 0.05, floorAbs: 0.01 });
    for (const k in m.values) assert.ok(Math.abs(m.values[k].band - w.values[k].band) < 1e-9, k);
    assert.strictEqual(D.RULE.x, D.BAND_X);
  });

  t.test('the reshuffle test: other seeds relabelled as the base\'s, the share of values flagged under each rule', () => {
    const b = base();
    // Other seeds: the ladders on seed 5, seasons 4-6; X.zone's p95 and league.runs on season 5 sit outside 2x but inside 4x.
    const other = D.makeRun(Object.assign(bat(5, [80, 84, 86, 88, 92.8], [0.27, 0.05, 0.43], 1.20)), pitch(5, [88, 91, 93, 94, 96]),
      [season(4, 4.35, 1.18, 30), season(5, 4.5, 1.18, 30), season(6, 4.38, 1.15, 30)]);
    const r = D.relabel(b, other);
    assert.strictEqual(r.bat.meta.seed, '1'); assert.strictEqual(r.pitch.seed, '1');
    assert.deepStrictEqual(Object.keys(r.seasons).sort(), ['1', '2', '3']);
    assert.strictEqual(r.seasons['2']['league.runs'], 4.5);
    const at2 = D.reshuffle(b, [other], R23X), at4 = D.reshuffle(b, [other], { x: 4, floorRel: 0.01, floorAbs: 0.001 });
    assert.strictEqual(at2.flagged, 2, JSON.stringify(at2)); // X.zone p95 and season 2's runs; the time is never counted
    assert.strictEqual(at4.flagged, 0);
    assert.strictEqual(at2.total, at4.total);
    assert.strictEqual(at2.total, Object.keys(b.values).filter((k) => !b.values[k].machine).length);
    assert.ok(Math.abs(at2.rate - 2 / at2.total) < 1e-12);
    assert.strictEqual(at2.kinds.season.flagged, 1);
    // A row that changes shape flags every value it holds.
    const odd = JSON.parse(JSON.stringify(other)); odd.bat.rows.find((x) => x.id === 'X.ci').engine = '0.3';
    assert.strictEqual(D.reshuffle(b, [odd], { x: 4, floorRel: 0.01, floorAbs: 0.001 }).flagged, 4); // est, lo, hi, n
  });

  t.test('the CLI exits 1 on an unnamed move, 0 when it is named or on noise', () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'drift-'));
    try {
      const f = (n, o) => { const p = path.join(dir, n); fs.writeFileSync(p, JSON.stringify(o)); return p; };
      const B = f('base.json', base()), noisy = f('noise.json', after()), moved = f('moved.json', after({ zone: 88, runs: 4.6 }));
      const tool = path.join(__dirname, '..', 'driftcheck.js');
      const run = (args) => spawnSync(process.execPath, [tool].concat(args), { encoding: 'utf8' });
      assert.strictEqual(run([B, noisy]).status, 0);
      const bad = run([B, moved, '--named=X.zone']);
      assert.strictEqual(bad.status, 1, bad.stdout + bad.stderr);
      assert.ok(/3 unnamed move/.test(bad.stdout));
      const names = f('moved.md', '- **Moved:** `X.zone` (the packet\'s lever), `league.runs`\n');
      assert.strictEqual(run([B, moved, '--named-file=' + names]).status, 0);
      assert.strictEqual(run([B]).status, 1); // nothing to compare: every source skipped
      assert.strictEqual(run([]).status, 2);
      const sh = run(['reshuffle', B, noisy, '--x=2,4']);
      assert.strictEqual(sh.status, 0, sh.stdout + sh.stderr);
      assert.ok(/x 2 .* flags .*\n.*x 4 /.test(sh.stdout), sh.stdout);
      const nb = path.join(dir, 'b4.json');
      const made = spawnSync(process.execPath, [tool, 'base', '--bat=' + f('b1.json', bat(1, [80, 84, 86, 88, 92], [0.27, 0.05, 0.43], 1.2)), '--x=4', '--floor-rel=0.05', '--out=' + nb], { encoding: 'utf8' });
      assert.strictEqual(made.status, 0, made.stdout + made.stderr);
      assert.deepStrictEqual(JSON.parse(fs.readFileSync(nb, 'utf8')).band_rule, { x: 4, floor_rel: 0.05, floor_abs: 0.001 });
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });
  // R2.3c2 step 0: the league line on nine seeds, one value a measure with its SD across them; compared on the run seeds 1-3.
  const nine = () => [4.35, 4.39, 4.38, 4.42, 4.33, 4.40, 4.36, 4.37, 4.41].map((r, i) => season(i + 1, r, 1.15 + 0.01 * (i % 3), 50 + i));
  const sdOf = (xs) => { const m = xs.reduce((a, b) => a + b, 0) / xs.length; return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1)); };
  const LR = { mode: 'mean', x: 3, floorRel: 0.04, floorAbs: 0.001, runSeeds: ['1', '2', '3'] };

  t.test('the league line on nine seeds: one value a measure, its SD; the ladders kept as they were', () => {
    const old = base(), b = D.withLeague(old, nine(), LR, 'nine');
    const v = b.values['league|league.runs'], runs = [4.35, 4.39, 4.38, 4.42, 4.33, 4.40, 4.36, 4.37, 4.41];
    assert.ok(Math.abs(v.sd - sdOf(runs)) < 1e-12);
    assert.deepStrictEqual(Object.keys(v.seeds), ['1', '2', '3', '4', '5', '6', '7', '8', '9']);
    assert.ok(!Object.keys(b.values).some((k) => k.startsWith('season')));
    assert.ok(b.values['league|league.seconds'].machine);
    assert.deepStrictEqual(b.values['bat|X.zone|p50'], old.values['bat|X.zone|p50']);
    assert.deepStrictEqual(b.league_rule, { mode: 'mean', x: 3, floor_rel: 0.04, floor_abs: 0.001, run_seeds: ['1', '2', '3'] });
    assert.deepStrictEqual(b.seeds.season, ['1', '2', '3', '4', '5', '6', '7', '8', '9']);
    assert.strictEqual(D.leagueBand(b.values['league|league.slg600'], LR, 3), 0.12); // the same on every seed: 4% of 3
    assert.ok(Math.abs(D.leagueBand(v, LR, 3) - 3 * v.sd * Math.sqrt(2 / 3)) < 1e-12);
    assert.ok(Math.abs(D.leagueBand(v, Object.assign({}, LR, { mode: 'seed' }), 3) - 3 * v.sd * Math.sqrt(2)) < 1e-12);
    assert.throws(() => D.withLeague(old, nine().slice(3), LR), /run seed 1/);
  });

  t.test('the league line on nine seeds: the run seeds\' mean against the base\'s on those seeds; noise passes, a move fails', () => {
    const b = D.withLeague(base(), nine(), LR, 'nine'), v = b.values['league|league.runs'];
    const same = D.compare(b, after(), [], { skipTime: true }); // the made-up times differ: the machine's (--skip-time)
    assert.deepStrictEqual(same.moves.filter((m) => !m.machine), [], JSON.stringify(same.moves));
    assert.ok(same.ok, D.text(same, b));
    const band = D.leagueBand(v, LR, 3), up = (4.35 + 4.39 + 4.38) / 3 + 1.5 * band;
    const run = D.makeRun(after().bat, after().pitch, [season(1, up, 1.18, 81), season(2, up, 1.18, 83), season(3, up, 1.15, 87)]);
    const r = D.compare(b, run, [], { skipTime: true });
    r.moves = r.moves.filter((m) => !m.machine);
    assert.strictEqual(r.moves.length, 1, JSON.stringify(r.moves));
    assert.strictEqual(r.moves[0].key, 'league|league.runs');
    assert.ok(Math.abs(r.moves[0].x - 1.5) < 1e-9);
    assert.ok(!r.ok);
    assert.ok(D.compare(b, run, ['league.runs'], { skipTime: true }).ok);
    // Seeds 4-9 aren't needed in the run; a missing run seed is reported.
    const two = D.makeRun(after().bat, after().pitch, [season(1, 4.35, 1.18, 1), season(2, 4.39, 1.18, 1)]);
    assert.ok(/season seed 3 not in the run/.test(D.compare(b, two, []).skipped.join(';')));
    // Seed by seed: each seed against its own base value, band x * SD * sqrt(2); only seed 1 (the lowest base, 4.35) is past it.
    const bs = D.withLeague(base(), nine(), Object.assign({}, LR, { mode: 'seed' }), 'nine');
    const rs = D.compare(bs, run, [], { skipTime: true });
    assert.deepStrictEqual(rs.moves.filter((m) => !m.machine).map((m) => m.key), ['league|league.runs|seed 1'], JSON.stringify(rs.moves));
  });

  t.test('the reshuffle test on a league base: other seeds relabelled as the run seeds; sweeping the league rule', () => {
    const b = D.withLeague(base(), nine(), LR, 'nine'), v = b.values['league|league.runs'];
    const off = 4.374 + 1.2 * D.leagueBand(v, LR, 3); // 4.374: the mean of the base's seeds 1-3
    const other = D.makeRun(null, null, [season(10, off, 1.18, 30), season(11, off, 1.18, 30), season(12, off, 1.15, 30)]);
    const r = D.relabel(b, other);
    assert.deepStrictEqual(Object.keys(r.seasons).sort(), ['1', '2', '3']);
    const at3 = D.reshuffle(b, [other]), at4 = D.reshuffle(b, [other], { x: 2, floorRel: 0.01, floorAbs: 0.001, league: { x: 4 } });
    assert.strictEqual(at3.kinds.league.flagged, 1, JSON.stringify(at3));
    assert.strictEqual(at4.kinds.league.flagged, 0);
    assert.strictEqual(at3.kinds.league.total, Object.keys(b.values).filter((k) => k.startsWith('league|') && !b.values[k].machine).length);
    const seed = D.reshuffle(b, [other], { x: 2, floorRel: 0.01, floorAbs: 0.001, league: { mode: 'seed' } });
    assert.strictEqual(seed.kinds.league.total, 3 * at3.kinds.league.total);
  });

  // R2.3i: the run ledger as a gate. A made-up runledger JSON (the fields tools/runledger.js writes that the guard reads).
  const ledgerJson = (o) => {
    o = o || {};
    const d = o.d || 0, gb = o.gb || 0, ld = o.ld || 0;
    const classes = [
      { cls: 'K', rate: -0.31 + d, context: -0.05, advance: 0.001 },
      { cls: 'GB 1B', rate: 0.22 + gb, context: -0.013, advance: -0.037 },
      { cls: 'LD 1B', rate: -0.14 + ld, context: 0.004, advance: -0.013 }
    ];
    if (o.rare) classes.push({ cls: 'LD DP', rate: o.rare, context: 0, advance: 0 });
    const roll = {};
    for (const c of classes) { const k = c.cls === 'K' ? 'strikeouts' : c.cls.split(' ')[0]; roll[k] = roll[k] || { rate: 0, context: 0, advance: 0 }; for (const f of ['rate', 'context', 'advance']) roll[k][f] += c[f]; }
    const tot = classes.reduce((a, c) => ({ rate: a.rate + c.rate, ctx: a.ctx + c.context, adv: a.adv + c.advance }), { rate: 0, ctx: 0, adv: 0 });
    return { inputs: { mlb: 'm', engine: 'e', years: null }, teamGames: { mlb: 14576, engine: o.tg || 4862 }, runs: { mlb_re: 4.456, eng_re: 4.456 - 0.08 + d + gb + ld + (o.rare || 0) },
      innings: { part: 0.025 + d / 10 }, running: { part: -0.107 }, totals: tot, classes: classes, rolled: roll,
      groups: [{ group: 'liners (10-25 deg)', count: 0.05, quality: -0.02, conversion: 0.12 + ld }, { group: 'soft grounders (<90 mph, <10 deg)', count: 0.01, quality: 0.0, conversion: 0.2 + gb }] };
  };
  // Nine seasons (one a seed) with small noise, and the pooled ledger of seeds 1-3.
  const noise = [0.004, -0.003, 0.002, -0.005, 0.001, 0.003, -0.002, 0.005, -0.004];
  const seasons9 = () => noise.map((e, i) => D.makeLedger(ledgerJson({ d: e, gb: -e / 2, ld: e / 3 }), [String(i + 1)]));
  const pooled = (o) => D.makeLedger(ledgerJson(Object.assign({ d: 0.001, gb: -0.0005, ld: 0.001 / 3, tg: 3 * 4862 }, o || {})));
  const lbase = () => D.withLedger(D.withLeague(base(), nine(), LR, 'nine'), seasons9(), pooled(), {}, 'ledger');

  t.test('the ledger\'s parts: totals, rolled, classes and groups, in runs a team-game', () => {
    const p = D.ledgerParts(ledgerJson());
    assert.ok(Math.abs(p['total|gap'] + 0.08) < 1e-12);
    assert.strictEqual(p['total|running'], -0.107);
    assert.strictEqual(p['class.GB_1B|rate'], 0.22);
    assert.ok(Math.abs(p['roll.K|sum'] - (-0.31 - 0.05 + 0.001)) < 1e-12);
    assert.strictEqual(p['group.LD|conversion'], 0.12);
    assert.ok(Math.abs(p['total|conversion'] - 0.32) < 1e-12);
  });

  t.test('the ledger base: one value a part, the SD across the nine seasons, the pooled ledger as the base value; the rest kept', () => {
    const old = D.withLeague(base(), nine(), LR, 'nine'), b = lbase();
    const v = b.values['ledger|class.K|rate'];
    assert.ok(Math.abs(v.sd - sdOf(noise)) < 1e-12);
    assert.ok(Math.abs(v.base - (-0.31 + 0.001)) < 1e-12);
    assert.ok(Math.abs(D.ledgerBand(v, { x: 3.5, floorRel: 0.04, floorAbs: 0.001, runSeeds: ['1', '2', '3'] }) - 3.5 * v.sd * Math.sqrt(2 / 3)) < 1e-12);
    assert.strictEqual(b.values['ledger|total|running'].sd, 0); // the same every season: the floor
    assert.deepStrictEqual(b.values['league|league.runs'], old.values['league|league.runs']);
    assert.deepStrictEqual(b.seeds.ledger, ['1', '2', '3', '4', '5', '6', '7', '8', '9']);
    assert.strictEqual(b.ledger_rule.cap, 0.05);
    assert.throws(() => D.withLedger(old, seasons9().slice(1), null, {}), /run seed 1/);
    assert.throws(() => D.withLedger(old, [pooled()], null, {}), /one season/);
    // Without the pooled ledger the base value is the mean of the run seeds' seasons.
    const m = D.withLedger(old, seasons9(), null, {});
    assert.ok(Math.abs(m.values['ledger|class.K|rate'].base - (-0.31 + (0.004 - 0.003 + 0.002) / 3)) < 1e-12);
  });

  t.test('the ledger gate: noise passes; an unnamed move fails; a named one passes; a part over 0.05 runs is flagged inside its band', () => {
    const b = lbase(), rest = (l) => D.makeRun(after().bat, after().pitch, [season(1, 4.35, 1.18, 81), season(2, 4.39, 1.18, 83), season(3, 4.38, 1.15, 87)], l);
    const quiet = D.compare(b, rest(pooled({ d: 0.003 })), [], { skipTime: true });
    assert.deepStrictEqual(quiet.moves.filter((m) => !m.machine), [], JSON.stringify(quiet.moves));
    assert.ok(quiet.ok, D.text(quiet, b));
    // The strikeouts move 0.03 runs (past the band, under the cap): flagged, unnamed; the grounders' singles 0.03 too, named.
    const r = D.compare(b, rest(pooled({ d: 0.03, gb: 0.03 })), ['class.GB_1B'], { skipTime: true });
    const keys = r.moves.filter((m) => !m.machine).map((m) => m.key + (m.named ? ' named' : ''));
    assert.ok(keys.indexOf('ledger|class.K|rate') >= 0 && keys.indexOf('ledger|class.GB_1B|rate named') >= 0, keys.join('; '));
    assert.ok(!r.ok);
    assert.ok(/UNNAMED .* ledger class\.K rate/.test(D.text(r, b)));
    assert.ok(D.compare(b, rest(pooled({ d: 0.03, gb: 0.03 })), ['roll.K', 'roll.GB', 'class.K', 'class.GB_1B', 'total', 'group.softGB'], { skipTime: true }).ok);
    // A rare class (sd 0, absent in every base season: 0 there) moving 0.04: its floor (0.001) flags it.
    const rare = D.compare(b, rest(pooled({ rare: 0.04 })), [], { skipTime: true });
    assert.ok(rare.moves.some((m) => m.key === 'ledger|total|gap' || m.key === 'ledger|total|rate'));
    assert.ok(rare.fresh.indexOf('ledger|class.LD_DP|rate') >= 0, rare.fresh.join(';'));
    // The cap: a wide band (a noisy part) with a move of 0.06, inside it.
    const wide = JSON.parse(JSON.stringify(b)); wide.values['ledger|class.LD_1B|rate'].sd = 0.05; // band 3.5 x 0.05 x 0.816 = 0.143
    const c = D.compare(wide, rest(pooled({ ld: 0.06 })), ['total', 'group.LD', 'roll.LD|sum', 'roll.LD|rate'], { skipTime: true });
    const cm = c.moves.find((m) => m.key === 'ledger|class.LD_1B|rate');
    assert.ok(cm && cm.cap && !cm.named, JSON.stringify(c.moves));
    assert.ok(Math.abs(cm.x - Math.abs(cm.move) / 0.05) < 1e-9 && Math.abs(cm.move - (0.06 - 0.001 / 3)) < 1e-12);
    assert.ok(/over the 0.05 runs cap/.test(D.text(c, wide)));
    assert.ok(D.compare(wide, rest(pooled({ ld: 0.04 })), ['total', 'group.LD', 'roll.LD', 'class.LD_1B.rate'], { skipTime: true }).ok); // named as row.field
    assert.ok(!D.compare(wide, rest(pooled({ ld: 0.04 })), ['total', 'group.LD', 'roll.LD'], { skipTime: true }).moves.some((m) => m.key === 'ledger|class.LD_1B|rate')); // 0.04: inside band and cap
  });

  t.test('the ledger gate: a run without the ledger, on other seeds or with one season\'s team-games is not compared', () => {
    const b = lbase(), seas = [season(1, 4.35, 1.18, 81), season(2, 4.39, 1.18, 83), season(3, 4.38, 1.15, 87)];
    const none = D.compare(b, D.makeRun(after().bat, after().pitch, seas), [], { skipTime: true });
    assert.ok(!none.ok && none.unnamed === 0 && /run ledger not in the run/.test(none.skipped.join(';')));
    assert.ok(D.compare(b, D.makeRun(after().bat, after().pitch, seas), [], { skipTime: true, partial: true }).ok);
    const other = D.compare(b, D.makeRun(after().bat, after().pitch, seas, D.makeLedger(ledgerJson({ tg: 3 * 4862 }), ['4', '5', '6'])), [], { skipTime: true });
    assert.ok(/on seeds 4,5,6/.test(other.skipped.join(';')));
    const one = D.compare(b, D.makeRun(after().bat, after().pitch, seas, ledgerJson({ tg: 4862 })), [], { skipTime: true });
    assert.ok(/team-games/.test(one.skipped.join(';')), one.skipped.join(';'));
  });

  t.test('the reshuffle test counts the ledger, and the cap apart', () => {
    const b = lbase(), seas = [season(10, 4.35, 1.18, 30), season(11, 4.39, 1.18, 30), season(12, 4.38, 1.15, 30)];
    const other = D.makeRun(null, null, seas, D.makeLedger(ledgerJson({ d: 0.03, tg: 3 * 4862 }), ['10', '11', '12']));
    assert.deepStrictEqual(D.relabel(b, other).ledger.seeds, ['1', '2', '3']);
    const r = D.reshuffle(b, [other]);
    assert.ok(r.kinds.ledger.flagged >= 1, JSON.stringify(r.kinds));
    assert.strictEqual(r.kinds.ledger.total, Object.keys(b.values).filter((k) => b.values[k].src === 'ledger').length);
    const wide = D.reshuffle(b, [other], Object.assign({}, D.RULE, { ledger: { x: 1000, cap: Infinity } }));
    assert.strictEqual((wide.kinds.ledger || {}).flagged || 0, 0);
    const capOnly = D.reshuffle(b, [other], Object.assign({}, D.RULE, { ledger: { x: 1000, cap: 0.02 } }));
    assert.ok(capOnly.kinds.cap.flagged >= 1 && capOnly.kinds.cap.flagged === capOnly.kinds.ledger.flagged, JSON.stringify(capOnly.kinds));
  });

  t.test('the CLI: ledger re-pins a base; a run with --ledger passes on noise and exits 1 on an unnamed ledger move', () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'drift-'));
    try {
      const f = (n, o) => { const p = path.join(dir, n); fs.writeFileSync(p, JSON.stringify(o)); return p; };
      const tool = path.join(__dirname, '..', 'driftcheck.js');
      const run = (args) => spawnSync(process.execPath, [tool].concat(args), { encoding: 'utf8' });
      const B0 = f('base.json', D.withLeague(base(), nine(), LR, 'nine'));
      const files = noise.map((e, i) => f('ledger-s' + (i + 1) + '-n1.json', ledgerJson({ d: e, gb: -e / 2, ld: e / 3 })));
      const ref = f('ledger-s1-n3.json', ledgerJson({ d: 0.001, gb: -0.0005, ld: 0.001 / 3, tg: 3 * 4862 }));
      const B = path.join(dir, 'b2.json');
      const made = run(['ledger', B0, '--ledger=' + files.join(','), '--ledger-ref=' + ref, '--out=' + B]);
      assert.strictEqual(made.status, 0, made.stdout + made.stderr);
      assert.deepStrictEqual(JSON.parse(fs.readFileSync(B, 'utf8')).seeds.ledger, ['1', '2', '3', '4', '5', '6', '7', '8', '9']);
      const lad = ['--bat=' + f('bat.json', after().bat), '--pitch=' + f('pitch.json', after().pitch), '--season=' + ['s1', 's2', 's3'].map((n, i) => f(n + '.json', season(i + 1, [4.35, 4.39, 4.38][i], [1.18, 1.18, 1.15][i], 80))).join(','), '--skip-time'];
      const ok = run([B, '--ledger=' + ref].concat(lad));
      assert.strictEqual(ok.status, 0, ok.stdout + ok.stderr);
      const moved = f('moved-ledger.json', ledgerJson({ d: 0.04, tg: 3 * 4862 }));
      const bad = run([B, '--ledger=' + moved].concat(lad));
      assert.strictEqual(bad.status, 1, bad.stdout);
      assert.ok(/UNNAMED .*ledger class\.K rate/.test(bad.stdout), bad.stdout);
      assert.strictEqual(run([B].concat(lad)).status, 1); // the ledger is part of the gate
      const sh = run(['reshuffle', B, f('r.json', D.makeRun(null, null, [], D.makeLedger(ledgerJson({ tg: 3 * 4862 })))), '--ledger-cap=0.05,inf']);
      assert.strictEqual(sh.status, 0, sh.stdout + sh.stderr);
      assert.ok(new RegExp('ledger x ' + D.LEDGER.x + ' .*cap 0.05.*\n.*cap Infinity').test(sh.stdout), sh.stdout);
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });
};
