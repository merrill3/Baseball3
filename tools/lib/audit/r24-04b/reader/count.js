// The second reader's own count (state.md 476b), without rule/count.js or pitchladder.js: a season of a salted copy, read from the game's log and each throw's place.
//   node count.js SEED COPY OUT.json
// cells: "count", "count|type", "count|side", "count|command third", "count|aim third" -> [pitches, in the box (worked out here from x and z), balls, called, missed, fouls, in play, hit batters, swings in the box]
// pit: a pitcher: command rating, scatter, aim, starter's role, pitches, in the box, first pitches, first-pitch strikes, batters, walks, strikeouts, wOBA sum, home runs
'use strict';
const fs = require('fs'), path = require('path'), [seed, root, out] = process.argv.slice(2);
if (process.env.READER_TWEAK) module.exports = (B3) => { B3.SALT = process.env.SALT; if (B3.tune.moveClear) B3.tune.moveClear(); };
else {
  process.env.READER_TWEAK = 1; process.env.SALT = seed + '-'; process.env.B3_TWEAK = __filename; delete require.cache[__filename];
  const B3 = require(path.resolve(root, 'tools/lib/load.js')).loadCore(), L = B3.league.create(+seed), S = B3.season.create(L, { user: null });
  const thr = B3.pitch.throw, sim = B3.game.sim, W = { BB: 0.69, HBP: 0.72, '1B': 0.88, '2B': 1.25, '3B': 1.58, HR: 2.03 }, cells = {}, pit = {}, hz = {}, hx = {}, runs = [0, 0]; let cur = [], odd = 0, unlike = 0;
  B3.pitch.throw = function (g) { const x = thr.apply(this, arguments), f = g.teams[1 - g.half], m = g.teams[g.half]; cur.push({ x: x.x, z: x.z, zone: x.zone, p: f.pitcher, inp: f.inp[f.pitcher].pit, me: f.players[f.pitcher], bh: m.players[m.lineup[m.spot]].bats }); return x; };
  B3.game.sim = function (o) {
    cur = []; const g = sim.apply(this, arguments); if (o.type !== 'regular') return g; let j = 0;
    runs[0] += g.score[0] + g.score[1]; runs[1] += 2;
    g.log.forEach((e, i) => {
      if (e.e !== 'pitch') return; const c = cur[j++]; if (c.p !== e.p) { odd++; return; }
      const box = Math.abs(c.x) <= 0.83 && c.z >= 1.6 && c.z <= 3.5 ? 1 : 0; if (!!box !== !!c.zone) unlike++;
      const p = pit[e.p] || (pit[e.p] = { cmd: c.me.ratings.command, sd: c.inp.commandSd, aim: c.inp.aim || 0, sp: c.me.role === 'SP' ? 1 : 0, n: 0, z: 0, f: 0, fs: 0, bf: 0, bb: 0, k: 0, w: 0, hr: 0 });
      const side = c.bh === 'S' || c.bh !== c.me.throws ? 'opp' : 'same', r = 'BCSFXH'.indexOf(e.r === 'I' ? 'X' : e.r); if (r < 0) throw new Error('result ' + e.r);
      const sd = p.sd / B3.tune.PIT.commandSd, tc = sd < 0.9 ? 'sharp' : sd > 1.1 ? 'wild' : 'mid', ta = p.aim < -0.4 ? 'nibbler' : p.aim > 0.4 ? 'attacker' : 'balanced';
      for (const k of [e.c, e.c + '|' + e.t, e.c + '|' + side, e.c + '|' + tc, e.c + '|' + ta]) { const a = cells[k] || (cells[k] = [0, 0, 0, 0, 0, 0, 0, 0, 0]); a[0]++; a[1] += box; a[2 + r]++; if (box && r >= 2 && r <= 4) a[8]++; }
      const q = (c.z / 0.05 | 0), qx = (Math.abs(c.x) / 0.05 | 0); hz[q] = (hz[q] || 0) + 1; hx[qx] = (hx[qx] || 0) + 1;
      p.n++; p.z += box; if (e.c === '0-0') { p.f++; if (r !== 0 && r !== 5) p.fs++; }
      const pa = g.log[i + 1]; if (pa && pa.e === 'pa') { p.bf++; if (pa.res === 'BB') p.bb++; if (pa.res === 'K') p.k++; if (pa.res === 'HR') p.hr++; p.w += W[pa.res] || 0; }
    });
    if (j !== cur.length) odd++; cur = []; return g;
  };
  B3.season.sim(L, S, { to: S.days });
  fs.writeFileSync(out, JSON.stringify({ seed: +seed, odd, unlike, runs: runs[0] / runs[1], cells, pit: Object.values(pit), hz, hx })); console.log(out, 'odd', odd, 'box unlike the engine\'s', unlike);
}
