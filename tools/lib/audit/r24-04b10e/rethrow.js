// Every pitch of a played season thrown again at the same count, type and batter's side, with other levers: his places and his misses only (B3.manager.cpu.pitch's place and B3.pitch's miss), no games.
//   node rethrow.js SEASON_DIR OUT.f32 ARM.json [REPEATS]      OUT: rows of 8 float32: pitcher, game half (0 1), type, same side, count 0-11, x to his arm side, z, role (0 SP, 1 LR, 2 the rest)
const fs = require('fs'), zlib = require('zlib'), { loadCore } = require('../../load'), B3 = loadCore(), [dir, out, arm, rep] = process.argv.slice(2);
process.env.LEVERS = fs.readFileSync(arm, 'utf8'); require('../r24arch/tweak.js')(B3);
const P = JSON.parse(fs.readFileSync(dir + '/players-2027.json')).players, R = B3.rng.create('again:' + dir.split('-').pop()), T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], inp = {}, M = B3.tune.PITCH.miss, W = B3.tune.CPU.pitch.place, L = [];
const get = (n) => { const id = P['p' + n] ? 'p' + n : n; return inp[n] || (inp[n] = Object.assign({ role: P[id].role }, B3.ratings.inputs(Object.assign({ id: id }, P[id])))); };
for (const f of fs.readdirSync(dir).filter((f) => /^pitches-.*gz$/.test(f)).sort()) {
  const l = zlib.gunzipSync(fs.readFileSync(dir + '/' + f)).toString().split('\n'), h = l[0].split('\t'), k = {}; h.forEach((c, i) => { k[c] = i; });
  for (let i = 1; i < l.length; i++) {
    if (!l[i]) continue; const v = l[i].split('\t'), t = T.indexOf(v[k.pitch_type]); if (t < 0 || v[k.plate_x] === '') continue;
    const n = v[k.pitcher], p = get(n), side = v[k.stand] === v[k.p_throws] ? 0 : 1, c = 3 * v[k.balls] + Math.min(2, +v[k.strikes]), hand = { throws: 'R' };
    for (let j = 0; j < (+rep || 1); j++) { const a = B3.manager.placeOf(W, T[t], side, c, p.pit, hand, R), o = B3.pitch.missOf(R, M, T[t], p.pit, 3, 'R', c >= 9 ? 3 : 0); L.push(+n, +v[k.game_pk] % 2, t, 1 - side, c, -(a.x + o.x), a.z + o.z, p.role === 'SP' ? 0 : p.role === 'LR' ? 1 : 2); }
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(L).buffer));
