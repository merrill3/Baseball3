// 7b2f4 (560): beside rec50.js's files, file.spots: one f32 row (19 wide) for every ball in play: where our three outfielders stand, without and with their luck, to be read back as MLB's are.
//   COLS: L(the batter) on(1 first, 2 second, 4 third) outs ev la sp who(7 8 9: the outfielder who had it, 0 none) | sx sy without luck, LF CF RF | with it   ; file.parks: the home team of each block of rows [[from row, id]..]
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2r2/rec50.js')(B3); if (B3.rec60) return; B3.rec60 = 1;
  const base = process.env.OUT.replace(/f32$/, ''), fd = fs.openSync(base + 'spots', 'w'), F = B3.ball, was = F.inPlay, O = ['LF', 'CF', 'RF'], K = []; let n = 0, all = [], last = null;
  const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; };
  process.on('exit', () => { flush(); fs.writeFileSync(base + 'parks', JSON.stringify(K)); });
  F.inPlay = function (g, c, st) {
    const L = B3.pitch.who(g).bats === 'L', D = F.defense(g, L ? 'L' : 'R'), b = g.bases, on = (b[0] ? 1 : 0) + (b[1] ? 2 : 0) + (b[2] ? 4 : 0), outs = g.outs, p = was(g, c, st), i = O.indexOf(p.fielder), h = String(g.teams[1].id || g.teams[1].abbr || g.teams[1].name);
    if (h !== last) { K.push([n, h]); last = h; } n++;
    all.push(L ? 1 : 0, on, outs, c.ev, c.la, c.sp, i < 0 ? 0 : 7 + i); for (const q of O) all.push(D[q].at[0], D[q].at[1]); for (const q of O) all.push(p.script.fielders[q][0][1], p.script.fielders[q][0][2]);
    if (all.length > 60000) flush(); return p; };
};
