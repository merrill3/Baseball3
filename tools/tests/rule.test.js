// The shared judge (tools/lib/audit/rule/, R2.4 step 1b): it gives the past's verdicts again, and lint stops on each fault it is for.
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');
const D = path.join(__dirname, '..', 'lib', 'audit', 'rule');
const L = require(path.join(D, 'lib.js')), R = require(path.join(D, 'rule.js')), CARD = require(path.join(D, 'card.js'));
const ROOT = path.join(__dirname, '..', '..');
const load = (n) => R.load(path.join(D, 'past', n + '.json'));
const arms = (rule, which, head, build, seeds) => { const S = rule.seasons[which], d = path.join(ROOT, rule.seasons.dir), s = L.seeds(seeds || rule.seeds[which]); return [L.loadSeasons(d, head || S.head, s), L.loadSeasons(d, build || S.build, s)]; };
const chanceOf = (rule, m, trials) => { const [H, B] = arms(rule, 'fit'); return L.chance(rule, L.columns(rule, H, B), L.draw(B.length, m, trials, true, L.rng(1)), m); };
const LOG = JSON.parse(fs.readFileSync(path.join(D, 'seeds.json'), 'utf8')), MINI = { move: {}, line: { runs: 4.5, k: 22 }, types: { A: { usage: 60, whiff: 30 }, B: { usage: 40, whiff: 20 } } };
const mini = (x) => Object.assign({ schema: 'b3-rule/1', levers: { 'TYPE.A.reach': 'whiffs' }, seeds: { fit: '104-109', judge: '900-911' },
  lines: [{ id: 'a', kind: 'gate', read: 'types/A/whiff', band: [29, 31], lever: 'TYPE.A.reach', mlb: { value: 30, seasons: '2021-2026', interval: [29, 31] }, off: 3 }] }, x);
const lint = (rule, cols) => R.faults(rule, LOG, MINI, cols || null, (n) => n === 'TYPE.A.reach').map((x) => x.id + ': ' + x.why);
const plus = (...l) => mini({ lines: mini().lines.concat(l) });
const only = (rule, re, cols) => { const f = lint(rule, cols); assert.strictEqual(f.length, 1, 'one fault, got: ' + (f.join(' | ') || 'none')); assert.ok(re.test(f[0]), f[0]); };

