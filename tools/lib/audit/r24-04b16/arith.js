// Step 4b16, arithmetic only: play one season as the engine stands (today's, or the frozen point k4 of step 4b9j from its salted copy) and,
// for every swing, work out from expect()'s own mean and spread the chance of a miss as it is and with the bat DELTA inches lower or
// higher (a number of the hitter's own). The game never uses it: no engine is changed. node arith.js ROOT LEVERS.json|none SEED OUTDIR
'use strict';
const path = require('path'), fs = require('fs');
const [root, lev, seed, out] = process.argv.slice(2);
const engine = require(path.join(path.resolve(root), 'tools/lib/audit/engine'));
const DEL = [-1, -0.5, -0.25, 0, 0.25, 0.5, 1], TIL = [-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6], Z0 = 2.35, cells = Array.from({ length: 12 }, () => ({ n: 0, p: DEL.map(() => 0), fair: DEL.map(() => 0), lift: DEL.map(() => 0), slope: DEL.map(() => 0), spread: TIL.map(() => 0), fairT: TIL.map(() => 0) }));
let bad = 0;
function hook(B3) {
  if (lev !== 'none') for (const [k, v] of Object.entries(JSON.parse(fs.readFileSync(lev)))) { const p = k.split('.'); let o = B3.tune; while (p.length > 1) o = o[p.shift()]; o[p[0]] = v; }
  const N = B3.league.pnorm, dens = (x) => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  let buf = [], at = 0;
  const res = B3.pitch.resolve;
  B3.pitch.resolve = function (g, pitch, swing) {
    const side = g.teams[g.half], id = side.lineup[side.spot];
    buf.push({ b: id, v: pitch.speed, hx: pitch.hx, vz: pitch.vz });
    if (swing.swing) {
      const S = B3.tune.SWING, e = B3.pitch.expect(g, pitch), short = g.strikes >= 2 ? S.twoStrike[0] : g.strikes === 1 ? S.oneStrike : S.noStrike;
      const v = swing.timing / S.missMs, R = S.radius * B3.tune.TYPE[pitch.type].reach * Math.max(0, 1 - S.timeRadius * v * v), sd = e.sd * short, Z = B3.data.ZONE;
      const h = (pitch.z - (Z.bottom + 0.121)) / (Z.top - Z.bottom - 0.242), inn = (e.bats === 'R' ? -pitch.x : pitch.x) > 0;
      const slow = !['FF', 'SI', 'FC'].includes(pitch.type), c = cells[(slow ? 6 : 0) + (h > 0.66 ? 0 : h >= 0.33 ? 2 : 4) + (inn ? 0 : 1)], K = side.inp[id].bat.launchK, F = R * 0.5;
      c.n++;
      const prob = (m) => (Math.abs(v) > 1 ? 1 : 1 - (N((R - m) / sd) - N((-R - m) / sd)));
      // the other way: the *where* spread x e^(t x feet above Z0), so wider up and tighter down, the league's middle left alone
      TIL.forEach((t, i) => { const k = sd * Math.exp(t * (pitch.z - Z0)); c.spread[i] += Math.abs(v) > 1 ? 1 : 1 - (N((R - e.mean) / k) - N((-R - e.mean) / k)); c.fairT[i] += N((F - e.mean) / k) - N((-F - e.mean) / k); });
      DEL.forEach((d, i) => {
        const m = e.mean + d, a = (-F - m) / sd, b = (F - m) / sd, w = N(b) - N(a);
        c.p[i] += prob(m); c.slope[i] += prob(e.mean + d * (pitch.z - 2.55)); c.fair[i] += w; c.lift[i] += -K * (m * w + sd * (dens(a) - dens(b)));
      });
    }
    return res.apply(this, arguments);
  };
  const sim = B3.game.sim;
  B3.game.sim = function () { buf = []; at = 0; for (const k of ['s9', 'q9', 's12']) if (B3[k]) B3[k] = []; return sim.apply(this, arguments); };
  return (e) => { let j = at; while (j < buf.length && !(buf[j].b === e.b && buf[j].v === e.v)) j++; if (j >= buf.length || j - at > 5) { bad++; return {}; } at = j + 1; return { pfx_x: buf[j].hx / 12, pfx_z: buf[j].vz / 12 }; };
}
engine.exportSeasons({ seasons: 1, seed, out, say: console.log, hook });
fs.writeFileSync(path.join(out, 'arith.json'), JSON.stringify({ seed, lev: path.basename(lev), DEL, TIL, cells, bad }));
console.log('unmatched ' + bad);
