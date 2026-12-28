// 7b2q3: in a played season, where does the infield's choice (BALL.two.pick) act, and does it draw where the sheet says? Run in a copy with hook.py. The old choice is worked out from the same seconds (.12 at every base).
//   ACTED=file.json LEVERS=.. B3_TWEAK=$COPY/tools/lib/audit/r24-07b2q3/acted.js node tools/audit.js engine-cache --seasons=1 --seed=619 --out=DIR      (from the copy)
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.onPick) return;
  const C = { games: 0, choices: 0, forced: 0, changed: 0, acts: {}, homeThrows: 0, homeThrowsAtOrUnderTheOldAsk: 0, thirdByAThrow: 0, draws: 0, drawProblems: 0, problems: 0, first: [] }, up = (T, k) => { T[k] = (T[k] || 0) + 1; }, seen = new WeakSet(); let n = 0;
  const play = B3.ball.inPlay; B3.ball.inPlay = function (g, c, st) { const r = g.rng; if (!seen.has(r)) { seen.add(r); C.games++; const was = r.normal; r.normal = function (m, s) { n++; return was.call(r, m, s); }; } return play(g, c, st); };
  B3.onPick = function (x) {
    C.choices++; if (x.options.some((o) => o.force)) C.forced++;
    let old = 1; for (const o of x.options) if (o.m > x.base0 && (old === 1 || o.b > old)) old = o.b;
    const want = x.on ? x.options.filter((o) => o.force && (o.b === 4 || (o.b === 2 && (x.pos === 'P' || x.pos === '1B')))).length : 0; C.draws += x.drew;
    const home = x.options.find((o) => o.b === 4), third = x.options.find((o) => o.b === 3); let bad = false;
    if (x.drew !== want) { C.drawProblems++; bad = true; }
    if (x.to === 4) { C.homeThrows++; if (home.m <= x.base0) { C.homeThrowsAtOrUnderTheOldAsk++; bad = true; } }
    if (x.on && x.to === 3 && third.force && !x.carries3) { C.thirdByAThrow++; bad = true; }
    if (old !== x.to) { C.changed++; const k = !x.on ? 'WITHOUT pick' : old === 3 ? 'third refused' : old === 4 ? 'home refused' : old === 2 && (x.pos === 'P' || x.pos === '1B') ? 'second refused, ' + x.pos : 'other, ' + x.pos + ': ' + old + ' to ' + x.to; up(C.acts, k); if (!x.on || (old === 3 && x.carries3)) bad = true; }
    if (bad) { C.problems++; if (C.first.length < 8) C.first.push(x); } };
  B3.onPick.drawn = () => n;
  process.on('exit', () => fs.writeFileSync(process.env.ACTED, JSON.stringify(C, null, 1) + '\n'));
};
