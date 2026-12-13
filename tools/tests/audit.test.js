// The audit cache (ratings overhaul packet A3): tools/lib/audit/reduce.js, cache.js, zones.js and report.js on
// tools/tests/fixtures/audit/ (3 invented games over two days, an empty day and a spring-training row; every ID made up).
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const crypto = require('crypto');
const csv = require('../lib/csv');
const zones = require('../lib/audit/zones');
const { reduce, COLUMNS, TEXT } = require('../lib/audit/reduce');
const cache = require('../lib/audit/cache');
const report = require('../lib/audit/report');
const { PITCH_REQUIRED } = require('../lib/audit/sources');

const FIX = path.join(__dirname, 'fixtures', 'audit');
const near = (a, b, msg, tol) => assert.ok(Math.abs(a - b) < (tol || 1e-9), (msg || '') + ': ' + a + ' vs ' + b);
const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'b3-audit-'));

module.exports = function (reg) {
  const t = reg.test;
  let dir = null, rows = null; // the fixture reduced once, read back typed
  async function reduced() {
    if (rows) return rows;
    dir = tmp();
    await reduce(FIX, dir);
    rows = [];
    await cache.each(dir, (r) => rows.push(r), { verify: true });
    return rows;
  }

  t('approach angles match a hand calculation', () => {
    // By hand (bc -l): vy0 -130, ay 25, from y = 50 to the plate's front (17/12 ft): dy = 48.583333;
    // vy_f = -sqrt(130^2 - 2 x 25 x 48.583333) = -sqrt(14470.8333) = -120.294777; t = (vy_f + 130) / 25 = 0.388209 s;
    // vz_f = -5 - 16 t = -11.211343; vx_f = 4 - 10 t = 0.117911;
    // VAA = -atan(vz_f / vy_f) = -5.324524 deg; HAA = -atan(vx_f / vy_f) = +0.056160 deg.
    const a = zones.approach({ vx0: 4, vy0: -130, vz0: -5, ax: -10, ay: 25, az: -16 });
    near(a.vyf, -120.294777, 'vy at the plate', 1e-6);
    near(a.t, 0.388209, 'time', 1e-6);
    near(a.vzf, -11.211343, 'vz at the plate', 1e-6);
    near(a.vaa, -5.324524, 'VAA', 1e-6);
    near(a.haa, 0.056160, 'HAA', 1e-6);
    assert.strictEqual(zones.approach({ vx0: 4, vy0: -130, vz0: NaN, ax: -10, ay: 25, az: -16 }), null, 'a missing value gives null');
  });

  t('breaks: inches, arm side positive for both hands', () => {
    assert.deepStrictEqual(zones.breaks(-0.5, 1.25, 'R'), { ivb: 15, hb: 6 });
    assert.deepStrictEqual(zones.breaks(0.75, 0.5, 'L'), { ivb: 6, hb: 9 });
    assert.deepStrictEqual(zones.breaks(-0.25, 0.5, 'L'), { ivb: 6, hb: -3 });
    assert.deepStrictEqual(zones.breaks(NaN, NaN, 'R'), { ivb: null, hb: null });
  });

  t('attack zones as realbuild.js attackOnly reads them', () => {
    // Zone 1.5 to 3.5 ft: padded half-width 17/24 + 1.45/12 = 0.829167 ft, half-height 1.120833 ft around 2.5 ft.
    const z = (x, h) => zones.attack(x, h === undefined ? 2.5 : h, 3.5, 1.5);
    assert.strictEqual(z(0), 'heart');
    assert.strictEqual(z(0.55), 'heart');      // u = 0.663
    assert.strictEqual(z(0.7), 'shadowIn');    // u = 0.844
    assert.strictEqual(z(1.0), 'shadowOut');   // u = 1.206
    assert.strictEqual(z(1.5), 'chase');       // u = 1.809
    assert.strictEqual(z(0, 4.2), 'chase');    // u = 1.517 (vertical)
    assert.strictEqual(z(2.0), 'waste');       // u = 2.412
    assert.strictEqual(zones.attack(0, 2.5, NaN, 1.5), null);
  });

  t('the fixture reduces to the expected rows, sorted, text fields dropped', async () => {
    const r = await reduced();
    const man = cache.manifest(dir);
    assert.deepStrictEqual(Object.keys(man.months), ['2025-04', '2025-05']);
    assert.strictEqual(r.length, 15);
    assert.deepStrictEqual(r.map((x) => x.game_pk + '/' + x.at_bat_number + '/' + x.pitch_number), ['101/1/1', '101/1/2', '101/1/3',
      '101/1/4', '101/1/5', '101/2/1', '101/2/2', '101/3/1', '101/3/2', '101/3/3', '101/4/1', '102/1/1', '102/1/2', '103/1/1', '103/1/2']);
    assert.deepStrictEqual(Object.keys(r[0]), COLUMNS);
    for (const k of ['player_name', 'des', 'umpire', 'sv_id', 'game_type']) assert.ok(!(k in r[0]), k + ' dropped');
    assert.ok(!r.some((x) => x.game_pk === 104), 'the spring-training row is dropped');
  });

  t('derived values: breaks, angles, zones, count, flags', async () => {
    const r = await reduced();
    const at = (g, ab, pn) => r.find((x) => x.game_pk === g && x.at_bat_number === ab && x.pitch_number === pn);
    const first = at(101, 1, 1);
    assert.strictEqual(first.vaa, -5.325, 'VAA (hand: -5.324524, stored to 0.001)');
    assert.strictEqual(first.haa, 0.056, 'HAA (hand: 0.056160)');
    assert.deepStrictEqual([first.ivb, first.hb], [15, 6]);
    assert.deepStrictEqual([at(101, 1, 3).ivb, at(101, 1, 3).hb], [1.2, -3], 'a right-hander\'s glove-side slider');
    assert.deepStrictEqual([at(101, 3, 1).ivb, at(101, 3, 1).hb], [6, 9], 'a left-hander\'s arm-side sinker');
    assert.deepStrictEqual([at(101, 3, 2).hb, at(101, 3, 2).zone], [-3, null], 'no sz_top: no zone');
    const g102 = at(102, 1, 1);
    assert.deepStrictEqual([g102.vaa, g102.haa, g102.ivb, g102.hb], [null, null, null, null], 'missing inputs stay blank');
    assert.deepStrictEqual(r.slice(0, 7).map((x) => x.zone), ['waste', 'shadowIn', 'chase', 'shadowOut', 'heart', 'chase', 'chase']);
    assert.deepStrictEqual(r.slice(0, 5).map((x) => x.count), ['0-0', '1-0', '1-1', '1-2', '1-2']);
    const F = ['swing', 'whiff', 'contact', 'foul', 'inplay', 'bunt'];
    const want = { ball: '000000', called_strike: '000000', swinging_strike: '110000', foul: '101100', hit_into_play: '101010',
      foul_tip: '110000', hit_by_pitch: '000000', foul_bunt: '101101', blocked_ball: '000000', swinging_strike_blocked: '110000' };
    for (const x of r) assert.strictEqual(F.map((k) => x[k]).join(''), want[x.description], x.description);
  });

  t('pitch counts per pitcher and game, through a pitching change', async () => {
    const r = await reduced();
    assert.deepStrictEqual(r.map((x) => x.pitcher + ':' + x.pc), ['3001:0', '3001:1', '3001:2', '3001:3', '3001:4', '3001:5', '3001:6',
      '3002:0', '3002:1', '3002:2', '3003:0', '3004:0', '3004:1', '3001:0', '3001:1']);
  });

  t('the manifest: rows per day, blanks, hashes, types; the gzip is deterministic', async () => {
    await reduced();
    const man = cache.manifest(dir);
    assert.deepStrictEqual(Object.fromEntries(Object.entries(man.days).map(([d, v]) => [d, [v.rows, v.dropped]])),
      { '2025-04-01': [13, 1], '2025-04-02': [0, 0], '2025-05-02': [2, 0] });
    const m4 = man.months['2025-04'];
    assert.deepStrictEqual([m4.rows, m4.days, m4.blanks.sz_top, m4.blanks.zone, m4.blanks.vaa, m4.blanks.ivb, m4.blanks.on_1b], [13, 2, 1, 1, 1, 1, 13]);
    for (const m of Object.values(man.months)) {
      assert.strictEqual(crypto.createHash('sha256').update(fs.readFileSync(path.join(dir, m.file))).digest('hex'), m.sha256, m.file);
    }
    assert.ok(man.columns.every((c) => c.type === (TEXT.has(c.name) ? 'text' : 'number')));
    assert.ok(/^sha256:[0-9a-f]{64}$/.test(cache.manifestHash(dir)));
    const again = tmp();
    await reduce(FIX, again);
    assert.strictEqual(cache.manifest(again).months['2025-04'].sha256, m4.sha256, 'the same input gives the same bytes');
    let june = 0;
    await cache.each(dir, () => june++, { months: ['2025-05'] });
    assert.strictEqual(june, 2, 'the reader filters by month');
  });

  t('the reader round-trips every kept raw value', async () => {
    const r = await reduced();
    let checked = 0;
    for (const f of fs.readdirSync(FIX)) {
      for (const raw of csv.rows(path.join(FIX, f))) {
        if (raw.game_type !== 'R') continue;
        const c = r.find((x) => x.game_pk === Number(raw.game_pk) && x.at_bat_number === Number(raw.at_bat_number) && x.pitch_number === Number(raw.pitch_number));
        for (const k of PITCH_REQUIRED) {
          const want = raw[k] === '' ? null : TEXT.has(k) ? raw[k] : Number(raw[k]);
          assert.strictEqual(c[k], want, k + ' of ' + raw.game_pk + '/' + raw.at_bat_number + '/' + raw.pitch_number);
          checked++;
        }
      }
    }
    assert.strictEqual(checked, 15 * PITCH_REQUIRED.length);
    // R2.3a: hit_distance_sc is kept (cache v2), after hc_y, filled on the balls in play only
    assert.strictEqual(PITCH_REQUIRED.indexOf('hit_distance_sc'), PITCH_REQUIRED.indexOf('hc_y') + 1);
    assert.deepStrictEqual(r.filter((x) => x.hit_distance_sc !== null).map((x) => x.game_pk + '/' + x.at_bat_number + ':' + x.hit_distance_sc),
      ['101/1:245', '101/4:312', '103/1:288']);
    assert.ok(r.every((x) => (x.hit_distance_sc !== null) === (x.inplay === 1)), 'a distance on every ball in play and nowhere else');
  });

  t('replay.js --cache reads the same balls in play as the raw days, filters them, and refuses a v1 cache', async () => {
    // R2.3a. The fixture's balls in play with hit coordinates: 101/4/1 (fly ball, hc 160.3 / 70.5: spray atan2(34.88, 127.77)
    // = 15.269 deg) and 103/1/2 (line drive, hc 70.2 / 95.8: atan2(-55.22, 102.47) = -28.320 deg); 101/1/5 has none, so it's out.
    await reduced();
    const replay = require('../replay');
    const balls = await replay.readCache(dir);
    assert.deepStrictEqual(balls.map((b) => [b.ev, b.la, b.stand, b.res, b.dist]), [[88.5, 31, 'L', 'field_out', 312], [104, 18, 'L', 'double', 288]]);
    near(balls[0].sp, 15.269157, 'spray of the fly ball', 1e-6);
    near(balls[1].sp, -28.319758, 'spray of the line drive', 1e-6);
    assert.deepStrictEqual(replay.readReal(FIX), balls, 'the raw CSV path gives the same balls');
    assert.strictEqual((await replay.readCache(dir, { years: [2024] })).length, 0, '--years');
    assert.strictEqual((await replay.readCache(dir, { years: [2025] })).length, 2);
    assert.strictEqual((await replay.readCache(dir, { skipPark: ['AAA'] })).length, 0, '--skip-park');
    assert.strictEqual((await replay.readCache(dir, { skipPark: ['COL'] })).length, 2);
    assert.strictEqual(replay.readReal(FIX, { skipPark: ['AAA'] }).length, 0, '--skip-park on the raw path');
    const v1 = tmp();
    for (const f of fs.readdirSync(dir)) fs.copyFileSync(path.join(dir, f), path.join(v1, f));
    const man = cache.manifest(v1);
    man.columns = man.columns.filter((c) => c.name !== 'hit_distance_sc');
    fs.writeFileSync(path.join(v1, 'manifest.json'), JSON.stringify(man));
    await assert.rejects(replay.readCache(v1), /needs audit-cache-v2/);
  });

  t('check passes a good output and refuses each kind of bad one', () => {
    const good = () => ({
      schema: 'b3-audit/1', packet: 'Z9', title: 'test', built: '2026-12-10', code: { commit: 'abc1234', command: 'node x' },
      inputs: { sets: ['sc2025'], manifest: 'sha256:00', seed: 1 },
      populations: [{ id: 'bat25', unit: 'batter-season', filter: 'made up', n: 300 }],
      metrics: { m: { def: 'x', unit: '%', pop: 'bat25', dist: { mean: 1, sd: 2, p: { 5: 0, 95: 3 } },
        rel: { half: { r: 0.5, sb: 0.66, n: 300, ci: [0.4, 0.6] } }, engine: null } },
      relations: [{ id: 'r1', y: 'm', x: ['a'], coef: [{ x: 'a', b: 0.2, se: 0.1 }], r2: 0.1, n: 290 }],
      tables: [{ id: 't', cell: 'P', values: [[0.1, 0.2]], n: [[10, 12]] }],
      targets: [{ id: 'L1.x', layer: 1, kind: 'ladder', pop: 'bat25', p: { 5: 1, 95: 2 } }],
      gates: [{ id: 'G-X', rule: 'r >= 0.3', value: 0.4, n: 300, ci: [0.3, 0.5], verdict: 'pass' }],
      notes: [],
    });
    assert.deepStrictEqual(report.check(good()), []);
    const bad = (edit, why) => { const o = good(); edit(o); const p = report.check(o); assert.ok(p.length, why + ' should fail'); return p; };
    bad((o) => { delete o.gates; }, 'a missing key');
    bad((o) => { o.metrics.m.dist.mean = NaN; }, 'NaN');
    bad((o) => { o.metrics.m.dist.sd = 'Infinity'; }, 'an Infinity string');
    bad((o) => { o.populations[0].player_name = 'x'; }, 'a name key');
    bad((o) => { o.tables[0].players = []; }, 'a player key');
    bad((o) => { o.notes = Array.from({ length: 101 }, (_, i) => i); }, 'a per-player-length array');
    bad((o) => { delete o.gates[0].rule; }, 'a gate without a rule');
    bad((o) => { o.gates[0].verdict = 'pass | fail'; }, 'a gate without a verdict');
    bad((o) => { delete o.gates[0].n; }, 'a gate value without n');
    bad((o) => { delete o.relations[0].n; }, 'coefficients without n');
    bad((o) => { delete o.targets[0].pop; }, 'a ladder without n');
    bad((o) => { o.metrics.m.pop = 'nobody'; }, 'an unknown population');
    assert.throws(() => report.write('Z9', Object.assign(good(), { gates: [{ id: 'G' }] }), 'brief'), /fails the check/);
    assert.ok(!fs.existsSync(path.join(report.OUT, 'Z9.json')), 'nothing written');
    const d = tmp();
    fs.writeFileSync(path.join(d, 'good.json'), JSON.stringify(good()));
    fs.writeFileSync(path.join(d, 'bad.json'), '{"schema": "b3-audit/1"');
    const all = report.checkAll(d);
    assert.deepStrictEqual(all['good.json'], []);
    assert.ok(/not valid JSON/.test(all['bad.json'][0]));
  });

  t('the ledger lists every gate once and its rulings change only the verdicts they name', () => {
    const ledger = require('../lib/audit/ledger');
    const L = ledger.build();
    assert.deepStrictEqual(ledger.check(), []);
    assert.strictEqual(new Set(L.gates.map((g) => g.id)).size, L.gates.length);
    for (const id of Object.keys(ledger.RULINGS)) assert.ok(L.gates.some((g) => g.id === id), 'ruling for an unknown gate ' + id);
    assert.deepStrictEqual(L.missing_from_json, []);
  });
};
