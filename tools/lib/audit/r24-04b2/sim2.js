// reader/sim.js with the waste share (over 2) added.
// The reader's own arithmetic: the engine's cpu.pitch picks type and target; the landing is worked out exactly from the scatter (normal, both axes), not thrown.
//   node sim.js ROOT LEVERS.json LEAGUE EACH OUT.json      No game is played and nobody swings.
// By cell and by the pitcher's scatter (sharp, middle, wild thirds of pitches): place, height, zone %, chase + waste, aimed in, landing in; hit-batter chance; a 5 x 5 map.
'use strict';
const fs = require('fs'), path = require('path'), [root, levf, league, each, out] = process.argv.slice(2);
const B3 = require(path.resolve(root, 'tools/lib/load.js')).loadCore(), lev = JSON.parse(fs.readFileSync(levf)), U = B3.tune;
for (const k in lev) { const p = k.split('.'), l = p.pop(); let o = U; for (const x of p) o = o[x]; o[l] = lev[k]; }
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], Z = B3.data.ZONE, r = 1.45 / 12, W = Z.halfWidth, H = (Z.top - Z.bottom) / 2, M = (Z.top + Z.bottom) / 2, B = Z.bottom + r, HT = 2 * H - 2 * r;
const erf = (x) => { const t = 1 / (1 + .3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-x * x); return x < 0 ? -y : y; };
const F = (x) => .5 * (1 + erf(x / Math.SQRT2)), P = (m, sd, lo, hi) => F((hi - m) / sd) - F((lo - m) / sd);
const rng = B3.rng.create('reader:' + league), L = B3.league.create(String(league)), teams = L.teams || L.list, mo = U.CPU.pitch.moments;
const cum = []; let c0 = 0; for (let s = 0; s < 2; s++) for (let i = 0; i < 12; i++) cum.push([c0 += mo.counts[s][i], s, i]);
const grp = (b, s) => (s === 2 ? 3 : b === 3 && s === 0 ? 4 : s > b ? 0 : s === b ? 1 : 2), pits = [];
teams.forEach((tm, ti) => { for (let n = 0; n < 5; n++) { const g = B3.game.create({ away: B3.league.gameTeam(teams[(ti + 1) % teams.length], 0), home: B3.league.gameTeam(tm, n), rng, park: null }), Q = g.teams[1];
  for (const id of n ? [Q.pitcher] : [Q.pitcher].concat(Q.bullpen)) pits.push({ g, id, st: id === Q.pitcher, sd: Q.inp[id].pit.commandSd, pen: Q.bullpen.length }); } });
