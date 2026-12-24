// Replays against stored seasons, value by value (the engine's stamp and the levers aside).   node same.js DIR_A ARM_A DIR_B ARM_B SEEDS [ENDINGS=,.cells,.sum,.s8]
'use strict'; const fs = require('fs'), L = require('../../rule/lib.js'), [A, a, B, b, S, E] = process.argv.slice(2); let n = 0, bad = 0;
const walk = (x, y, p) => { if (x && y && typeof x === 'object' && typeof y === 'object') { for (const k of new Set([...Object.keys(x), ...Object.keys(y)])) if (!['engine', 'levers', 'rule', 'seconds'].includes(k)) walk(x[k], y[k], p + '/' + k); } else { n++; if (x !== y) { bad++; if (bad < 5) console.log('differs', p, x, y); } } };
for (const s of L.seeds(S)) for (const e of (E || ',.cells,.sum,.s8').split(',')) walk(JSON.parse(fs.readFileSync(`${A}/${a}-${s}${e}.json`)), JSON.parse(fs.readFileSync(`${B}/${b}-${s}${e}.json`)), a + s + e);
console.log(`${a} against ${b}, seeds ${S}: ${n} values, ${bad} differ`); process.exit(bad ? 1 : 0);
