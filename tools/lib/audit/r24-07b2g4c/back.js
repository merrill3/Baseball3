// 7b2g4c (734): on 731's copy, a row of 10 for every ball touched, those glanced back too (the rule never sees them, and 731's recorder drops them). Draws nothing.  B3_TWEAK=back.js OUT=file LEVERS=.. node tools/gametest.js 1000 7
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.see728) return; const L = [];
  B3.see728 = (e) => { L.push(e.back ? 1 : 0, e.R ? 1 : 0, e.mph, e.ins, e.bat, e.climb, e.ad, e.meets, e.la, e.ev); };
  process.on('exit', () => { if (L.length) fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(L).buffer)); });
};
