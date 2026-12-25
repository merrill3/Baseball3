// Writes B3.s16 (lever15c.py: 8 float32 a ball hit, fair or foul) beside a season as OUT.s16. It only reads.   node .. -r hook15.js -r hook15c.js season.js ..
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.x16) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.s16; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.s16'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); };
    for (const k of ['b2', 'r5', 't9', 'x9', 'x12', 'x14', 'x15']) if (r0[k]) m.read[k] = 1; m.read.x16 = 1;
  }
  return m;
};
