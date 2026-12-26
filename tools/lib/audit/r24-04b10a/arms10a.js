// Our pitchers' arm angle and Command's scatter, from the exports' players (no games played).   node arms10a.js DIR.. > arms.tsv     (DIR ends in -SEED, the y of base10a.py)
const fs = require('fs'), r = require('../../load').loadCore(), B3 = globalThis.B3 || r.B3 || r;
console.log('y\tpitcher\tarm_angle\tsd');
for (const d of process.argv.slice(2)) { const P = JSON.parse(fs.readFileSync(d + '/players-2027.json')).players; for (const id in P) if (P[id].pitches) { const q = B3.ratings.inputs(P[id]).pit; console.log([d.split('-').pop(), id.replace(/\D/g, ''), q.armAngle.toFixed(2), q.commandSd.toFixed(4)].join('\t')); } }
