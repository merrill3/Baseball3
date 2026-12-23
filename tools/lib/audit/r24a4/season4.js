// R2.4a's last reach check: r24a3/season3.js, and (LOGALL=FILE) every type's logged counts and spots for replay4.js.
// LEVERS=... SALT=... LOGALL=... node season4.js REPO_ROOT SEED OUT.json
'use strict';
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[2]);
const P = require(path.join(root, 'tools/pitchladder.js')), play = P.play;
let rows;
P.play = function (o) { const r = play.call(this, o); rows = r.rows; return r; };
require('../r24a3/season3.js');
if (process.env.LOGALL) {
  const by = {}, o = {};
  for (const r of rows) (by[r.type] = by[r.type] || []).push(r);
  for (const t in by) { const k = Math.max(1, Math.floor(by[t].length / 6000)); o[t] = by[t].filter((r, i) => i % k === 0 && Number.isFinite(r.px) && Number.isFinite(r.z)).map((r) => [r.c, +r.px.toFixed(3), +r.z.toFixed(3), r.stand, r.throws]); }
  fs.writeFileSync(process.env.LOGALL, JSON.stringify(o));
}
