# 7b2q13: BALL.infieldIn (null: the game as it is), 756's patch with 756a's mends, for a scratch copy only. Every old and new line is here; it stops if a line has moved.   python3 -I patch759.py COPY
import sys; r=sys.argv[1]; assert r.startswith('/root/w/'); r+='/js/core/'; s=open(r+'ball.js').read(); assert 'homePlan' not in s
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
put("  // The fielders, where they stand for this batter","""  // BALL.infieldIn: the infield's plan with a runner on third under two out: 0 back, 1 half way, 2 in; -1 no such state or no lever. MLB's share by bases and
  // outs, the score and the inning. One draw a state, from the game's state and not its stream, because the fielders are placed more than once a play.
  function homePlan(g, pos) { // pos first or third: the corners come in by their own share (a cell's third number), on the same draw
    const N = T().BALL.infieldIn, b = g.bases;
    if (!N || !b[2] || g.outs > 1) return -1;
    const lead = g.score[1 - g.half] - g.score[g.half], k = lead > 2 ? 0 : lead > 0 ? 1 : lead === 0 ? 2 : lead > -3 ? 3 : 4, i = g.inning < 4 ? 0 : g.inning < 7 ? 1 : 2;
    const c = N.plan['' + (4 + (b[0] ? 1 : 0) + (b[1] ? 2 : 0)) + g.outs][k][i];
    const u = B3.rng.create('infieldIn:' + [g.airZ, g.inning, g.half, g.outs, g.teams[g.half].spot, g.score.join('-'), b.map((x) => (x ? x.id : 0)).join('-')].join(',')).next();
    if (c.length > 2 && (pos === '1B' || pos === '3B')) return u < c[2] ? 2 : 0;
    return u < c[0] ? 2 : u < c[1] ? 1 : 0;
  }

  // The fielders, where they stand for this batter""")
put("    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'","    const HA = homePlan(g) < 0 ? null : B.infieldIn.at[!g.bases[0] ? 'open' : g.bases[1] ? 'loaded' : 'corners'];\n    const out = {};\n    for (const pos of B3.data.FIELDERS) {\n      const id = pos === 'P'")
put("        let r = spots[pos][0];","        let r = spots[pos][0], a0 = a;\n        const HN = HA && HA[homePlan(g, pos)][bats === 'L' ? 'L' : 'R'];\n        if (HN && HN[pos]) { r = HN[pos][0]; a0 = HN[pos][1] + own * pull; }")
put("        at = B3.data.polar(r, a);","        at = B3.data.polar(r, a0);")
# the choice, all bases taken
put("    if (twoOut) {\n      for (const o of options) if (o.force","""    // BALL.infieldIn: with the bases full the first throw goes by the infield's plan (who has it, outs, where they stand): home or not, then second, first or third;
    // a base the race can't make is given up for the next one. After lost time (a ball not held clean) and everywhere else, today's race.
    const HM = B.infieldIn && forced[2] && !twoOut && !lost ? B.infieldIn : null, hp = HM ? homePlan(g, fd.pos) : 0, toHome = !!(HM && g.rng.chance(HM.home[fd.pos][g.outs][hp]));
    if (toHome) choice = options.find((o) => o.b === 4);
    else if (HM) {
      const q = HM.rest[fd.pos][g.outs][hp], u = g.rng.next(), two = options.find((o) => o.b === 2), three = options.find((o) => o.b === 3);
      choice = u < q[0] ? two : u < q[0] + q[1] ? first : three;
      const want = choice.b;
      if (choice === three && !(three.seen > 0)) choice = two;
      if (choice === two && !(two.seen > 0)) choice = first;
      if (B3.want759) B3.want759([g.outs, B3.data.FIELDERS.indexOf(fd.pos) + 1, hp, want, choice.b]);
    } else if (twoOut) {
      for (const o of options) if (o.force""")
put("    if (sec && O1.choose) {","    if (sec && O1.choose && !HM) {")
put("    let firstOut = !safeBy(g, -choice.margin);","    let firstOut = toHome ? carries(4) || g.rng.chance(HM.got) : !safeBy(g, -choice.margin);")
put("    const lostFC = !!(W.lostFC &&","    const lostFC = (toHome && !firstOut) || !!(HM && choice.b === 3 && !firstOut && first.margin > 0) || !!(W.lostFC &&")
open(r+'ball.js','w').write(s); t=open(r+'tune.js').read(); a="    contactLead: null,\n"; assert t.count(a)==1
open(r+'tune.js','w').write(t.replace(a,a+"""    // Home on a ground ball, a runner on third under two out (null: off). plan: by bases and outs ('41' third alone one out, '50' first and third none out, '7x' loaded),
    // then the defense ahead by 3 or more, by 1 or 2, level, behind by 1 or 2, by 3 or more, then innings 1-3, 4-6, 7 on: [share in, share in or half way]. at: by
    // open (first empty), corners, loaded; back, half way, in; batter's side: each infielder's [feet deep, degrees] (BALL.spot scatters them as ever). Loaded, by who
    // has it, outs, [back, half way, in]: home, the share thrown home; rest, not home: [second, first, third]. got: of throws home on the force, the share that get the runner.
    infieldIn: null,
"""))
