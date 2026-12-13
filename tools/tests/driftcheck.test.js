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

function base() {
  return D.makeBase(
    [bat(1, [80, 84, 86, 88, 92], [0.27, 0.05, 0.43], 1.20), bat(2, [80.2, 84.1, 86.3, 88, 92.1], [0.25, 0.03, 0.41], 1.22), bat(3, [79.9, 83.9, 85.9, 87.9, 91.8], [0.28, 0.06, 0.45], 1.19)],
    [pitch(1, [88, 91, 93, 94, 96]), pitch(2, [88.1, 91.2, 92.9, 94.1, 96]), pitch(3, [87.9, 91, 93.1, 94, 96.1])],
    [season(1, 4.35, 1.18, 80), season(1, 4.35, 1.18, 84), season(2, 4.39, 1.18, 82), season(2, 4.39, 1.18, 85), season(3, 4.38, 1.15, 86), season(3, 4.38, 1.15, 88)], '1', 'made up');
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
    } finally {
      fs.rmSync(dir, { recursive: true, force: true });
    }
  });
};
