// 7b2r5s: in a played season, on which plays do the runner on first's three words (BALL.clock.hits.jump, quick, tight) act? Each time the game reads one and gets a number, it is counted by the play it was made on; what the runner
// then did is checked on the drawn play (when he left). Draws nothing itself. With an arm that lacks the words every reading gives nothing, and "acted" stays 0.
//   WORDS=file.json LEVERS=.. B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r5s/words.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs'), HIT = { '1B': 1, '2B': 1, '3B': 1, HR: 1 }, W = ['jump', 'quick', 'tight'];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.words5s) return; B3.words5s = 1;
  const B = B3.ball, BL = B3.tune.BALL, H = BL.clock.hits, C = { words: {}, plays: {}, outsideAPlay: 0, onAnyOtherPlay: 0, leftWhenItSays: { jump: 0, quick: 0 }, leftAtContact: { jump: 0, quick: 0 }, problems: 0, first: [] }, V = {}; let n = null;
  for (const k of W) { const v = V[k] = H[k]; C.words[k] = v === undefined ? 'absent' : v; Object.defineProperty(H, k, { enumerable: true, get: () => { if (v) { if (n) n[k]++; else C.outsideAPlay++; } return v; } }); }
  const play = B.inPlay; B.inPlay = function (g, c, s) {
    const id = g.bases[0] && g.bases[0].id, two = g.outs > 1, going = !!(s && s.some((x) => x.from === 0 || x.from === 1)), read = id ? g.teams[g.half].inp[id].run.read : 0; n = { jump: 0, quick: 0, tight: 0 };
    const o = play(g, c, s), m = n; n = null; const E = o.script.events, f = E.find((e) => e.e === 'field'), hit = !!HIT[o.code] && !!f && !o.foul && !o.caught, tr = o.script.runners.find((r) => r.from === 1), left = tr && tr.path[1] ? tr.path[1][0] : null;
    const land = E.find((e) => e.e === 'land'), k = [id ? 'a runner on first' : 'nobody on first', two ? 'two out' : 'under two out', hit ? 'a hit, first to it: ' + (['LF', 'CF', 'RF'].includes(f.pos) ? 'an outfielder' : 'an infielder') : 'no hit'].join(', '), c0 = C.plays[k] = C.plays[k] || { plays: 0, jump: 0, quick: 0, tight: 0 };
    c0.plays++; for (const w of W) c0[w] += m[w]; if (!(id && hit)) C.onAnyOtherPlay += m.jump + m.quick + m.tight;
    // When he left: the drawn track's first point past time 0, unless he left at contact (then the track goes straight on from 0).
    for (const [w, at] of [['jump', read * BL.airRead], ['quick', read]]) if (m[w]) { const t = Math.max(0, at - V[w]); if (t < 0.005) C.leftAtContact[w]++; else if (left !== null && Math.abs(left - t) < 0.0101) C.leftWhenItSays[w]++; else { C.problems++; if (C.first.length < 10) C.first.push({ w: w, t: t, left: left, k: k, code: o.code, path: tr && tr.path, events: E }); } }
    if (m.jump > (id && hit && !two && land && !going ? 1 : 0) || m.quick > (id && hit && two && !going ? 1 : 0) || (V.quick && id && two && !going && k.endsWith('an outfielder') && !m.quick) || m.tight > (id && hit && two ? 1 : 0)) { C.problems++; if (C.first.length < 10) C.first.push({ k: k, m: m, going: going, steal: s, code: o.code, events: E }); }
    return o; };
  process.on('exit', () => fs.writeFileSync(process.env.WORDS, JSON.stringify(C, null, 1) + '\n'));
};