const wt = (p) => (p.st ? .594 / 5 : .406 / p.pen), tot = pits.reduce((a, p) => a + wt(p), 0); pits.sort((a, b) => a.sd - b.sd); { let a = 0; for (const p of pits) { p.k = Math.min(2, Math.floor(3 * (a + wt(p) / 2) / tot)); a += wt(p); } }
const F0 = ['n', 'x', 'h', 'zone', 'cw', 'aimIn', 'inIn', 'hbp', 'n2', 'sd', 'heart', 'ws'], mk = () => { const o = {}; for (const k of F0) o[k] = 0; return o; };
const cells = Array.from({ length: 3 }, () => Array.from({ length: 80 }, mk)), cnt = Array.from({ length: 3 }, () => Array.from({ length: 12 }, mk)), beh = Array.from({ length: 3 }, () => Array.from({ length: 8 }, mk)), map = Array.from({ length: 80 }, () => new Array(25).fill(0));
const cut = [-99, -1, -1 / 3, 1 / 3, 1, 99], branch = {}, hb = U.PITCH.hbp;
for (const p of pits) { const g = p.g, Q = g.teams[1], O = g.teams[0], id = p.id, pit = Q.inp[id].pit, th = Q.inp[id].throws, bid = O.lineup[O.spot], w = wt(p), live0 = Q.live[id] || Object.assign({}, Q.live[Q.pitcher]); g.half = 0; Q.pitcher = id; Q.used[0] = p.st ? id : '-'; Q.live[id] = live0;
  for (let k = 0; k < +each; k++) {
    const u = rng.range(0, 1) * c0, q = cum.find((v) => u <= v[0]) || cum[23], b = (q[2] / 3) | 0, s = q[2] % 3; O.inp[bid].bats = q[1] ? (th === 'L' ? 'R' : 'L') : th; g.balls = b; g.strikes = s; g.bases[1] = rng.chance(mo.runners) ? 'r' : null;
    const load = rng.range(0, 1.05); Q.live[id].pitches = load * pit.stamina; const v = rng.range(0, 1); Q.live[id].seen = { [bid]: p.st ? (v < mo.times[0] ? 0 : v < mo.times[0] + mo.times[1] ? 1 : 2) : 0 };
    const a = B3.manager.cpu.pitch({ side: 1, pitcher: id, pitches: Q.players[id].pitches.slice(), balls: b, strikes: s, bullpen: [] }, g), fd = U.PITCH.fade, d = fd.points * load ** fd.power + fd.past * Math.max(0, load - 1) ** 2, sd = pit.commandSd * Math.exp(fd.command * d);
    const wi = U.PITCH.wild, pw = sd > U.PIT.commandSd ? Math.min(wi.max, wi.share * (sd / U.PIT.commandSd - 1) ** wi.power) : 0, mix = pw > 0 ? [[1 - pw, sd], [pw, sd * wi.size]] : [[1, sd]], box = (m) => mix.reduce((t, e) => t + e[0] * P(a.x, e[1], -m * W, m * W) * P(a.z, e[1], M - m * H, M + m * H), 0);
    const t = T.indexOf(a.type), arm = th === 'L' ? 1 : -1, zn = box(1), cw = 1 - box(1.33), ht = box(.67), inn = B3.data.inZone(a.x, a.z), bi = O.inp[bid].bats === 'R' ? -1 : 1; let hit = 0; // hit-batter chance if taken
    for (const e of mix) for (let i = 0; i < 24; i++) { const y = W + .05 + i * .1, dens = P(bi * a.x, e[1], W + i * .1, W + (i + 1) * .1); if (dens < 1e-7) continue; const lo = F((hb.lowZ - a.z) / e[1]), hi = 1 - F((hb.highZ - a.z) / e[1]), f = (q) => 1 / (1 + Math.exp(-(hb.base + hb.perFt * y + q))); hit += e[0] * dens * (lo * f(hb.low) + hi * f(hb.high) + (1 - lo - hi) * f(0)); }
    const ci = t * 10 + q[1] * 5 + grp(b, s); for (const o of [cells[p.k][ci], cnt[p.k][q[2]]].concat(b > s ? [beh[p.k][t]] : [])) { o.n += w; o.x += w * 12 * arm * a.x; o.h += w * (a.z - B) / HT; o.zone += w * zn; o.cw += w * cw; o.ws += w * (1 - box(2)); o.heart += w * ht; o.hbp += w * hit; o.sd += w * sd; if (inn) { o.aimIn += w; o.inIn += w * zn; } }
    for (const e of mix) for (let i = 0; i < 5; i++) { const px = P(arm * a.x / W, e[1] / W, cut[i], cut[i + 1]); for (let j = 0; j < 5; j++) map[ci][i * 5 + j] += w * e[0] * px * P((a.z - M) / H, e[1] / H, cut[j], cut[j + 1]); }
    const off = Math.max(Math.abs(a.x) - W, Z.bottom - a.z, a.z - Z.top), nm = inn ? 'zone' : (Math.abs(a.x) > W ? (arm * a.x > 0 ? 'arm side' : 'glove side') : a.z > M ? 'high' : 'low') + (off > .9 ? ', far off' : ''); const key = T[t] + ' ' + (q[1] ? 'opp' : 'same') + (s === 2 ? ' 2K ' : ' ') + nm; branch[key] = (branch[key] || 0) + w;
  } }
fs.writeFileSync(out, JSON.stringify({ cells, cnt, beh, map, branch }));
