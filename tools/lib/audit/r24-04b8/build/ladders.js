// The ladder guard of the build (488, ruled in 488a). Two checks, both on seed 58: every row of both ladders equals the rehearsal's (trial4/out/guards/bat.json, pitch.json), since the same engine must give the same rows;
// and no value is outside its band beyond the 24 named in 482c (r24-04b5/architect/ladders-rehearsal.txt) and the 17 named in 488 (trial4/out/guards/ladders.txt).
//   node ladders.js OUTDIR     OUTDIR: what r24-04/ladders.sh wrote (bat.json, pitch.json, drift.txt). Exit 1 on any difference or any other value outside; 2 if a file doesn't read as expected.
'use strict';
const fs = require('fs'), path = require('path'), D = process.argv[2], G = path.join(__dirname, '../trial4/out/guards'), bad = (m) => { console.log(m); process.exit(2); };
const out = (f) => { const o = {}; for (const m of fs.readFileSync(f, 'utf8').matchAll(/^ {2}(?:UNNAMED|named)\s+([\d.]+)x\s+(.+?): (\S+ -> \S+) (\(.*\))$/gmi)) o[m[2]] = m[1] + 'x  ' + m[2] + ': ' + m[3] + ' ' + m[4]; return o; };
const N24 = Object.keys(out(path.join(__dirname, '../../r24-04b5/architect/ladders-rehearsal.txt'))), N17 = [...fs.readFileSync(path.join(G, 'ladders.txt'), 'utf8').matchAll(/^ {2}other\s+[\d.]+x\s+(.+?): \S+ -> /gm)].map((m) => m[1]);
if (N24.length !== 24 || N17.length !== 17) bad('named: ' + N24.length + ' and ' + N17.length + ', not 24 and 17');
let rows = 0; const diff = [];
for (const l of ['bat', 'pitch']) {
  const R = (f) => { const o = {}; for (const r of JSON.parse(fs.readFileSync(f, 'utf8')).rows) { const k = r.id || r.stat; o[o[k] ? k + ' (' + Object.keys(o).length + ')' : k] = JSON.stringify(r); } return o; }, a = R(path.join(G, l + '.json')), b = R(path.join(D, l + '.json'));
  for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { rows++; if (a[k] !== b[k]) diff.push(l + ' ' + k + '\n    rehearsal ' + a[k] + '\n    now       ' + b[k]); }
}
if (rows < 200) bad('only ' + rows + ' rows read');
const drift = path.join(D, 'drift.txt'), now = out(drift), K = Object.keys(now), said = /(\d+) value\(s\) moved/.exec(fs.readFileSync(drift, 'utf8')); if ((said ? +said[1] : 0) !== K.length) bad('drift.txt says ' + (said && said[1]) + ' values, ' + K.length + ' read');
const other = K.filter((k) => !N24.includes(k) && !N17.includes(k));
console.log(rows + ' rows against the rehearsal\'s: ' + diff.length + ' differ'); for (const d of diff) console.log('  ' + d);
console.log(K.length + ' values outside: ' + K.filter((k) => N24.includes(k)).length + ' of 482c\'s 24, ' + K.filter((k) => N17.includes(k)).length + ' of 487\'s 17, ' + other.length + ' others (limit 0)'); for (const k of other) console.log('  other  ' + now[k]);
process.exit(diff.length || other.length ? 1 : 0);
