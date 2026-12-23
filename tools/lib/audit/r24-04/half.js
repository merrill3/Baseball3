// The build half-way there (fork.md 7): every stored number the mean of the two arms', seed by seed.   node half.js DIR HEAD BUILD SEEDS OUT_DIR   (writes half-SEED.json)
'use strict';
const fs = require('fs'), L = require('../rule/lib.js'), [d, h, b, s, o] = process.argv.slice(2);
const mix = (x, y) => (typeof x === 'number' && typeof y === 'number' ? (x + y) / 2 : Array.isArray(x) && Array.isArray(y) ? x.map((v, i) => mix(v, y[i])) : x && y && typeof x === 'object' ? Object.fromEntries(Object.keys(x).filter((k) => k in y).map((k) => [k, mix(x[k], y[k])])) : y);
fs.mkdirSync(o, { recursive: true }); const H = L.loadSeasons(d, h, L.seeds(s)), B = L.loadSeasons(d, b, L.seeds(s));
H.forEach((x, i) => { const y = mix(x, B[i]); y.seed = x.seed; y.align = 0; y.engine = 'half'; y.levers = null; fs.writeFileSync(o + '/half-' + x.seed + '.json', JSON.stringify(y)); fs.writeFileSync(o + '/head-' + x.seed + '.json', JSON.stringify(x)); });
