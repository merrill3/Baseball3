// The ladder guard of the build (482c): the 24 values the rehearsal found outside are named; of all others at most 1 % (12) may be outside their band.
//   node ladders.js DRIFT.txt [REHEARSAL.txt]     DRIFT.txt: driftcheck.js's output (r24-04/ladders.sh). Exit 1 over 12.
'use strict';
const fs = require('fs'), path = require('path'), read = (f) => { const o = {}; for (const m of fs.readFileSync(f, 'utf8').matchAll(/^ {2}(?:UNNAMED|named)\s+([\d.]+)x\s+(.+?): (\S+ -> \S+) (\(.*\))$/gmi)) o[m[2]] = { x: m[1] + 'x', move: m[3], why: m[4] }; return o; };
const now = read(process.argv[2]), named = read(process.argv[3] || path.join(__dirname, '../architect/ladders-rehearsal.txt')), other = Object.keys(now).filter((k) => !named[k]), gone = Object.keys(named).filter((k) => !now[k]), said = /(\d+) value\(s\) moved/.exec(fs.readFileSync(process.argv[2], 'utf8'));
if (Object.keys(named).length !== 24 || (said ? +said[1] : 0) !== Object.keys(now).length) { console.log('the files do not read as expected: ' + Object.keys(named).length + ' named, ' + Object.keys(now).length + ' of ' + (said && said[1]) + ' read'); process.exit(2); }
console.log(Object.keys(now).length + ' values outside: ' + (Object.keys(now).length - other.length) + ' of the 24 named, ' + other.length + ' others (limit 12)');
for (const k of other) console.log('  other  ' + now[k].x + '  ' + k + ': ' + now[k].move + ' ' + now[k].why);
for (const k of gone) console.log('  named, but inside now: ' + k);
process.exit(other.length > 12 ? 1 : 0);
