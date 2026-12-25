// Every ball hit under -5 degrees in N games of average teams, with its bounce, the fielder and the throw. On a copy of our ball's copy with choptrace.patch applied (patch -p1).   node choptrace.js COPY LEVERS.json GAMES SEED barrel > out.json
// What ten points of a rating are worth in an arm, paired games of average teams (tools/worth.js of the arm's own copy).   node worth12.js COPY LEVERS.json|none GAMES SEED rating,rating [FROM]
'use strict'; globalThis.CH = [];
const fs = require('fs'), path = require('path'), [copy, lev, games, seed, only, from] = process.argv.slice(2), L = lev === 'none' ? {} : JSON.parse(fs.readFileSync(lev, 'utf8'));
const tweak = (B3) => { B3.CH = globalThis.CH; for (const k in L) { const p = k.split('.'), last = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[last] = L[k]; } if (B3.tune.moveClear) B3.tune.moveClear(); };
const r = require(path.resolve(copy, 'tools/worth.js')).run(+games, +seed, { from: +(from || 50), only: only.split(','), tweak }); console.log(JSON.stringify(globalThis.CH));
