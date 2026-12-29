// 7b2u4: 7b2u's recorder (rec658.js) and file.z: every runner's hidden habit z (id, z), read from the games' own inputs. Draws nothing.
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  if (B3.rec662) return; B3.rec662 = 1; require(path.join(process.cwd(), 'tools/lib/audit/r24-07b2u/rec658.js'))(B3);
  const Z = new Map(), steal = B3.manager.cpu.steal;
  B3.manager.cpu.steal = function (d, g) { const T = g.teams[d.side]; for (const b of g.bases) if (b && !Z.has(b.id) && T.inp[b.id]) Z.set(b.id, T.inp[b.id].run.stealHabit); return steal(d, g); };
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'z'), [...Z].map(([i, z]) => i + '\t' + z).join('\n') + '\n'));
};
