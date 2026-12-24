// Replays against the stored seasons, value by value (the engine's stamp aside).   node same.js PIT_DIR MINE_ARM STORED_ARM SEEDS
'use strict'; const fs = require('fs'), [P, a, b, S] = process.argv.slice(2), D = 'tools/lib/audit/r24-04b8/out/seasons'; let n = 0, bad = 0;
const walk = (x, y, p) => { if (x && y && typeof x === 'object' && typeof y === 'object') { for (const k of new Set([...Object.keys(x), ...Object.keys(y)])) if (!['engine', 'levers', 'rule', 'seconds'].includes(k)) walk(x[k], y[k], p + '/' + k); } else { n++; if (x !== y) { bad++; if (bad < 5) console.log('differs', p, x, y); } } };
for (const s of S.split(',')) for (const e of ['', '.cells', '.sum', '.s8']) walk(JSON.parse(fs.readFileSync(`${P}/${a}-${s}${e}.json`)), JSON.parse(fs.readFileSync(`${D}/${b}-${s}${e}.json`)), a + s + e);
console.log(`${a} against ${b}, seeds ${S}: ${n} values, ${bad} differ`);
