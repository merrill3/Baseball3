// R2.4a's measuring pass, the replay (fork.md section 4): a league's own changeup pitchers throw the same changeups hung and sharp, everything else and
// the random numbers equal. One season's league; the pitchers are H-SEED.json's and NAME-SEED.json's with 200+ changeups (their counts are the weights).
// LEVERS=... BLIND=1 SALT=SEED- node replay.js REPO_ROOT SEED DIR NAME REPS [full]   -> JSON {id: {n: {H, NAME}, hung: [...], sharp: [...]}}, summed over REPS
'use strict';
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[2]), [, , , seed, dir, name, reps, mode] = process.argv, R = +reps;
process.env.B3_TWEAK = path.join(__dirname, 'tweak3.js');
const B3 = require(path.join(root, 'tools/lib/load.js')).loadCore(), { averagePair } = require(path.join(root, 'tools/lib/testteams.js')), T = B3.tune;
const J = JSON.parse(fs.readFileSync(path.join(root, 'tools/lib/audit/r21f-targets.json'), 'utf8')), RV = J.rv['2025'], K = J.line.CH;
const rd = (n) => JSON.parse(fs.readFileSync(`${dir}/${n}-${seed}.json`, 'utf8'));
const own = rd('H'), TAB = JSON.parse(fs.readFileSync(`${dir}/bip.json`, 'utf8'));
const W = {}, add = (j, k) => { for (const u of j.units) if (u.t === 'CH' && u.n >= J.minHanger) (W[u.id.split(':')[1]] = W[u.id.split(':')[1]] || {})[k] = u.n; };
add(own, 'H'); if (name !== 'H' && fs.existsSync(`${dir}/${name}-${seed}.json`)) add(rd(name), 'X');
const L = B3.league.create(String(seed)), P = {};
const walk = (o, d) => { if (!o || typeof o !== 'object' || d > 6) return; if (o.id !== undefined && o.pitches && W[o.id] && !P[o.id]) { P[o.id] = o; return; } for (const k in o) walk(o[k], d + 1); };
walk(L, 0);
// The scatter: the engine's own pairs, the lowest tenth along the gate's line (hung) and each one's mirror (sharp: the highest tenth).
const S = T.MOVE.scatter.CH, zr = B3.rng.create('scatter'), pool = Array.from({ length: 20000 }, () => [zr.normal(0, 1), zr.normal(0, 1)]);
const line = ([a, b]) => S.v * a * K.dv + S.h * (S.r * a + Math.sqrt(1 - S.r * S.r) * b) * K.dh, low = pool.slice().sort((a, b) => line(a) - line(b)).slice(0, 2000);
const t = averagePair(), g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('replay') })), cpu = B3.manager.cpu;
const bat = g.teams[g.half].inp[g.teams[g.half].lineup[g.teams[g.half].spot]], fld = g.teams[1 - g.half], keep = fld.inp[fld.pitcher], logs = { R: [], L: [] };
for (const x of own.log) logs[x[4]].push(x);
const NR = B3.rng.create('x').constructor, forced = (seedText, z) => { const r = B3.rng.create(seedText); if (!z) return r; const f = r.normal; let c = 0; r.normal = function (m, sd) { const v = f.call(this, m, sd); c++; return c === 4 ? (m || 0) + (sd === undefined ? 1 : sd) * z[0] : c === 5 ? (m || 0) + (sd === undefined ? 1 : sd) * z[1] : v; }; return r; };
const value = (c, ev, la) => { const p = TAB[Math.max(0, Math.min(39, Math.floor(ev / 3)))][Math.max(0, Math.min(35, Math.floor((la + 90) / 5)))]; let v = 0; for (const k in p) v += p[k] * (RV[c][k] === undefined ? RV['2-1'][k] : RV[c][k]); return v; };
// sums: n, runs, balls, called strikes, whiffs, fouls, in play, runs in play, swings off the plate, 95+ mph, inches on the line
const out = {}, IX = { B: 2, C: 3, S: 4, F: 5, X: 6 };
for (const id of Object.keys(W).sort()) {
  const p = P[id]; if (!p) { out[id] = { w: W[id], missing: 1 }; continue; }
  const inp = B3.ratings.inputs(p); fld.inp[fld.pitcher] = Object.assign({}, keep, { pit: Object.assign({}, inp.pit, { commandSd: 0 }), throws: p.throws || inp.throws });
  const o = out[id] = { w: W[id], mz: inp.pit.mz ? inp.pit.mz.CH : 0, sum: mode ? [Array(11).fill(0)] : [Array(11).fill(0), Array(11).fill(0)] }, lg = logs[inp.throws || p.throws];
  for (let i = 0; i < R; i++) {
    const key = seed + id + i, pk = B3.rng.create('p' + key), [c, x, z, stand] = lg[pk.int(lg.length)], q = low[pk.int(low.length)];
    bat.bats = stand; g.balls = +c[0]; g.strikes = +c[2];
    for (let h = 0; h < o.sum.length; h++) {
      g.rng = forced('t' + key, mode ? null : h ? [-q[0], -q[1]] : q); g.pitch = B3.pitch.throw(g, { type: 'CH', x, z });
      g.rng = B3.rng.create('s' + key); const a = cpu.swing({ kind: 'swing', side: g.half, batter: g.teams[g.half].lineup[g.teams[g.half].spot], balls: g.balls, strikes: g.strikes, pitch: g.pitch }, g);
      g.rng = B3.rng.create('r' + key); const r = B3.pitch.resolve(g, g.pitch, a), s = o.sum[h];
      s[0]++; if (IX[r.r]) s[IX[r.r]]++;
      const v = r.r === 'X' ? value(c, r.contact.ev, r.contact.la) : RV[c][r.r] === undefined ? RV['2-1'][r.r] : RV[c][r.r]; s[1] += v; if (r.r === 'X') { s[7] += v; if (r.contact.ev >= 95) s[9]++; }
      if (a.swing && !g.pitch.zone) s[8]++; s[10] += g.pitch.vz * K.dv - g.pitch.hx * (g.pitch.throws === 'L' ? -1 : 1) * K.dh;
    }
  }
}
process.stdout.write(JSON.stringify(out));
