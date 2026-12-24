// "Starters deeper in games": pitches in starts of 5+ runs less starts of none, with one setting of the hook broken.   node hook.js COPY DRAW LABEL [PATH=VALUE ...]   (paths under B3.tune)
'use strict';
const path = require('path'), [dir, draw, label, ...set] = process.argv.slice(2), r = path.resolve(dir), B3 = require(r + '/tools/lib/load.js').loadCore(), S = require(r + '/tools/starters.js');
for (const s of set) { const [p, v] = s.split('='), k = p.split('.'), l = k.pop(); let o = B3.tune; for (const x of k) o = o[x]; if (!(l in o)) throw new Error(p); o[l] = +v; }
const b = S.summarize(S.play(B3, 0, 4800, 'pop', draw)), o = b.byRuns; console.log([label, draw, (o[5].p - o[0].p).toFixed(2), b.exit[2], b.mid.toFixed(1)].join(' | '));
