// 7b2g1k: r24-07b2g1b/bench.js unchanged, with js/core/pitch.js read through a tap: beside OUT it writes OUT.k, what the swing drew and paid (inches along the bat, the bat's end 0 to 1, share lost off center, share lost along the bat,
// inches off center (+ the bat under the ball), the most exit speed; 0 for a miss). Nothing in js/ is touched and no draw is added. SETUP may carry `base`: "js" leaves out r2's levers (benchlib adds them).   node kbench.js IN OUT SETUP
const fs = require('fs'), path = require('path'), read = fs.readFileSync, K = console.__k = [];
fs.readFileSync = function (f, o) {
  let s = read.call(fs, f, o); if (typeof f !== 'string' || !f.endsWith(path.join('js', 'core', 'pitch.js'))) return s;
  const tap = (at, add) => { if (s.split(at).length !== 2) throw new Error('tap: ' + at); s = s.replace(at, () => at + add); };
  tap("const out = { r: 'S', off: Math.round(off * 100) / 100, bat: Math.round(bat * 10) / 10 };", ' console.__k.push([0, 0, 0, 0, 0, 0]);');
  tap('+ A.lose * end));', ' console.__k[console.__k.length - 1] = [spot, end, lossOff, lossBar, x * H.R, top];');
  return s;
};
const O = process.argv[3]; process.argv[1] = path.resolve(__dirname, '../r24-07b2g1b/bench.js'); require('../r24-07b2g1b/bench.js');
const n = read.call(fs, O).length / 44; if (K.length !== n) throw new Error('taps ' + K.length + ' swings ' + n); fs.writeFileSync(O + '.k', Buffer.from(new Float32Array(K.flat()).buffer));
