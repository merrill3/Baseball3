# 7b2q4 part 5, a scratch copy only: BALL.near (null: the game as it is). Infielders in, half way or back with a man on third under two out (`move`), and the man not forced goes at MLB's rates (`run`). Numbers: out/rule.txt, out/bydepth.txt.   python3 -I build639.py COPY ; then arms.py writes the arms
import sys; r=sys.argv[1]+'/js/core/'; s=open(r+'ball.js').read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("  // The fielders, where they stand for this batter","""  // 7b2q4: where the infield plays with a man on third under two out: 0 back, 1 half way, 2 in; one draw a plate appearance, from the game's state (its stream isn't moved).
  function nearOf(g) {
    const N = T().BALL.near, b = g.bases;
    if (!N || !b[2] || g.outs > 1 || (b[0] && b[1])) return 0;
    const lead = g.score[1 - g.half] - g.score[g.half], a = lead > 2 ? 0 : lead > 0 ? 1 : lead === 0 ? 2 : lead > -3 ? 3 : 4, i = g.inning < 4 ? 0 : g.inning < 7 ? 1 : 2;
    const c = b[0] ? N.corners[g.outs] : N.open[a][i].map((x) => x * N.outs[g.outs]);
    const u = B3.rng.create('near:' + [g.airZ, g.inning, g.half, g.outs, g.teams[g.half].spot, g.score.join('-'), b.map((x) => (x ? x.id : 0)).join('-')].join(',')).next();
    return u < c[0] ? 2 : u < c[0] + c[1] ? 1 : 0;
  }
  const curve = (P, x) => { if (x <= P[0][0]) return P[0][1]; for (let k = 1; k < P.length; k++) if (x <= P[k][0]) return P[k - 1][1] + (P[k][1] - P[k - 1][1]) * (x - P[k - 1][0]) / (P[k][0] - P[k - 1][0]); return P[P.length - 1][1]; };
  // His chance of going when he isn't forced: the man on third (i 2), the man on second alone or behind him.
  function goOf(g, i, pos, dir, ahead) {
    const N = T().BALL.near, b = g.bases, w = pos === 'P' || pos === 'C' ? 0 : pos === '1B' ? 1 : pos === '3B' ? 3 : 2;
    if (i === 2) return N.go3[b[0] ? 'c' : b[1] ? 'b' : 'a'][g.outs][w][nearOf(g) ? 1 : 0];
    if (b[2]) return ahead === 4 ? N.behind[pos] : N.stay;
    const p = N.go2[pos]; return typeof p === 'number' ? p : curve(p, dir);
  }

  // The fielders, where they stand for this batter""")
put("      if (spots[pos]) {\n        // They also lean","      if (nr && NR[pos]) { const o = B.own.inf * (B.own.gb * path); at = B3.data.polar(NR[pos][0], NR[pos][1] + o * pull); }\n      else if (spots[pos]) {\n        // They also lean")
put("    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'","    const nr = B.near && B.near.move && g.bases[2] && g.outs < 2 && !(g.bases[0] && g.bases[1]), NR = nr && B.near.at[g.bases[0] ? 'corners' : 'open'][nearOf(g)][bats === 'L' ? 'L' : 'R'];\n    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'")
put("      // Not forced: he goes if he thinks he beats a throw to his next base.\n","""      if (B.near && B.near.run) {
        const lead = plan[i + 1], way = i === 2 || lead === null || lead > i + 2 || lead === 4;
        plan[i] = way && i > 0 && g.rng.chance(goOf(g, i, fd.pos, S.dir, lead)) ? i + 2 : i + 1; continue;
      }
      // Not forced: he goes if he thinks he beats a throw to his next base.
""")
open(r+'ball.js','w').write(s)
t=open(r+'tune.js').read(); a="    contactLead: null,\n"; assert t.count(a)==1; open(r+'tune.js','w').write(t.replace(a,a+"    near: null, // 7b2q4, a scratch lever: { move, run, .. }\n"))
