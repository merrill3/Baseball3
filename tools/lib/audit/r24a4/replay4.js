// R2.4a's last reach check, the replay for every type's level (fork.md section 2): one league's pitchers throw each type in proportion to what they threw
// in the season file, at the head's logged counts and spots, fresh, to an average hitter; the engine's own scatter.
// LEVERS=... SALT=SEED- node replay4.js REPO_ROOT SEED LOG.json UNITS.json THROWS [TYPES]   -> JSON {type: [throws, whiffs, swings]}
'use strict';
const fs = require('fs'), path = require('path'), [, , rootArg, seed, logF, unitF, N, only] = process.argv, root = path.resolve(rootArg);
process.env.B3_TWEAK = path.join(__dirname, '../r24a2/tweak.js');
const B3 = require(path.join(root, 'tools/lib/load.js')).loadCore(), { averagePair } = require(path.join(root, 'tools/lib/testteams.js'));
const LOG = JSON.parse(fs.readFileSync(logF, 'utf8')), U = JSON.parse(fs.readFileSync(unitF, 'utf8')).units, L = B3.league.create(String(seed)), P = {};
for (const t of L.teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) P[p.id] = p;
const g = B3.game.create(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create('replay') })), cpu = B3.manager.cpu, side = g.half;
const bid = g.teams[side].lineup[g.teams[side].spot], bat = g.teams[side].inp[bid], fld = g.teams[1 - side], keep = fld.inp[fld.pitcher], out = {}, inp = {};
let miss = 0;
for (const type of (only ? only.split(',') : ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'])) {
  const u = U.filter((x) => x.t === type), tot = u.reduce((s, x) => s + x.n, 0), o = out[type] = [0, 0, 0], lg = { R: [], L: [] };
  for (const x of LOG[type]) lg[x[4]].push(x);
  for (const x of u) {
    const id = x.id.split(':')[1], p = P[id]; if (!p) { miss += x.n; continue; } // signed during the season: not in the league at its start
    const I = inp[id] || (inp[id] = B3.ratings.inputs(p)), hand = I.throws || p.throws, want = N * x.n / tot, n = Math.max(1, Math.round(want)), w = want / n, l = lg[hand];
    fld.inp[fld.pitcher] = Object.assign({}, keep, { pit: Object.assign({}, I.pit, { commandSd: 0 }), throws: hand });
    for (let i = 0; i < n; i++) {
      const key = seed + type + id + ':' + i, [c, px, z, stand] = l[B3.rng.create('p' + key).int(l.length)];
      bat.bats = stand; g.balls = +c[0]; g.strikes = +c[2];
      g.rng = B3.rng.create('t' + key); g.pitch = B3.pitch.throw(g, { type: type, x: px, z: z });
      g.rng = B3.rng.create('s' + key); const a = cpu.swing({ kind: 'swing', side: side, batter: bid, balls: g.balls, strikes: g.strikes, pitch: g.pitch }, g);
      g.rng = B3.rng.create('r' + key); const r = B3.pitch.resolve(g, g.pitch, a).r;
      o[0] += w; if (r === 'S') o[1] += w; if (r === 'S' || r === 'F' || r === 'X') o[2] += w;
    }
  }
}
out.missing = miss; process.stdout.write(JSON.stringify(out));
