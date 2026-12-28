// 7b2g1: 7b2f's records (.f32, .fly, .dir, .who, .ask) and beside them file.bat, one f32 row (18 wide) for each row of .f32, every touched ball: the hitter's own number (the season files' `batter`), the timing (ms), balls, strikes, how unread, the pitch's side break and rise, its angle across, and the hitter's hidden and rated inputs: timingLean, loft, swingPath, launchSd, timingSd, timingTop, sprayNoise, contactSd; his team; the pitcher's own fastball.
const fs = require('fs'), W = 18;
module.exports = function (B3) {
  if (B3.rec46) { require('../r24-07b2f-reach/rec43.js')(B3); return; } B3.rec46 = 1; require('../r24-07b2f-reach/rec43.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'bat'), 'w'), buf = new Float32Array(W * 4096); let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  const was = B3.dbg;
  B3.dbg = (w, p, o, e) => { was(w, p, o, e); const g = e.g, T = g.teams[g.half], h = w.b.bat; buf.set([+String(T.lineup[T.spot]).slice(1), e.tm, g.balls, g.strikes, e.un, p.hx, p.vz, p.haa || 0, h.timingLean, h.loft, h.swingPath, h.launchSd, h.timingSd * h.timingCons, h.timingTop, h.sprayNoise, h.contactSd, g.half, w.p.pit.velo || 0], W * n); if (++n === 4096) flush(); };
};
