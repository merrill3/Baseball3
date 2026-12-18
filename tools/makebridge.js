// Writes tools/tests/fixtures/bridge-r21c.json: the movement bridge's scenario (tools/lib/bridge.js) played on the code before
// R2.1c (a pitch's grade as a movement multiplier). Run once, on claude/optimistic-rubin-5osy34 at 0cf1779 (Dec 12, 2026); it can't
// be rerun on today's code (pit.grades is retired), so the file is kept as made.
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('./lib/load');
const bridge = require('./lib/bridge');

const B3 = loadCore();
if (!B3.ratings.masteryMult) { console.error('makebridge: this is the code after R2.1c (no masteryMult); the fixture is kept as made'); process.exit(1); }
const res = bridge.run(B3, { move: (B, type, L) => B.ratings.masteryMult(type, B.ratings.curve(L)) });
const file = path.join(__dirname, 'tests', 'fixtures', 'bridge-r21c.json');
fs.writeFileSync(file, JSON.stringify({ made: 'claude/optimistic-rubin-5osy34 at 0cf1779 (before R2.1c)', pitches: res.pitches, use: res.use }));
console.log('wrote ' + file + ': ' + res.pitches.length + ' pitches');
