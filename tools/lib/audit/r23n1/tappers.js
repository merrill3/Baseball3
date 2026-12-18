'use strict';
// R2.3n1 (b): the center tappers, re-read on today's engine at named points of f4's and f5's off mechanisms (measuring only).
//   node tools/lib/audit/r23n1/tappers.js CACHE --ledger=ledger.json --points=off,tweaks/mishit14.js,tweaks/oncap.js
// Every 2024-26 ball in play in cache v2 (Denver out), each with its batter's side, bases empty, one play a ball from its own
// generator (replay.js's field part, --crn). At each point (a B3_TWEAK-style file, or 'off'): slow rollers under 70 mph (under 10
// degrees) by direction (opposite < -15, center, pulled > 15 degrees toward the pull side; f3's cut), hits per ball real / engine;
// the soft grounders' and all balls' in-park gaps; and the run effect in ledger units (weights.js: the engine's mean MLB linear
// weight per ball against the first point, times the engine's balls in play a team-game; bases empty, conversion only).
const path = require('path');
const fs = require('fs');
const ROOT = path.join(__dirname, '..', '..', '..', '..');
const { loadCore } = require(path.join(ROOT, 'tools/lib/load'));
const R = require(path.join(ROOT, 'tools/replay'));
const W = require('./weights');
const argv = process.argv.slice(2);
const opt = (k, d) => { const x = argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const dir = argv.find((s) => !s.startsWith('--'));
(async () => {
  const real = await R.readCache(dir, { years: [2024, 2025, 2026], skipPark: ['COL'] });
  const w = W.load(opt('ledger'));
  const rows = [];
  for (const pt of opt('points', 'off').split(',')) {
    const B3 = loadCore(); B3.tune.BALL.live = 1;
    if (pt !== 'off') require(path.resolve(pt))(B3);
    const roll = [0, 1, 2].map(() => ({ n: 0, r: 0, e: 0 }));
    let ws = 0, wn = 0;
    const F = R.field(B3, real, 1, { crn: true, onPlay: (b, play, c) => {
      ws += W.of(w, b.la, play.code); wn++;
      if (b.ev >= 70 || b.la >= 10) return;
      const k = c.pull < -15 ? 0 : c.pull > 15 ? 2 : 1, x = roll[k];
      x.n++; if (/^(single|double|triple)$/.test(b.res)) x.r++; if (/^(1B|2B|3B)$/.test(play.code)) x.e++;
    } });
    const ip = R.inPark(F.t), gg = R.groupGaps(F);
    const row = { point: pt, roll: roll.map((x) => ({ n: x.n, real: x.r / x.n, eng: x.e / x.n })), soft: gg[0].dh, hard: gg[1].dh, all: ip.eh - ip.rh, tb: ip.etb - ip.rtb, w: ws / wn };
    rows.push(row);
    console.log(pt.padEnd(24) + ' <70 mph opp / center / pull: real ' + row.roll.map((x) => x.real.toFixed(3)).join(' / ') + ', engine ' + row.roll.map((x) => x.eng.toFixed(3)).join(' / ') +
      '; soft gb gap ' + row.soft.toFixed(4) + ', hard ' + row.hard.toFixed(4) + '; all in-park hits ' + row.all.toFixed(4) + ' TB ' + row.tb.toFixed(4) +
      (rows.length > 1 ? '; runs/tg ' + ((row.w - rows[0].w) * w.bipPerTG).toFixed(3) : ''));
  }
  const out = opt('json', null); if (out) fs.writeFileSync(out, JSON.stringify(rows, null, 1));
})();
