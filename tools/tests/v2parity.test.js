// v2's parity check (R2.3c1 step 1, tools/v2parity.js): two made-up month files, matched pitch by pitch.
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const zlib = require('zlib');
const P = require('../v2parity');

module.exports = function (t) {
  t.test('compareMonth: differing cells by column, numbers as numbers, pitches in one release only, hit_distance_sc blanks', async () => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'parity-'));
    try {
      const gz = (n, lines) => { const p = path.join(dir, n); fs.writeFileSync(p, zlib.gzipSync(lines.join('\n') + '\n')); return p; };
      const h1 = 'game_pk\tat_bat_number\tpitch_number\tpitch_type\trelease_speed\tdescription\tbb_type';
      const a = gz('a.tsv.gz', [h1, '1\t1\t1\tFF\t95.0\tball\t', '1\t1\t2\tSL\t85.1\thit_into_play\tfly_ball', '1\t2\t1\tCH\t86\tcalled_strike\t', '1\t3\t1\tFF\t94\tball\t']);
      const b = gz('b.tsv.gz', [h1 + '\thit_distance_sc', '1\t1\t1\tFF\t95\tball\t\t', '1\t1\t2\tKC\t85.1\thit_into_play\tfly_ball\t\t',
        '1\t2\t1\tCH\t86.2\tcalled_strike\t\t', '1\t4\t1\tFF\t94\thit_into_play\tground_ball\t12']);
      const r = await P.compareMonth(a, b, { game_pk: 'number', at_bat_number: 'number', pitch_number: 'number', release_speed: 'number' });
      assert.strictEqual(r.rows1, 4); assert.strictEqual(r.rows2, 4);
      assert.strictEqual(r.only1, 1); assert.strictEqual(r.only2, 1);
      assert.strictEqual(r.differ.release_speed, 1); // 95.0 = 95; 86 -> 86.2 differs
      assert.strictEqual(r.differ.pitch_type, 1);
      assert.strictEqual(r.differ.description, 0);
      assert.strictEqual(r.cells.pitch_type, 3);
      assert.ok(!('hit_distance_sc' in r.cells)); // v2's new column is not a shared one
      assert.deepStrictEqual(r.hd, { '(not in play)': { n: 2, blank: 2 }, fly_ball: { n: 1, blank: 1 }, ground_ball: { n: 1, blank: 0 } });
    } finally { fs.rmSync(dir, { recursive: true, force: true }); }
  });
};
