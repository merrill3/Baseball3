// The gap the "starters deeper in games" test bars at -8 (tools/tests/manager.test.js), on other draws: pitches in starts of 5+ runs less starts of none.   node deep.js COPY LABEL   (LABEL "deep test" is the test's own)
'use strict';
const path = require('path'), r = path.resolve(process.argv[2]), B3 = require(r + '/tools/lib/load.js').loadCore(), S = require(r + '/tools/starters.js'), o = S.summarize(S.play(B3, 0, 4800, 'pop', process.argv[3])).byRuns;
console.log([path.basename(r), process.argv[3], o[5].p.toFixed(2), o[0].p.toFixed(2), (o[5].p - o[0].p).toFixed(2)].join(' | '));
