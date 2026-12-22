// R2.4a, the re-run, gate 5's direction (fork.md section 4): each type at Mastery 70 against 40 with that type's mIn at 0 (equal movement), the
// same targets and random numbers. LEVERS=... node direction.js REPO_ROOT [PITCHES]   -> whiffs a swing, %, and again with the scatter held equal
'use strict';
const path = require('path'), root = path.resolve(process.argv[2]), N = +(process.argv[3] || 12000);
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const B3 = require(path.join(root, 'tools/lib/load.js')).loadCore(), { averagePair } = require(path.join(root, 'tools/lib/testteams.js')), M = B3.tune.MOVE;
const run = (type, mastery, noScat) => {
  const t = averagePair(), p = t.home.players['HOM-SP'], out = [0, 0];
  if (!p.pitches.includes(type)) { p.pitches.push(type); p.arsenal[type] = Object.assign({}, p.arsenal.FF); }
  p.arsenal[type] = Object.assign({}, p.arsenal[type], { mastery });
  if (noScat) p.sim = Object.assign({}, p.sim, { pit: Object.assign({ scat: {} }, p.sim && p.sim.pit) });
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('direction') })), aim = B3.rng.create('aim ' + type), cpu = B3.manager.cpu;
  let ivb = 0;
  for (let i = 0; i < N; i++) {
    const target = { type, x: (aim.next() - 0.5) * 2, z: 1.4 + aim.next() * 2.2 };
    g.rng = B3.rng.create('d' + type + i); g.pitch = B3.pitch.throw(g, target); ivb += g.pitch.vz / N;
    const a = cpu.swing({ kind: 'swing', side: 0, batter: 'AWY-CF', balls: 1, strikes: 1, pitch: g.pitch }, g);
    if (a.swing) { out[0]++; const r = B3.pitch.resolve(g, g.pitch, a); if (r.r === 'S') out[1]++; run.last = r; }
    g.pitch = null;
  }
  return { w: 100 * out[1] / out[0], sw: out[0], ivb };
};
let ok = true;
for (const type of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) {
  const old = M.mIn[type]; M.mIn[type] = 0; B3.tune.moveClear();
  const [a, b, c, d] = [run(type, 40), run(type, 70), run(type, 40, true), run(type, 70, true)];
  M.mIn[type] = old; B3.tune.moveClear();
  if (!(b.w > a.w)) ok = false;
  console.log(type, `whiffs a swing 40: ${a.w.toFixed(2)}, 70: ${b.w.toFixed(2)} (${(b.w - a.w).toFixed(2)}, ${a.sw} swings) | ivb ${(b.ivb - a.ivb).toFixed(3)} in apart | scatter equal: ${(d.w - c.w).toFixed(2)}`, b.w > a.w ? 'pass' : 'MISS');
}
console.log(ok ? 'direction: pass' : 'direction: MISS', process.env.DBG ? JSON.stringify(run.last) : '');
