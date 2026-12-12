// The movement bridge (R2.1c, docs/overhaul/phase2-r21.md section 2; like R2.0a's anchor proof): a pitch at its type's norm (Spin
// 50, its own shape and speed draws at 0) plays exactly as its grade did before R2.1c, pitch by pitch and number for number, at
// Mastery 1 to 99, with arm slots, extensions, both hands and the fade; and the CPU throws each pitch exactly as often. The fixture
// was made on the code before R2.1c (tools/makebridge.js, tools/lib/bridge.js). The pitcher's pinned soft is set back to the
// old code's 0.95 (R2.1c moved the pin to bring the league's runs back to the middle of 4.3-4.6: B3.tune.PIT.soft), so the bridge
// checks the movement alone.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const bridge = require('../lib/bridge');
const fixture = require('./fixtures/bridge-r21c.json');

module.exports = function (t) {
  t.test('a pitch at its type\'s norm plays exactly as grade 1 did, and each Mastery point as it did', () => {
    const B3 = loadCore();
    // (Through JSON, as the fixture was saved: a missing contact's numbers read null.)
    const res = JSON.parse(JSON.stringify(bridge.run(B3, { norm: true, soft: 0.95, move: (B, type, L) => B.ratings.masteryQ(type, B.ratings.curve(L)) })));
    assert.strictEqual(res.pitches.length, fixture.pitches.length, 'the same pitches');
    for (let i = 0; i < res.pitches.length; i++) {
      assert.deepStrictEqual(res.pitches[i], fixture.pitches[i], 'pitch ' + i + ' (' + fixture.pitches[i].slice(0, 3).join(' ') + ')');
    }
    assert.deepStrictEqual(res.use, fixture.use, 'the CPU\'s pitch mix by Mastery');
    // The average pitch's move is exactly 1 at its norm.
    for (const type of bridge.TYPES) assert.strictEqual(B3.tune.moveOf(type, 0), 1, type);
  });

  t.test('his own draws (the break\'s look, the slider\'s and curve\'s own speed) leave every other pitch\'s move alone', () => {
    const B3 = loadCore();
    const base = bridge.run(B3, { move: (B, type, L) => B.ratings.masteryQ(type, B.ratings.curve(L)) });
    // With his own draws on (no opts.norm) the hooks are unchanged (the draws are the break's look and the type's speed), except
    // the slider's and curve's own speed.
    let same = 0, n = 0;
    for (let i = 0; i < base.pitches.length; i++) {
      const a = base.pitches[i], b = fixture.pitches[i];
      if (a[1] === 'SL' || a[1] === 'CU') continue;
      n++; if (a[8] === b[8]) same++;
    }
    assert.strictEqual(same, n, 'the own draws leave a pitch\'s move alone');
  });
};
