// R2.3j3a round 2 (iv): j1's term split re-read: r23j1/point.js's run with this folder's contact-matched rows (point.js). Run under B3_TWEAK=tools/lib/audit/r23j1/tweak.js.
// Plays the seasons (tools/lib/audit/engine.js exportSeasons, as `audit.js engine-cache`) under B3_TWEAK=tweak.js / B3_J3A, with
// batladder.js's hook (the break as thrown into pfx_x / pfx_z; the swing's plane and contact depth) and one more: with the depth
// table on, a ball in play's contact depth column is the mapped depth (B3.pitch's); every ball in play's terms (tweak.js's out._t)
// go to OUT/terms.tsv in the cache's row order. Measuring only.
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
  fs.writeFileSync(path.join(out, 'tune.json'), JSON.stringify({ SWING: B3.tune.SWING, PITCH: B3.tune.PITCH }) + '\n'); // the point's settings, for fit.js
  let buf = [], at = 0;
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function () {
    const o = res.apply(this, arguments);
    if (o.r === 'X') buf.push(o._t ? Object.assign(o._t, { ev: o.contact.ev, la: o.contact.la }) : null);
    return o;
  };
  const sim = B3.game.sim;
  B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
  return (e, r, pa) => {
    const x = extraBL(e, r, pa);
    if (e.r === 'X') {
      // matched by the contact's own exit speed and angle (a ball in the air that lands foul leaves a term with no ball in play, and a
      // bunt a ball in play with no term), so a skipped term never shifts the rows after it
      let j = at; while (j < buf.length && !(buf[j] && buf[j].ev === e.ev && buf[j].la === e.la)) j++;
      const t = j < buf.length ? buf[j] : null;
      if (t) { bad.skipped = (bad.skipped || 0) + (j - at); at = j + 1; }
      if (!t) bad.terms++;
      else {
        if (t.depth !== null && t.depth !== undefined) x.intercept_ball_minus_batter_pos_y_inches = Math.round(t.depth * 100) / 100;
        lines.push([r.stand, e.ev, e.la, pa ? pa.res : '', t.read ? 1 : 0].concat(K.map((k) => (Number.isFinite(t[k]) ? Math.round(t[k] * 10000) / 10000 : ''))).join('\t'));
      }
    }
    return x;
  };
};
engine.exportSeasons({ seasons, seed, out, say: (s) => process.stderr.write(s + '\n'), hook });
fs.writeFileSync(path.join(out, 'terms.tsv'), lines.join('\n') + '\n');
process.stderr.write('point.js: ' + (lines.length - 1) + ' balls in play with terms; unmatched ' + JSON.stringify(bad) + '\n');
