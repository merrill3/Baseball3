// R2.3j3b2: driftcheck.js make with a pooled ledger (pool-ledger.js; driftcheck's CLI takes only one runledger JSON).
//   node make-run.js DIR   (DIR from drift.sh: bat.json, pitch.json, season1-3.json, ledger.json pooled) -> DIR/run.json
'use strict';
const fs = require('fs'), path = require('path');
const D = require('../drift/drift');
const d = process.argv[2], rd = (f) => JSON.parse(fs.readFileSync(path.join(d, f), 'utf8'));
const run = D.makeRun(rd('bat.json'), rd('pitch.json'), [1, 2, 3].map((s) => rd('season' + s + '.json')), rd('ledger.json'));
fs.writeFileSync(path.join(d, 'run.json'), JSON.stringify(run) + '\n');
console.log('run written: ' + path.join(d, 'run.json'));
