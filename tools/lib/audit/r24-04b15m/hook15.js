// Writes B3.s15 (lever15.py: 20 float32 a ball met fair) beside a season as OUT.s15.   node .. -r hook14.js -r hook15.js season.js ...
'use strict';
const M = require('module'), fs = require('fs'), load = M._load;
M._load = function (q, parent) {
  const m = load.apply(this, arguments);
  if (/\/count$/.test(q) && m.read && parent && /rule\/season\.js$/.test(parent.filename) && !m.read.x15) {
    const r0 = m.read; m.read = function () { const p = globalThis.__b3rule.B3.s15; if (p) fs.writeFileSync(process.argv.slice(2).filter((a) => !a.startsWith('--'))[1].replace(/\.json$/, '.s15'), Buffer.from(Float32Array.from(p).buffer)); return r0.apply(this, arguments); };
    for (const k of ['b2', 'r5', 't9', 'x9', 'x12', 'x14']) if (r0[k]) m.read[k] = 1; m.read.x15 = 1;
  }
  return m;
};
