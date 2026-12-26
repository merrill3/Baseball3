// 4b10c on paper (4b10b's paper.js, with our hitters' choice and our umpire's call on each pitch): pitches through the real aim (B3.manager.cpu.pitch) and B3.pitch.throw, our league's pitchers, MLB's mix of type, count and side; no games.
//   LEVERS="$(cat ARM.json)" node paper10c.js MIX.tsv ECACHE N OUT.tsv.gz SEED      MIX: t c same p_throws share (mix.py); ECACHE: a season's export, for who throws how much
const fs = require('fs'), path = require('path'), zlib = require('zlib'), { loadCore } = require('../../load'), B3 = loadCore(); require('../r24arch/tweak.js')(B3);
const [mixF, ec, N, out, seed] = process.argv.slice(2), P = JSON.parse(fs.readFileSync(ec + '/players-2027.json')).players, R = B3.rng.create(seed);
const mix = fs.readFileSync(mixF, 'utf8').trim().split('\n').slice(1).map((l) => l.split('\t')), cum = []; let s = 0; for (const m of mix) cum.push(s += +m[4]);
const use = {}; for (const l of fs.readFileSync(path.join(ec, 'use.tsv'), 'utf8').trim().split('\n').slice(1)) { const [p, t, n] = l.split('\t'), id = P['p' + p] ? 'p' + p : p, h = P[id].throws; ((use[t + h] = use[t + h] || { id: [], c: [], s: 0 })).id.push(id); use[t + h].c.push(use[t + h].s += +n); }
const pick = (c, x) => { let a = 0, b = c.length - 1; while (a < b) { const m = (a + b) >> 1; if (c[m] > x) b = m; else a = m + 1; } return a; };
const seen = {}; for (const l of fs.readFileSync(path.join(ec, 'bats.tsv'), 'utf8').trim().split('\n')) { const [b, k] = l.split('\t'); seen[b] = +k; }
const inp = {}, get = (id) => inp[id] || (inp[id] = B3.ratings.inputs(Object.assign({ id: id }, P[id]))), bats = Object.keys(P).filter((id) => !(P[id].pitches && P[id].pitches.length)), cat = bats.find((id) => P[id].pos === 'C') || bats[0];
const hit = bats.filter((id) => seen[id.replace(/\D/g, '')]), hc = []; let hs = 0; for (const id of hit) hc.push(hs += seen[id.replace(/\D/g, '')]);
const g = { half: 0, rng: R, bases: [null, null, null], outs: 0, balls: 0, strikes: 0, inning: 1, teams: [{ lineup: ['b'], spot: 0, inp: {} }, { inp: {}, live: {}, byPos: { C: cat }, used: [] }] };
g.teams[1].inp[cat] = get(cat); const L = ['pitcher\tpitch_type\tplate_x\tplate_z\tballs\tstrikes\tstand\tp_throws\tarm_angle\tsdr\tbatter\trelease_speed\trelease_extension\tpfx_x\tpfx_z\tread\tmove\tdescription\tcalled'];
for (let i = 0; i < +N; i++) {
  const m = mix[pick(cum, R.next() * s)], u = use[m[0] + m[3]]; if (!u) continue; const id = u.id[pick(u.c, R.next() * u.s)], p = get(id), c = +m[1], stand = m[2] === '1' ? m[3] : m[3] === 'R' ? 'L' : 'R', f = g.teams[1], h = hit[pick(hc, R.next() * hs)];
  g.teams[0].inp.b = Object.assign({}, get(h), { bats: stand }); f.pitcher = id; f.used[0] = id; f.inp[id] = p; f.live = { [id]: { pitches: Math.floor(R.next() * p.pit.stamina), seen: {}, day: 0 } };
  g.balls = Math.floor(c / 10); g.strikes = c % 10; const d = { side: 1, pitcher: id, balls: g.balls, strikes: g.strikes, pitches: [m[0]] }, q = B3.pitch.throw(g, B3.manager.cpu.pitch(d, g));
  g.pitch = q; const sw = B3.manager.cpu.swing({ side: 0, batter: 'b', balls: g.balls, strikes: g.strikes }, g).swing;
  L.push([id.replace(/\D/g, ''), m[0], q.x.toFixed(4), q.z.toFixed(4), g.balls, g.strikes, stand, m[3], p.pit.armAngle.toFixed(1), (p.pit.commandSd / B3.tune.PIT.commandSd).toFixed(4), h.replace(/\D/g, ''), q.speed, q.ext.toFixed(2), (q.hx / 12).toFixed(4), (q.vz / 12).toFixed(4), q.read ? 1 : 0, q.move.toFixed(3), sw ? 'foul' : 'ball', B3.pitch.call(g, q) === 'C' ? 1 : 0].join('\t'));
}
fs.writeFileSync(out, zlib.gzipSync(L.join('\n') + '\n', { level: 1 }));