module.exports = (t) => {
  t.test('the sweeper\'s rule gives the 28 verdicts its own judge gave, number for number', () => {
    const rule = load('sweeper'), V = L.verdict(rule, ...arms(rule, 'judge')), f = (x, d) => x.toFixed(d);
    const mine = V.map((v) => [v.id, f(v.b, v.digits), 'head ' + (L.fin(v.h) ? f(v.h, v.digits) : f(0, v.digits)), '[' + f(v.lo, v.digits) + ', ' + f(v.hi, v.digits) + ']', v.ok ? 'pass' : 'MISS'].join(' | '));
    const theirs = fs.readFileSync(path.join(D, '..', 'r24b2', 'out', 'judge.txt'), 'utf8').split('\n').filter((x) => x.includes('|')).map((x) => x.replace(/ {2,}/g, ' '));
    assert.strictEqual(mine.length, 28);
    assert.deepStrictEqual(mine, theirs);
  });
  t.test('its chance to pass is the 95.0 % of its own script at 12 seasons, within a point', () => {
    const c = chanceOf(load('sweeper'), 12, 10000).all;
    assert.ok(Math.abs(c - 95) <= 1, 'reads ' + c);
  });
  t.test('the unchanged head fails the sweeper\'s rule, on the fitting and on the judge\'s seasons', () => {
    const rule = load('sweeper');
    for (const w of ['fit', 'judge']) assert.ok(L.verdict(rule, ...arms(rule, w, null, rule.seasons[w].head)).filter((v) => !v.ok).length >= 6);
  });
  t.test('the sweeper\'s first rule is far under 85 % at any length, and lint names the bands that narrow', () => {
    const rule = load('sweeper-first');
    for (const m of [6, 12, 24]) { const c = chanceOf(rule, m, 4000).all; assert.ok(c < 45, m + ' seasons read ' + c); }
    const f = R.faults(rule, LOG, arms(rule, 'fit')[1][0], null, () => true).filter((x) => /narrows/.test(x.why)).map((x) => x.id);
    assert.deepStrictEqual(f, ['FF', 'SI', 'FC', 'CU', 'CH', 'FS'].map((x) => 'g whiff ' + x).concat('g rv SL', 'g rv ST'));
  });
  t.test('movement\'s second try misses on the changeup\'s hanger alone (its lines that are plain means; readers/movement.py has the rest)', () => {
    const rule = load('movement-2'), [H, B] = arms(rule, 'judge'), part = Object.assign({}, rule, { lines: rule.lines.filter((l) => l.read !== 'reader') });
    const V = L.verdict(part, H, B), miss = V.filter((v) => !v.ok);
    assert.strictEqual(V.length, 20);
    assert.deepStrictEqual(miss.map((v) => [v.id, v.b.toFixed(3), v.hi]), [['6 hanger CH', '2.564', 2.51]]);
  });

  t.test('lint: a sound rule has no fault', () => assert.deepStrictEqual(lint(mini()), []));
  t.test('lint stops on a gate with no lever or reason, and on a lever the engine lacks', () => {
    const g = { id: 'b', kind: 'gate', read: 'types/B/whiff', band: [19, 21] };
    only(plus(g), /no lever and no measured reason/);
    assert.deepStrictEqual(lint(plus(Object.assign({ reason: 'measured' }, g))), []);
    only(Object.assign(plus(Object.assign({ lever: 'TYPE.B.reach' }, g)), { levers: { 'TYPE.A.reach': '', 'TYPE.B.reach': '' } }), /not in the engine/);
    assert.deepStrictEqual(lint(Object.assign(plus(Object.assign({ lever: 'TYPE.B.reach' }, g)), { levers: { 'TYPE.A.reach': '', 'TYPE.B.reach': { new: true } } })), []);
  });
  t.test('lint stops on a line no season file gives, and on one MLB season', () => {
    only(plus({ id: 'b', kind: 'guard', read: 'types/C/whiff', band: [1, 2] }), /nothing in a season file gives "types\/C\/whiff"/);
    only(plus({ id: 'b', kind: 'guard', read: 'line/runs', band: [4, 5], mlb: { value: 4.4, seasons: [2025] } }), /one season alone/);
  });
  t.test('lint stops on two lines that can\'t both hold: one read, a difference, a sum, and a band around the head', () => {
    only(plus({ id: 'b', kind: 'guard', read: 'types/A/whiff', band: [32, 33] }), /can't hold together with "b"/);
    only(plus({ id: 'b', kind: 'guard', read: 'types/B/whiff', band: [19, 21] }, { id: 'gap', kind: 'guard', read: 'types/A/whiff - types/B/whiff', band: [15, 20] }), /can't hold together with "a" and "b"/);
    only(Object.assign(plus({ id: 'u', kind: 'guard', read: 'types/A/usage', band: [50, 55] }, { id: 'w', kind: 'guard', read: 'types/B/usage', band: [35, 40] }), { sums: [{ of: ['types/A/usage', 'types/B/usage'], is: 100 }] }), /add up to 100/);
    const r = plus({ id: 'h', kind: 'guard', read: 'types/A/whiff', band: { head: 0.5 } }), c = { b: [30, 30], h: [35, 35], r: [35, 35] };
    only(r, /can't hold together with "h"/, { a: c, h: c });
  });
  t.test('lint stops on a judge seed that is spent, reserved or fitted on, and on a band that narrows', () => {
    only(mini({ seeds: { fit: '104-109', judge: '160, 900-904' } }), /160 is spent/);
    only(mini({ seeds: { fit: '104-109', judge: '88-90' } }), /88-90 is reserved/);
    only(mini({ seeds: { fit: '900-905', judge: '905-910' } }), /905 is also a fitting seed/);
    only(plus({ id: 'b', kind: 'guard', read: 'types/B/whiff', band: { head: { se: 2, at: 'judge', min: 0.5 } } }), /narrows/);
    assert.deepStrictEqual(lint(plus({ id: 'b', kind: 'guard', read: 'types/B/whiff', band: { head: { se: 2, at: 6, min: 0.5 } } })), []);
  });
  t.test('lint runs a guard\'s script: missing, failing and sound', async () => {
    assert.ok(/does not exist: tools\/nothing.js/.test(await R.runScript({ script: 'node tools/nothing.js' }, os.tmpdir())));
    assert.ok(/does not run/.test(await R.runScript({ script: 'node tools/docs-index.js', smoke: 'node -e "process.exit(3)"' }, os.tmpdir())));
    assert.strictEqual(await R.runScript({ script: 'node tools/docs-index.js', smoke: 'node -e 0' }, os.tmpdir()), null);
  });

  t.test('the bands: the head\'s, no farther than the head, the head outside; a missing number never passes', () => {
    const c = (band, b, h) => L.check({ band }, b, h, h, 0.5).ok;
    assert.deepStrictEqual([c({ head: 0.5 }, 10.5, 10), c({ head: 0.5 }, 10.6, 10)], [true, false]);
    assert.deepStrictEqual([c({ mlb: 10, no_farther: 0.5 }, 12.5, 8), c({ mlb: 10, no_farther: 0.5 }, 12.6, 8)], [true, false]);
    const o = { in: [9, 11], mlb: 10, if_head_outside: 1 };
    assert.deepStrictEqual([c(o, 11.5, 12), c(o, 12.5, 12), c(o, 11.05, 10.5)], [true, false, false]);
    assert.deepStrictEqual([c([1, 2], NaN, 1), c([null, 2], NaN, 1), c({ head: 1 }, NaN, 1), c({ head: 1 }, 1, NaN)], [false, false, false, false]);
  });
  t.test('a verdict needs a rule committed, as it stands, before the first judge season', () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'b3-rule-')), git = (...a) => spawnSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'].concat(a), { cwd: dir, encoding: 'utf8' });
    const put = (f, o) => { fs.writeFileSync(path.join(dir, f), JSON.stringify(o)); return path.join(dir, f); };
    try {
      git('init', '-q');
      const rule = put('r.json', { a: 1 }), s1 = put('s-1.json', { seed: 1 });
      assert.ok(/never committed/.test(R.older(rule, [s1], dir)));
      git('add', 'r.json'); git('commit', '-qm', 'rule');
      assert.ok(/nothing shows/.test(R.older(rule, [s1], dir)));
      git('add', 's-1.json'); git('commit', '-qm', 'season');
      assert.strictEqual(R.older(rule, [s1], dir), null);
      put('r.json', { a: 2 });
      assert.ok(/aren't committed/.test(R.older(rule, [s1], dir)));
      git('commit', '-qam', 'the rule changed');
      assert.ok(/before the rule/.test(R.older(rule, [s1], dir)));
      const blob = git('hash-object', 'r.json').stdout.trim(), late = new Date(Date.now() + 5000).toISOString();
      assert.strictEqual(R.older(rule, [put('s-2.json', { seed: 2, rule: { blob, made: late } })], dir), null);
      assert.ok(/another version/.test(R.older(rule, [put('s-3.json', { seed: 3, rule: { blob: 'x', made: late } })], dir)));
      assert.ok(/before the rule/.test(R.older(rule, [put('s-4.json', { seed: 4, rule: { blob, made: '2020-01-01T00:00:00Z' } })], dir)));
    } finally { fs.rmSync(dir, { recursive: true, force: true }); }
  });
  t.test('season.js won\'t play a seed that is neither spent nor in a rule', () => {
    const r = spawnSync('node', [path.join(D, 'season.js'), '900', path.join(os.tmpdir(), 'b3-no.json'), '--unsalted'], { encoding: 'utf8' });
    assert.strictEqual(r.status, 2); assert.ok(/not spent/.test(r.stdout), r.stdout);
  });
  t.test('the by-pitch card has every type, side, role and season of MLB\'s, and reads a season', () => {
    const mlb = JSON.parse(fs.readFileSync(path.join(D, 'mlb-card.json'), 'utf8')).seasons;
    assert.deepStrictEqual(Object.keys(mlb), ['2021', '2022', '2023', '2024', '2025', '2026']);
    for (const y in mlb) for (const t1 of CARD.TYPES) for (const c of ['', '|same', '|opp', '|SP', '|RP']) for (const [k] of CARD.ROWS) assert.ok(L.fin(mlb[y][t1 + c][k]), y + ' ' + t1 + c + ' ' + k);
    const season = JSON.parse(fs.readFileSync(path.join(D, 'sample.json'), 'utf8'));
    for (const t1 of CARD.TYPES) for (const c of ['', '|same', '|opp', '|SP', '|RP']) for (const r of CARD.rows([season], null, mlb, t1 + c)) assert.ok(!r.none, t1 + c + ' has no ' + r.name);
    const x = season.types.CU; assert.ok(Math.abs(x.ground + x.liner + x.fly + x.popup - 100) < 1e-9);
  });
};
