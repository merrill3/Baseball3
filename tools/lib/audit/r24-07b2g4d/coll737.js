// 7b2g4d (737): the bench. Calls the engine's own collision lines and its own place (see737.sh lifts them from the copy's pitch.js). IN: rows of rec737 (f32, 41 a row) as float32, + optional two columns beside: MLB less ours in bat speed and in climb at that ball's depth.
// node coll737.js IN.f32 MOVE.f32 OUT.f32   OUT: for each variant in turn, n launches, n exit speeds, n losses (1 - ev / (1.23 bat + .2116 pitch)).
const fs = require('fs'), R = '/root/w/rpt', [, , IN, MV, OUT] = process.argv, { loadCore } = require(R + '/tools/lib/load'); process.chdir(R);
process.env.LEVERS = fs.readFileSync('/home/user/Baseball3/tools/lib/audit/r24-07b2pt1/arms/joined.json', 'utf8');
const B3 = loadCore(); require(R + '/tools/lib/audit/r24arch/tweak.js')(B3);
const f32 = (f) => { const b = fs.readFileSync(f); return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
const d = f32(IN), mv = f32(MV), W = 41, n = d.length / W, S = B3.tune.SWING, TY = 'FF SI FC SL ST CU CH FS'.split(' ');
const H0 = S.hit, A0 = S.along, hands = Object.assign({}, A0, { hand: Object.assign({}, A0.hand, { size: 0 }) }), endOff = Object.assign({}, A0, { lose: 0 });
const V = {
  proof: {}, A_hands: { A: hands }, B_end: { A: endOff }, AB_both: { A: Object.assign({}, hands, { lose: 0 }) }, C_along_depth: { spot: 1 }, D_across_depth: { across: 1 }, E_bat_timing: { bat: 1 }, F_bat_mlb: { bat: 2 },
  G_climb_depth: { climb: 1 }, H_climb_mlb: { climb: 2 }, I_offcenter: { H: Object.assign({}, H0, { off: 0 }) }, J_slip: { H: Object.assign({}, H0, { slip: null }) }, FH_both_mlb: { bat: 2, climb: 2 }, CD_no_depth: { spot: 1, across: 1 }
};
if (process.env.PAID) for (const k in V) if (k !== 'proof') delete V[k]; // PAID=1: a glanced ball pays the same losses as one in play
const rnd = B3.rng.create(737), gsX = new Float64Array(n).map(() => Math.log((1 - rnd.next()) * (1 - rnd.next()))), fd = fs.openSync(OUT, 'w');
for (const k in V) {
  const v = V[k], o = new Float32Array(3 * n), A = v.A || A0, H = v.H || H0;
  for (let i = 0; i < n; i++) {
    const [route, , , , , , right, type, speed, inside, z, vaa, vz, bat0, dv0, dvT, climb0, meets, out0, out1, spot0, end0, x0, off, mean, wide, reach, usual, aim, launchK, contactSd, over, meet, sqh, batSpeed, gs, ne] = d.subarray(i * W, i * W + W);
    let bat = bat0, dv = dv0, climb = climb0, spot = spot0, end = end0, x = x0;
    if (v.bat === 1) { bat += dvT - dv0; climb += H0.own * (Math.max(-16, Math.min(8, dvT)) - Math.max(-16, Math.min(8, dv0))); dv = dvT; } else if (v.bat === 2) bat += mv[2 * i];
    if (v.climb === 1) climb -= S.bat.climb.per * (meets - 30); else if (v.climb === 2) climb += mv[2 * i + 1];
    if (v.spot) { spot -= A0.per * (out0 - 30); end = 1 / (1 + Math.exp(-(spot - A0.end[0]) / A0.end[1])); }
    const w = { aim737: aim, seen: 0, p: { pit: { soft: 1 } }, b: { bat: { launchK, contactSd } } }, pitch = { type: TY[type], speed, vaa, vz, z };
    if (v.across || v.spot || k === 'proof') {
      const C = A0.climb, past = v.across ? 0 : A0.over * end + C.fall * Math.max(0, out1 - C.from) - C.rise * Math.max(-20, Math.min(20, out1 - 30));
      x = B3.place737(w, pitch, off, mean, wide, reach, past - over, (v.across ? 1 : 1 + A0.wide * end) * Math.exp(-meet), usual);
    }
    const c = B3.coll737(pitch, { square: sqh, batSpeed }, w, bat, dv, climb, x, spot, end, Number.isNaN(gs) ? gsX[i] : gs, ne, H, A);
    const ev = Math.max(20, route < 3 && H0.graze && !process.env.PAID ? c.met : c.ev); o[i] = c.la; o[n + i] = ev; o[2 * n + i] = 1 - ev / (1.23 * bat + 0.2116 * speed);
  }
  fs.writeSync(fd, Buffer.from(o.buffer));
}
fs.writeFileSync(OUT + '.names', JSON.stringify(Object.keys(V)));
