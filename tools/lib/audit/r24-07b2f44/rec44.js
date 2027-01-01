// 7b2f44 (713): rec40's and rec41's recorders, and OUT.s44, 21 floats a row in the order of rec41's .q: S44 (copy44.sh), for the man on first, second, third: going, feet off, speed then, sprint speed, read, the throw at his bag, the fielder's own foot there; nan with no man. Draws nothing.
const fs = require('fs'), NO = new Array(7).fill(NaN);
module.exports = function (B3) {
  if (B3.rec44) return; B3.rec44 = 1; const O = process.env.OUT; require('../r24-07b2f40/rec40.js')(B3); const mv = (x, a, b) => { if (fs.existsSync(O + x + a)) fs.renameSync(O + x + a, O + x + b); }; if (O) process.on('exit', () => { mv('.q', '', '.old'); mv('.p', '', '.old'); }); // rec28, rec38 and rec41 share .p and .q: rec41's become .p41, .q41
  require('../r24-07b2f41/rec41.js')(B3); if (!O) return; process.on('exit', () => { for (const x of ['.p', '.q']) { mv(x, '', '41'); mv(x, '.old', ''); } });
  const K = { tag: [0, 0, 0], tagOk: [0, 0, 0], steal: [0, 0], stealOk: [0, 0] }, tu = B3.ball.tagup, st0 = B3.ball.steal; // tag-up tries and steals by the base left, and how many were safe
  B3.ball.tagup = function (g, p, f) { const ok = tu.apply(this, arguments); K.tag[f - 1]++; if (ok) K.tagOk[f - 1]++; return ok; };
  B3.ball.steal = function (g, f) { const ok = st0.apply(this, arguments); if (f < 3) { K.steal[f - 1]++; if (ok) K.stealOk[f - 1]++; } return ok; };
  process.on('exit', () => fs.writeFileSync(O + '.g', JSON.stringify(K)));
  const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const on = g.bases.some((b) => !!b), n = g.outs; B3.S44 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && o.caught && n < 2 && on) for (let i = 0; i < 3; i++) R.push(...((B3.S44 && B3.S44[i]) || NO)); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.s44', Buffer.from(Float32Array.from(R).buffer)));
};
