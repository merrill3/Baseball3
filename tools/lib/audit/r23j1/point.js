// R2.3j1: one grid point's engine seasons. node point.js OUT [--seasons=3] [--seed=1]
// Plays the seasons (tools/lib/audit/engine.js exportSeasons, as `audit.js engine-cache`) under whatever B3_TWEAK / B3_J1 set
// (tweak.js), with batladder.js's hook (the break as thrown into pfx_x / pfx_z, so the cache's ivb / hb follow; the contact depth
// and the swing's plane) and one more: every ball in play's pull-formula terms (tweak.js's out._t) with its exit speed, launch
// angle, outcome and whether the pitch was read, into OUT/terms.tsv. Measuring only.
'use strict';
const fs = require('fs');
const path = require('path');
const engine = require('../engine');
const BL = require('../../../batladder');

const out = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const seasons = parseInt(arg('seasons', '3'), 10), seed = arg('seed', '1');
fs.mkdirSync(out, { recursive: true });
const K = ['base', 'path', 'tm', 'inside', 'lift', 'top', 'ang', 'pull', 'liftDeg', 'u', 'lossOff', 'timing', 'topEv'];
const lines = [['stand', 'ev', 'la', 'res', 'read'].concat(K).join('\t')];
const bad = { align: 0, rv: 0, terms: 0 };
const hook = (B3) => {
  const extraBL = BL.hook(false, bad)(B3);
  let buf = [], at = 0;
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, pitch, swing) {
    const o = res.apply(this, arguments);
    if (o.r === 'X') buf.push(o._t || null);
    return o;
  };
  const sim = B3.game.sim;
  B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
  return (e, r, pa) => {
    const x = extraBL(e, r, pa);
    if (e.r === 'X') {
      const t = buf[at++];
      if (!t) bad.terms++;
      else {
        const result = pa ? pa.res : '';
        lines.push([r.stand, e.ev, e.la, result, t.read ? 1 : 0].concat(K.map((k) => (Number.isFinite(t[k]) ? Math.round(t[k] * 1000) / 1000 : ''))).join('\t'));
      }
    }
    return x;
  };
};
engine.exportSeasons({ seasons, seed, out, say: (s) => process.stderr.write(s + '\n'), hook });
fs.writeFileSync(path.join(out, 'terms.tsv'), lines.join('\n') + '\n');
process.stderr.write('point.js: ' + (lines.length - 1) + ' balls in play with terms; unmatched ' + JSON.stringify(bad) + '\n');
