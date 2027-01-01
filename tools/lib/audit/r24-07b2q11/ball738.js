// 7b2q11: seconds for a ball off the bat to be r feet from home, by the working arm's own flight and roll (no draws).   node ball738.js COPY ARM.json IN.f32 OUT.f32    IN rows: ev la dir r; OUT: seconds (-1: it never gets there)
const fs = require('fs'), path = require('path'), [copy, arm, inn, out] = process.argv.slice(2), B3 = require(path.resolve(copy, 'tools/lib/load.js')).loadCore(), J = JSON.parse(fs.readFileSync(arm));
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), o = [];
for (let i = 0; i < X.length; i += 4) { const [ev, la, d, r] = X.subarray(i, i + 4), q = B3.ball.flight({ ev, la, sp: d, pull: -d, L: false, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }).pts; let t = -1;
  for (let k = 1; k < q.length; k++) if (q[k][4] >= r) { const u = (r - q[k - 1][4]) / Math.max(1e-6, q[k][4] - q[k - 1][4]); t = q[k - 1][0] + u * (q[k][0] - q[k - 1][0]); break; } o.push(t); }
fs.writeFileSync(out, Buffer.from(Float32Array.from(o).buffer));
