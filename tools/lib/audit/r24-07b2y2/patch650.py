# 7b2y2: the infield's errors on a grounder, behind one lever, ERR.grounder (null: the game as it is). On a COPY of js/ only.   python3 -I patch650.py COPY        Its numbers: arms/err.json (arm650.py)
import sys; r=sys.argv[1]+'/js/core/'; S={}
def put(f,a,b):
    s=S.setdefault(f,open(r+f).read()); assert s.count(a)==1,(f,s.count(a),a); S[f]=s.replace(a,b)
put('tune.js',"    ground: 0.01536,   // a fumbled ground ball (0.032 x 0.48, R2.3r2)\n","""    // A grounder's errors by what MLB's follow (state.md 645, 650; a lever, off: null; with it ground, throw and hard don't touch a grounder). Each chance is x Hands.
    // fumble: at, log-odds by who has it at 90 mph; speed a 10 mph between from and to, own: more of it by who; on1 with a man on first.
    // wild: long, log-odds by who, to first from 115 ft; pow, side (10 ft run sideways), hurry (the batter .1 s quicker than mid); flat rates: first, second, third, home; hit: on an infield hit, bat: the batter then takes second with men on.
    // miss: the catch of a throw, by who covers first and second, and at third and home. choice: how often a fumble with a man on first is written a fielder's choice, by who; two: with two out.
    // after: by kind (F fumble; T1P, T1, T2 thrown by the pitcher to first, by others, to another base; C1, C2 the missed catch) the shares of bases on1, on2, on3 move (stay, one, two, ..) and where the batter ends (first, second, third).
    grounder: null,
    ground: 0.01536,   // a fumbled ground ball (0.032 x 0.48, R2.3r2)
""")
B='ball.js'
put(B,"  // A ground ball an infielder fields: throws to first, force plays, double plays, infield hits.\n","""  // The chances of ERR.grounder: a fumble; a throw to base b thrown away (d feet, side feet run sideways before it, tb the batter's time to first); its catch missed by cv.
  function fumbleOdds(N, g, c, fd) {
    const F = N.fumble, v = Math.max(F.from, Math.min(F.to, c.ev)) / 10 - 9;
    return logistic(F.at[fd.pos] + (F.speed + (F.own[fd.pos] || 0)) * v + (g.bases[0] ? F.on1 : 0));
  }
  function wildOdds(N, fd, b, d, side, tb) {
    const W = N.wild;
    if (b === 1) return W.long[fd.pos] === undefined ? W.first[fd.pos] : logistic(W.long[fd.pos] + W.pow * Math.log(Math.max(1, d) / 115) + W.side * side / 10 + W.hurry * (W.mid - tb) * 10);
    return b === 2 ? W.second[fd.pos] : b === 3 ? W.third : W.home;
  }
  function missOdds(N, cv, b) { const M = N.miss; return b === 1 ? M.first[cv.pos] : b === 2 ? M.second[cv.pos] || 0 : b === 3 ? M.third : M.home; }

  // A ground ball an infielder fields: throws to first, force plays, double plays, infield hits.
""")
put(B,"    const B = T().BALL, E = T().ERR;\n    const fd = stop.fd, T0 = stop.t, P0 = stop.p;\n","    const B = T().BALL, E = T().ERR, N = E.grounder;\n    const fd = stop.fd, T0 = stop.t, P0 = stop.p;\n")
put(B,"""    if (g.rng.chance(E.ground * fd.hands * (stop.dive ? E.hard : 1))) {
      S.event(T0, 'error', { pos: fd.pos });
""","""    if (g.rng.chance(N ? fumbleOdds(N, g, c, fd) * fd.hands : E.ground * fd.hands * (stop.dive ? E.hard : 1))) {
      S.event(T0, 'error', { pos: fd.pos });
      if (N) return errorPlay(g, c, D, off, S, fd, T0 + 1, P0, bb, 1, false, { kind: 'F', by: fd.pos, fc: !!g.bases[0] && g.rng.chance(twoOutOf(g) ? N.choice.two : N.choice.by[fd.pos]) });
""")
put(B,"  // An error: the batter is safe at first (or second), and runners move up `extra` bases past where they\n","""  function twoOutOf(g) { return g.outs === 2; }

  // An error: the batter is safe at first (or second), and runners move up `extra` bases past where they
""")
put(B,"    if (!carries(choice.b) && g.rng.chance(E.throw * fd.hands * throwD / 100 * (stop.dive ? E.hard : 1))) {\n","""    // With ERR.grounder the race is run first: only a throw that would have got its man can lose him.
    const got = N ? !safeBy(g, -choice.margin) : null;
    let wildHit = false;
    if (N && !carries(choice.b)) {
      const inFt = len(fd.at[0], fd.at[1]) - len(P0[0], P0[1]), side = Math.sqrt(Math.max(0, Math.pow(dist(fd.at, P0), 2) - inFt * inFt));
      const cvN = cover(D, choice.b, [fd.pos]).fd, b1 = choice.b === 1;
      let kind = null, by = fd;
      if (got) {
        if (g.rng.chance(wildOdds(N, fd, choice.b, throwD, side, tb) * fd.hands)) kind = b1 ? (fd.pos === 'P' ? 'T1P' : 'T1') : 'T2';
        else if (g.rng.chance(missOdds(N, cvN, choice.b) * cvN.hands)) { kind = b1 ? 'C1' : 'C2'; by = cvN; }
      } else if (choice === first) wildHit = g.rng.chance(N.wild.hit * fd.hands);
      if (kind) {
        S.event(ready(choice.b), 'throw', { pos: fd.pos, base: choice.b });
        S.ballAt(ready(choice.b), P0, 4);
        coverAt(S, cover(D, choice.b, [fd.pos]), choice.b, choice.tBall);
        S.event(choice.tBall, 'error', { pos: by.pos });
        return errorPlay(g, c, D, off, S, by, choice.tBall, base(choice.b), bb, 1, false, { kind: kind, by: fd.pos, fc: !b1 });
      }
    }
    if (!N && !carries(choice.b) && g.rng.chance(E.throw * fd.hands * throwD / 100 * (stop.dive ? E.hard : 1))) {
""")
put(B,"    const firstOut = !safeBy(g, -choice.margin);\n","    const firstOut = N ? got : !safeBy(g, -choice.margin);\n")
put(B,"    const rerr = relay && relay.err;\n","""    let rerr = relay && relay.err;
    if (wildHit) rerr = { pos: fd.pos, bases: 1, adv: [], scored: [] }; // an infield hit, and the throw away: everyone a base more, the batter with men on now and then
""")
put(B,"      if (2 < last) { batterTo = 2; rerr.adv.push(0); }\n","""      if (2 < last && (!wildHit || !(R[0] || R[1] || R[2]) || g.rng.chance(N.wild.bat))) { batterTo = 2; rerr.adv.push(0); }
      if (wildHit && !rerr.adv.length) rerr = null; // nobody took a base on it: no error
      else if (wildHit) S.event(choice.tBall, 'error', { pos: fd.pos });
""")
put(B,"  function errorPlay(g, c, D, off, S, fd, t, at, bb, extra, single) {\n    const runners = [null, null, null];\n","""  // how: what it was (ERR.grounder): { kind, by (who had it), fc (written a fielder's choice) }. One draw says how far the ball got away, and everybody runs by it.
  function errorPlay(g, c, D, off, S, fd, t, at, bb, extra, single, how) {
    const runners = [null, null, null];
    const A = how && T().ERR.grounder.after, far = how ? g.rng.next() : 0, forcedN = how && forcedOn(g);
    const share = (s, k0) => { // the bases at that draw, by the shares s from k0 on
      let sum = 0, all = 0, k = k0;
      for (let j = k0; j < s.length; j++) all += s[j];
      for (sum = s[k]; k < s.length - 1 && far * all >= sum;) sum += s[++k];
      return k;
    };
""")
put(B,"      let to = Math.min(4, i + 1 + extra);\n","      let to = Math.min(4, i + 1 + (how ? share(A[how.kind]['on' + (i + 1)][forcedN[i] ? 1 : 0], forcedN[i] ? 1 : 0) : extra));\n")
put(B,"    let bTo = g.rng.chance(0.25) ? 2 : 1;\n    if (single || bTo >= last) bTo = 1;","    let bTo = how ? Math.min(last - 1, 1 + share((how.kind === 'T1' && A.bat[how.by]) || A[how.kind].bat, 0)) : g.rng.chance(0.25) ? 2 : 1;\n    if (single || (!how && bTo >= last)) bTo = 1;")
put(B,"    return result('E', bb, fd, false, bTo, runners, {});\n  }\n\n  // How much of the turn","    return result('E', bb, fd, false, bTo, runners, how && how.fc ? { fc: 1 } : {});\n  }\n\n  // How much of the turn")
put('game.js',"    pa.fl = play.fielder;\n","    pa.fl = play.fielder;\n    if (play.fc) pa.fc = 1; // an error with a force on: a fielder's choice with an error by name (ERR.grounder)\n")
for f in S: open(r+f,'w').write(S[f])
