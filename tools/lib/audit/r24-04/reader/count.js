// The second reader's own count (state.md 473), without rule/choice.js: a season of a salted copy, every pitch read from the game's own log and state.
//   node count.js SEED COPY OUT   writes OUT.bin (10 bytes a pitch) and OUT.json (pitchers; the choice's weights worked out again here against what was thrown)
// bytes: pitcher lo, hi; type; side (0 same hand); balls x 3 + strikes; 0 empty, 1 first only, 2 second or third; time through (0: not the game's first pitcher); zone; swing + 2 whiff; 1 if the last pitch of a walk
'use strict';
const fs = require('fs'), path = require('path'), [seed, root, out] = process.argv.slice(2), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
if (process.env.READER_TWEAK) module.exports = (B3) => { B3.SALT = process.env.SALT; if (B3.tune.moveClear) B3.tune.moveClear(); };
else {
  process.env.READER_TWEAK = 1; process.env.SALT = seed + '-'; process.env.B3_TWEAK = __filename; delete require.cache[__filename];
  const B3 = require(path.resolve(root, 'tools/lib/load.js')).loadCore(), L = B3.league.create(+seed), S = B3.season.create(L, { user: null }), P = B3.tune.CPU.pitch, build = !!P.mix;
  const ids = {}, pit = [], rec = [], chk = {}, thr = B3.pitch.throw, sim = B3.game.sim; let cur = [], odd = 0;
  B3.pitch.throw = function (g) { const x = thr.apply(this, arguments), f = g.teams[1 - g.half], m = g.teams[g.half], bid = m.lineup[m.spot]; cur.push({ on: g.bases[1] || g.bases[2] ? 2 : g.bases[0] ? 1 : 0, z: x.zone ? 1 : 0, p: f.pitcher, side: 1 - g.half, bh: m.players[bid].bats, ph: f.players[f.pitcher].throws, in: f.inp[f.pitcher].pit, own: f.players[f.pitcher] }); return x; };
  B3.game.sim = function (o) {
    cur = []; const g = sim.apply(this, arguments); if (o.type !== 'regular') return g;
    const first = {}, met = {}; let j = 0;
    g.log.forEach((e, i) => {
      if (e.e === 'pa') { const k = e.p + '|' + e.b; met[k] = (met[k] || 0) + 1; return; }
      if (e.e !== 'pitch') return; const c = cur[j++]; if (c.p !== e.p) odd++;
      if (first[c.side] === undefined) first[c.side] = e.p;
      if (ids[e.p] === undefined) { ids[e.p] = pit.length; pit.push({ id: e.p, throws: c.ph, relief: !!c.in.relief, role: c.own.role, best: c.in.putAway }); }
      const [b, s] = e.c.split('-').map(Number), n = met[e.p + '|' + e.b] || 0, tto = first[c.side] === e.p ? Math.min(3, n + 1) : 0, other = c.bh === 'S' ? 1 : c.bh === c.ph ? 0 : 1, t = T.indexOf(e.t), next = g.log[i + 1];
      rec.push(Buffer.from([ids[e.p] & 255, ids[e.p] >> 8, t, other, b * 3 + s, c.on, tto, c.z, (e.r === 'S' || e.r === 'F' || e.r === 'X' ? 1 : 0) + (e.r === 'S' ? 2 : 0), next && next.e === 'pa' && next.res === 'BB' ? 1 : 0]));
      if (build) { // the weights again, from the numbers in tune.js, never calling pitchWeight
        let sum = 0; const w = c.own.pitches.map((y) => { const L_ = B3.ratings.usePull(y, B3.tune.moveExpect(y, c.in.q[y] || 0, c.in.spin, c.in.resid[y]), c.in.resid[y] && c.in.resid[y].u), fb = 'FF SI FC'.includes(y); let v = P.use[y] * L_ * P.mix[y][other][b * 3 + s]; if (c.own.role !== 'SP') v *= P.relief[y]; if (s === 2 && y === c.in.putAway) v *= P.putAway[1]; if (fb && c.on === 2) v *= P.runners; if (fb && tto) v *= P.times[tto - 1]; if (!(v > 0) || !isFinite(v)) throw new Error('weight ' + y + ' ' + v); sum += v; return v; });
        c.own.pitches.forEach((y, k) => { const p = w[k] / sum; for (const q of [y + '|' + other + '|' + e.c, y + '|on' + c.on, y + '|tto' + tto, y + '|' + (c.own.role === 'SP' ? 'SP' : 'RP') + (tto ? ' first' : ''), 'hand' + c.ph + '|bats' + c.bh + '|' + y, 'best|' + (y === c.in.putAway) + '|' + (s === 2)]) { const a = chk[q] || (chk[q] = [0, 0, 0]); a[0] += y === e.t ? 1 : 0; a[1] += p; a[2] += p * (1 - p); } });
      }
    });
    if (j !== cur.length) odd++; cur = []; return g;
  };
  B3.season.sim(L, S, { to: S.days });
  const z = Object.entries(chk).filter((x) => x[1][2] > 5).map(([k, a]) => [k, (a[0] - a[1]) / Math.sqrt(a[2])]);
  fs.writeFileSync(out + '.bin', Buffer.concat(rec)); fs.writeFileSync(out + '.json', JSON.stringify({ seed, build, odd, pit }));
  console.log(out, rec.length + ' pitches, ' + odd + ' out of step' + (build ? '; thrown less expected over ' + z.length + ' groups, in SDs: SD ' + Math.sqrt(z.reduce((s, x) => s + x[1] * x[1], 0) / z.length).toFixed(2) + ', largest ' + z.sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])).slice(0, 3).map((x) => x[0] + ' ' + x[1].toFixed(1)).join('; ') : ''));
}
