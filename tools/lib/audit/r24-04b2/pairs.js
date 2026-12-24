// Mismatched pairs like for like (479): formH3, second pitches in the chase and waste bands, as r23k2r read MLB (same 32.5, matched 20.2, unmatched 28.8 %).   node pairs.js COPY SEED
'use strict';
const path = require('path'), R = path.resolve(process.argv[2], 'tools/lib/audit'), E = require(path.join(R, 'r23k4d/engine')), C = require(path.join(R, 'r23k1b/common')), { S, zn } = E.run(process.argv[3]), P = C.pairs(S);
const f = (Q) => { const g = C.groups(S, Q, 'formH3'); return Object.fromEntries(Object.entries(g).map(([k, v]) => [k, k === 'n' ? v : +(100 * v).toFixed(1)])); };
console.log(path.basename(process.argv[2]), process.argv[3], 'chase and waste', JSON.stringify(f(P.filter((i) => zn[i] >= 3))), 'all', JSON.stringify(f(P)));
