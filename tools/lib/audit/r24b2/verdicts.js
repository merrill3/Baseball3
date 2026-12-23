// R2.4b: how many ladder verdicts differ from the kit's seed-58 run, for the unchanged head on its other seeds and for a build on 58,
// and how many values driftcheck.js compares.   node verdicts.js BAT.json PITCH.json
'use strict';
const fs = require('fs'), path = require('path'), D = require('../drift/drift.js'), K = path.join(__dirname, '../drift/');
const r = (f) => JSON.parse(fs.readFileSync(f)), kit = (k, s) => r(K + 'kit-709832db/' + k + '-s' + s + '.json'), base = r(K + 'base-r24.json');
const flat = (bat, pitch) => D.flatten({ bat, pitch, seasons: {} }), ref = flat(kit('bat', 58), kit('pitch', 58));
const line = (name, f) => { // rows both runs have built; a sweeper row is new
  const ch = Object.keys(ref.verdicts).filter((k) => /pass|miss/.test(ref.verdicts[k]) && f.verdicts[k] && f.verdicts[k] !== ref.verdicts[k]), lost = ch.filter((k) => ref.verdicts[k] === 'pass');
  console.log(name, 'verdicts changed', ch.length, 'of', Object.keys(ref.verdicts).length, '| pass to miss', lost.length); return lost;
};
for (const s of [59, 60, 61, 62, 63]) line('head, seed ' + s, flat(kit('bat', s), kit('pitch', s)));
console.log('pass to miss: ' + line('build, seed 58', flat(r(process.argv[2]), r(process.argv[3]))).join('; '));
console.log('ladder values compared', Object.keys(ref.values).length);
