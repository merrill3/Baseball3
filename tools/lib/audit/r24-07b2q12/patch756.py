# 7b2q12: BALL.home (null: the game as it is), for a scratch copy only. Every old and new line is here; it stops if a line has moved.   python3 -I patch756.py COPY
import sys; r=sys.argv[1]; assert r.startswith('/root/w/'); r+='/js/core/'; s=open(r+'ball.js').read(); assert 'homePlan' not in s
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
put("  // The fielders, where they stand for this batter","""  // BALL.home: the infield's plan with a runner on third under two out: 0 back, 1 half way, 2 in; -1 no such state or no lever. MLB's share by bases and
  // outs, the score and the inning. One draw a state, from the game's state and not its stream, because the fielders are placed more than once a play.
  function homePlan(g) {
    const N = T().BALL.home, b = g.bases;
    if (!N || !b[2] || g.outs > 1) return -1;
    const lead = g.score[1 - g.half] - g.score[g.half], k = lead > 2 ? 0 : lead > 0 ? 1 : lead === 0 ? 2 : lead > -3 ? 3 : 4, i = g.inning < 4 ? 0 : g.inning < 7 ? 1 : 2;
    const c = N.plan['' + (4 + (b[0] ? 1 : 0) + (b[1] ? 2 : 0)) + g.outs][k][i];
    const u = B3.rng.create('home:' + [g.airZ, g.inning, g.half, g.outs, g.teams[g.half].spot, g.score.join('-'), b.map((x) => (x ? x.id : 0)).join('-')].join(',')).next();
    return u < c[0] ? 2 : u < c[1] ? 1 : 0;
  }

  // The fielders, where they stand for this batter""")
put("    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'","    const hp = homePlan(g), HN = hp < 0 ? null : B.home.at[!g.bases[0] ? 'open' : g.bases[1] ? 'loaded' : 'corners'][hp][bats === 'L' ? 'L' : 'R'];\n    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'")
put("        let r = spots[pos][0];","        let r = spots[pos][0], a0 = a;\n        if (HN && HN[pos]) { r = HN[pos][0]; a0 = HN[pos][1] + own * pull; }")
put("        at = B3.data.polar(r, a);","        at = B3.data.polar(r, a0);")
put("        hands: inp.fld.hands\n      };","        hands: inp.fld.hands\n      };\n      if (HN && HN[pos]) { out[pos].plan = hp; out[pos].wide = HN[pos].slice(2); }")
put("      if (y && y.length === 3) {","      if (D[pos].wide) D[pos].at = around(D[pos].at, D[pos].wide, spread(g), spread(g)); // BALL.home: this plan's own spread\n      else if (y && y.length === 3) {")
# the choice, all bases taken
put("    if (twoOut) {\n      for (const o of options) if (o.force","    // BALL.home: with the bases full home is thrown to by plan (who has it, outs, where the infield stands), not by the race; else today's choice among the rest.\n    const HM = B.home && forced[2] && !twoOut ? B.home : null, atHome = HM ? options.find((o) => o.b === 4) : null, toHome = !!(atHome && g.rng.chance(HM.home[fd.pos][g.outs][homePlan(g)]));\n    if (toHome) choice = atHome;\n    else if (twoOut) {\n      for (const o of options) if (o.force")
put("      for (const o of options) if (o.seen > askAt(o)","      for (const o of options) if (o !== atHome && o.seen > askAt(o)")
put("    if (sec && O1.choose) {","    if (sec && O1.choose && !toHome) {")
put("    let firstOut = !safeBy(g, -choice.margin);","    let firstOut = toHome ? g.rng.chance(HM.got) : !safeBy(g, -choice.margin);")
put("    const lostFC = !!(W.lostFC &&","    const lostFC = (toHome && !firstOut) || !!(W.lostFC &&")
open(r+'ball.js','w').write(s); t=open(r+'tune.js').read(); a="    contactLead: null,\n"; assert t.count(a)==1
open(r+'tune.js','w').write(t.replace(a,a+"""    // Home on a ground ball, a runner on third under two out (null: off). plan: by bases and outs ('41' third alone one out, '50' first and third none out, '7x' loaded),
    // then the defense ahead by 3 or more, by 1 or 2, level, behind by 1 or 2, by 3 or more, then innings 1-3, 4-6, 7 on: [share in, share in or half way]. at: by
    // open (first empty), corners, loaded; back, half way, in; batter's side: each infielder's [feet deep, degrees, sd deep, sd across]. home: loaded, the share thrown
    // home by who has it, outs, [back, half way, in]. got: of throws home on the force, the share that get the runner.
    home: null,
"""))
