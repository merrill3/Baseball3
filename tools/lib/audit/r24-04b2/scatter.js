// The engine's own aim and scatter, cell by cell, with no game played (fork.md 4).
//   node scatter.js ROOT OUT.json [--league=SEED] [--each=N] [--levers='{"CPU.pitch.zone":[...]}']
// Every pitcher of one generated league stands on the mound in made-up moments (count and side by CPU.pitch.moments, runners and times through the order
// by their league shares, his pitches so far spread over his outing); B3.manager.cpu.pitch aims, B3.pitch.throw throws, and the place is read. Nobody swings.
'use strict';
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[2]), out = process.argv[3], opt = {};
for (const x of process.argv.slice(4)) { const i = x.indexOf('='); opt[x.slice(2, i)] = x.slice(i + 1); }
const { loadCore } = require(path.join(root, 'tools/lib/load.js')), B3 = loadCore(), lev = JSON.parse(opt.levers || '{}');
for (const k in lev) { const p = k.split('.'), last = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[last] = lev[k]; }
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], Z = B3.data.ZONE, R = 1.45 / 12, BOT = Z.bottom + R, TOP = Z.top - R, MID = (Z.top + Z.bottom) / 2, HALF = (Z.top - Z.bottom) / 2;
const M = B3.tune.CPU.pitch.moments, each = +(opt.each || 2000), K = ['n', 'x', 'h', 'heart', 'shIn', 'shOut', 'chase', 'waste', 'aimIn', 'inIn', 'offIn', 'xx', 'hh', 'ax', 'ah', 'arm', 'lowH'];
const B5 = ['heart', 'shIn', 'shOut', 'chase', 'waste'], zero = (n) => Array.from({ length: n }, () => Object.fromEntries(K.map((k) => [k, 0])));
const cells = zero(80), behind = zero(8), byCount = zero(12), byType = zero(8), zoneH = Array.from({ length: 8 }, () => [0, 0]), sds = {}, bandZ = Array.from({ length: 8 }, () => B5.map(() => [0, 0]));
const group = (b, s) => (s === 2 ? 3 : b === 3 && s === 0 ? 4 : s > b ? 0 : s === b ? 1 : 2);
const rng = B3.rng.create('aim:' + (opt.league || 104)), L = B3.league.create(String(opt.league || 104)), teams = L.teams || L.list;
const pick = []; { let c = 0; for (let s = 0; s < 2; s++) for (let i = 0; i < 12; i++) pick.push([c += M.counts[s][i], s, i]); for (const p of pick) p[0] /= c; }
function add(o, w, x, h, b, inn, a) { o.n += w; o.x += w * x; o.h += w * h; o[b] += w; if (a.in) { o.aimIn += w; if (inn) o.inIn += w; } else if (inn) o.offIn += w; o.xx += w * x * x; o.hh += w * h * h; o.ax += w * a.x; o.ah += w * a.h; if (x > 0) o.arm += w; if (h < .5) o.lowH += w; }
teams.forEach((tm, ti) => {
  const foe = teams[(ti + 1) % teams.length], done = {};
  for (let n = 0; n < 5; n++) {
    const g = B3.game.create({ away: B3.league.gameTeam(foe, 0), home: B3.league.gameTeam(tm, n), rng, park: null }), F = g.teams[1], B = g.teams[0], sp = F.pitcher;
    const pen = n === 0 ? F.bullpen.slice() : [], ids = [sp].concat(pen), live0 = F.live[sp];
    for (const id of ids) {
      if (done[id] || !F.inp[id]) continue; done[id] = 1;
      const start = id === sp, w = (start ? 0.594 / 5 : 0.406 / Math.max(1, pen.length)), pit = F.inp[id].pit, throws = F.inp[id].throws;
      F.pitcher = id; F.used[0] = start ? id : '-'; F.live[id] = F.live[id] || Object.assign({}, live0);
      const types = F.players[id].pitches.slice(), bid = B.lineup[B.spot]; g.half = 0;
      for (let k = 0; k < each; k++) {
        const u = rng.next ? rng.next() : rng.range(0, 1), q = pick.find((p) => u <= p[0]) || pick[23], c = q[2], b = (c / 3) | 0, s = c % 3;
        B.inp[bid].bats = q[1] ? (throws === 'L' ? 'R' : 'L') : throws;
        g.balls = b; g.strikes = s; g.bases[1] = rng.chance(M.runners) ? 'r' : null; F.live[id].pitches = rng.range(0, 1.05) * pit.stamina;
        const v = rng.range(0, 1), seen = start ? (v < M.times[0] ? 0 : v < M.times[0] + M.times[1] ? 1 : 2) : 0; F.live[id].seen = { [bid]: seen };
        const a = B3.manager.cpu.pitch({ side: 1, pitcher: id, pitches: types, balls: b, strikes: s, bullpen: [] }, g), p = B3.pitch.throw(g, a), arm = throws === 'L' ? 12 : -12;
        const t = T.indexOf(a.type), uu = Math.max(Math.abs(p.x) / Z.halfWidth, Math.abs(p.z - MID) / HALF), bd = uu <= .67 ? 'heart' : uu <= 1 ? 'shIn' : uu <= 1.33 ? 'shOut' : uu <= 2 ? 'chase' : 'waste', inn = uu <= 1;
        const tg = { in: B3.data.inZone(a.x, a.z), x: arm * a.x, h: (a.z - BOT) / (TOP - BOT) }, x = arm * p.x, h = (p.z - BOT) / (TOP - BOT);
        for (const o of [cells[t * 10 + q[1] * 5 + group(b, s)], byCount[c], byType[t]].concat(b > s ? [behind[t]] : [])) add(o, w, x, h, bd, inn, tg);
        { const q5 = bandZ[t][B5.indexOf(bd)]; q5[0] += w; q5[1] += w * p.z; }
        if (inn) { zoneH[t][0] += w; zoneH[t][1] += w * p.z; }
        const e = Math.hypot(p.x - a.x, p.z - a.z); const key = Math.round(100 * pit.commandSd); sds[key] = sds[key] || [0, 0]; sds[key][0] += w; sds[key][1] += w * e * e / 2;
      }
    }
  }
});
const fin = (o) => { const r = { n: o.n }; for (const k of ['x', 'h', 'ax', 'ah']) r[k] = o[k] / o.n; for (const k of ['heart', 'shIn', 'shOut', 'chase', 'waste', 'aimIn', 'arm', 'lowH']) r[k] = 100 * o[k] / o.n; r.zone = r.heart + r.shIn; r.cw = r.chase + r.waste; r.keep = 100 * o.inIn / o.aimIn; r.back = 100 * o.offIn / (o.n - o.aimIn); r.sd_x = Math.sqrt(o.xx / o.n - r.x ** 2); r.sd_h = Math.sqrt(o.hh / o.n - r.h ** 2); return r; };
const sum = (l) => l.reduce((a, o) => { for (const k of K) a[k] += o[k]; return a; }, zero(1)[0]);
const res = { cells: cells.map(fin), behind: behind.map(fin), behindAll: fin(sum(behind)), byCount: byCount.map(fin), byType: byType.map(fin), all: fin(sum(byType)), bandZ, zoneHeight: zoneH.map((a) => a[1] / a[0]), scatter: Object.entries(sds).map(([k, v]) => [k / 100, v[0], Math.sqrt(v[1] / v[0])]).sort((a, b) => a[0] - b[0]) };
if (out !== '-') fs.writeFileSync(out, JSON.stringify(res)); console.log(path.basename(out), 'zone', res.all.zone.toFixed(2), 'keep', res.all.keep.toFixed(1), 'behind', res.behindAll.zone.toFixed(2), 'keep', res.behindAll.keep.toFixed(1));
