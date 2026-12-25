# 4b18b's trial levers on 4b18m's copy, off until set (state.md 508).   python3 lever18b.py COPY      (after r24-04b18m/lever18.py)
#   BALL.coverFirst true: whoever gets to a base first covers it (506g), out of today's names (pitcher too at every base but third).
#   BALL.spotsOn: null, or { "0": {R,L}, "1": {R,L}, "27": {R,L} }: BALL.spots by runners (nobody, first only, any other), so the first baseman holds a runner (spotson.py). Set BALL.ofIn 0 with it.
#   BALL.got: a test only: B3.got18 = where and when the ball was picked up, by whom, and whether it was an infielder's stop.
import sys
C=sys.argv[1]; p=f'{C}/js/core/ball.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("const order = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] }[b];","""const order = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] }[b];
    if (T().BALL.coverFirst) {
      let q = null;
      for (const pos of order) { if (busy.indexOf(pos) >= 0) continue; const fd = D[pos], t = toBase(fd, b) - fd.react * 0.5; if (!q || t < q.t) q = { fd: fd, t: t }; }
      if (q) return q;
    }""")
ed("const sp = T().BALL.spots && T().BALL.spots[bats === 'L' ? 'L' : 'R'][pos];","const on = T().BALL.spotsOn, sm = on ? on[!g.bases[1] && !g.bases[2] ? (g.bases[0] ? '1' : '0') : '27'] : T().BALL.spots, sp = sm && sm[bats === 'L' ? 'L' : 'R'][pos];")
ed("      if (stop && !penalty[stop.fd.pos]) {","      if (stop && !penalty[stop.fd.pos]) { B3.got18 = [stop.p[0], stop.p[1], stop.t, stop.fd.pos, stop.dive ? 2 : 1];")
ed("    const play = hit(g, contact, path, D, off, S, got, inAir && !ground, airMargin);","    B3.got18 = [got.p[0], got.p[1], got.t, got.fd.pos, 0];\n    const play = hit(g, contact, path, D, off, S, got, inAir && !ground, airMargin);")
open(p,'w').write(j); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    dt: 0.02,          // integration step"; assert s.count(a)==1; open(t,'w').write(s.replace(a,"    coverFirst: false, spotsOn: null, // 4b18b\n"+a))
