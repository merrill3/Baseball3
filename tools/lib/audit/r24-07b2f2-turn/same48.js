// 7b2f2 (548): every ball in play is played twice off the same random numbers, with BALL.pickTurn as the levers set it and without it (the game goes on with the first), and every hit an outfielder has is counted: what moved, and whether a throw on a double did.
//   from the repository's root: LEVERS="$(cat D/arms/t1.json)" B3_TWEAK=D/same48.js node tools/gametest.js 1500 104   (D: this folder, whole path; prints at the end)
module.exports = function (B3) {
  if (B3.same48) return; B3.same48 = 1; require('../r24arch/tweak.js')(B3);
  const was = B3.ball.inPlay, W = B3.tune.BALL.pickTurn, N = {}, add = (k, n = 1) => { N[k] = (N[k] || 0) + n; }, num = { '1B': 1, '2B': 2, '3B': 3, HR: 4 }, OF = { LF: 1, CF: 1, RF: 1 };
  const set = (w) => { B3.tune.BALL.pickTurn = w; if (B3.tune.moveClear) B3.tune.moveClear(); };
  B3.ball.inPlay = function (g, c, st) {
    const r = g.rng, s0 = [r.a, r.b, r.c, r.d], d = c.L, first = !!g.bases[0];
    set(null); const o = was(g, { ...c }, st); [r.a, r.b, r.c, r.d] = s0; c.L = d;
    set(W); const n = was(g, c, st), a = num[o.code], b = num[n.code];
    if (o.foul || n.foul || o.fielder !== n.fielder || a !== a || (!a) !== (!b)) { if (!o.foul && !a && !b) add('outs'); else if (a || b) add('ODD'); return n; }
    if (!a || !OF[o.fielder]) return n;
    add('hits'); add('from ' + a + ' to ' + b);
    // throws the rule must leave alone: hits that are a double or more both ways
    const same = JSON.stringify([o.batter, o.runners]) === JSON.stringify([n.batter, n.runners]);
    if (a >= 2 && b >= 2) { add('double up both ways'); if (!same) add('... something ends elsewhere'); }
    if (first) for (const [x, k, w] of [[o, a, 'off'], [n, b, 'on']]) if (k === 2) { const t = (k === a && a === b) ? 'both' : w; add('double, man on first, ' + w); if (x.runners[0] === 4) add('... he scores, ' + w); if (a !== b) { add('double only ' + t + ', man on first'); if (x.runners[0] === 4) add('... he scores, only ' + t); } }
    return n; };
  process.on('exit', () => { for (const k of Object.keys(N)) console.log('  ' + k + ': ' + N[k]); });
};
