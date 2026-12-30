// 7b2u8: 7b2u6's recorder (rec668.js) and file.hz: every pitcher's Hold z (id, z), read from the games' own inputs. Draws nothing.
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  if (B3.rec670) return; B3.rec670 = 1; require(path.join(process.cwd(), 'tools/lib/audit/r24-07b2u6/rec668.js'))(B3);
  const Z = new Map(), steal = B3.manager.cpu.steal;
  B3.manager.cpu.steal = function (d, g) { const F = g.teams[1 - g.half], p = F.pitcher; if (!Z.has(p)) Z.set(p, F.inp[p].pit.hold || 0); return steal(d, g); };
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'hz'), [...Z].map(([i, z]) => i + '\t' + z).join('\n') + '\n'));
};
