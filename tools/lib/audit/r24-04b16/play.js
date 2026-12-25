// Step 4b16 (state.md 499): one season of today's engine in the audit cache's columns (the same games as node tools/audit.js
// engine-cache), plus each pitch's break as thrown (pfx, so ivb and hb follow). Nothing in the engine is changed: B3.pitch.resolve
// is only watched, in the sandbox (as tools/batladder.js does). node play.js SEED OUTDIR
'use strict';
const engine = require('../engine');
const [seed, out] = process.argv.slice(2);
let bad = 0;
function hook(B3) {
  let buf = [], at = 0;
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, pitch) {
    const side = g.teams[g.half];
    buf.push({ b: side.lineup[side.spot], v: pitch.speed, hx: pitch.hx, vz: pitch.vz });
    return res.apply(this, arguments);
  };
  const sim = B3.game.sim;
  B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
  return (e) => {
    let j = at; // a pitch resolved but not logged is stepped over
    while (j < buf.length && !(buf[j].b === e.b && buf[j].v === e.v)) j++;
    if (j >= buf.length || j - at > 5) { bad++; return {}; }
    const r = buf[j]; at = j + 1;
    return { pfx_x: r.hx / 12, pfx_z: r.vz / 12 };
  };
}
engine.exportSeasons({ seasons: 1, seed, out, say: console.log, hook });
console.log('pitches unmatched ' + bad);
