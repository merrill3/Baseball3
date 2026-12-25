# 4b21's build levers on 4b22's copy, off until set.   python3 lever21b.py COPY
#   SWING.near { tau, at: {TYPE: [mph under the pitcher's own fastball, rise, side to the arm]}, sd: [3], by: {LEVER: {TYPE: number}} }: numbers added at the bat, read off how near THIS pitch is to each of the eight types' usual speed and movement (shares that sum to 1), not off its name.
#     A pitch between two types gets numbers between them, and a pitch that slides from one to the other never jumps. LEVERs, all 0 when missing:
#     mid (inches, the bat's middle) and slope (inches a foot of height, about 2.55 ft): how the bat's middle differs from SWING.meet's
#     up, low, inside, outside: feet added to where the bat's error starts to widen (SWING.missAt)
#     off: added to how much wider the error gets off the plate (TYPE.chase), whatever the pitch's grade
#     reach, core: the bat's reach and the fair core x e^this.  lift: degrees of launch.  loss: the off-centre loss x e^this
#   SWING.squareOff: a hitter with a better Barrel also meets a fair ball nearer the bat's middle: its offset x bat.square^squareOff.
import sys
C = sys.argv[1]
def ed(a, b, n=1, f='pitch.js'):
    p = f'{C}/js/core/{f}'; j = open(p).read(); assert j.count(a) == n, (f, j.count(a), a[:70]); open(p, 'w').write(j.replace(a, b))
ed("  function missEdge(w, pitch) {", """  // How much this pitch is each of the eight types, by its own speed and movement (4b21).
  let nearP = null, nearA = null, nearW = null;
  function near(w, pitch, k) {
    const N = T().SWING.near; if (!N) return 0;
    if (nearP !== pitch || nearA !== w.p) {
      const gap = fastball(w, pitch.fade) - pitch.speed, h = pitch.hx * (w.throws === 'R' ? 1 : -1); let s = 0; nearW = {}; nearP = pitch; nearA = w.p;
      const D = {}; let m = 1e9; for (const t in N.at) { const c = N.at[t], a = (gap - c[0]) / N.sd[0], b = (pitch.vz - c[1]) / N.sd[1], e = (h - c[2]) / N.sd[2]; D[t] = (a * a + b * b + e * e) / (2 * N.tau * N.tau); if (D[t] < m) m = D[t]; }
      for (const t in D) s += nearW[t] = Math.exp(m - D[t]); for (const t in D) nearW[t] /= s;
    }
    const V = N.by[k]; if (!V) return 0; let o = 0; for (const t in V) o += nearW[t] * V[t]; return o;
  }
  function missEdge(w, pitch) {""")
ed("- B.rise * (pitch.vz - 8) : 0;", "- B.rise * (pitch.vz - 8) + near(w, pitch, 'mid') - near(w, pitch, 'slope') * (pitch.z - 2.55) : 0;")
ed("? M.inside : M.outside), up = z", "? M.inside + near(w, pitch, 'inside') : M.outside + near(w, pitch, 'outside')), up = z")
ed("+ (up ? M.up : M.low + (M.lowFast", "+ (up ? near(w, pitch, 'up') : near(w, pitch, 'low')) + (up ? M.up : M.low + (M.lowFast")
ed("    const loc = S.edgeSd * Math.max(0, edge + S.edgeFrom) + S.chaseSd * chase * Math.max(0, edge);", "    const loc = S.edgeSd * Math.max(0, edge + S.edgeFrom) + S.chaseSd * Math.max(0, chase + near(w, pitch, 'off')) * Math.max(0, edge);")
ed("[velo * life * cost * tilt * path * own, read.contactSd, m, mb * bite, chase]", "[velo * life * cost * tilt * path * own, read.contactSd, m, mb * bite, Math.max(0, chase + near(w, pitch, 'off'))]")
ed("const radius = S.radius * T().TYPE[pitch.type].reach *", "const radius = S.radius * T().TYPE[pitch.type].reach * Math.exp(near(w, pitch, 'reach')) *")
j = open(f'{C}/js/core/pitch.js').read(); a = "S.fairShare[pitch.type] * (g.strikes >= 2"; b = "F[pitch.type] * (two ?"; assert j.count(a) == 1 and j.count(b) == 1; ed(a, "S.fairShare[pitch.type] * Math.exp(near(w, pitch, 'core')) * (g.strikes >= 2"); ed(b, "F[pitch.type] * Math.exp(near(w, pitch, 'core')) * (two ?")
ed("(foul ? S.foulLoss : 1) * cl * sq", "(foul ? S.foulLoss : 1) * Math.exp(near(w, pitch, 'loss')) * cl * sq")
ed("T().TYPE[pitch.type].lift - (pitch.shape || 0)", "T().TYPE[pitch.type].lift + near(w, pitch, 'lift') - (pitch.shape || 0)")
ed("const offQ = foul ? offB : offB / fs;", "const offQ = (foul ? offB : offB / fs) * (S.squareOff && !foul ? Math.pow(w.b.bat.square, S.squareOff) : 1);")
ed("    pathMiss: null,", "    near: null, squareOff: 0, // 4b21\n    pathMiss: null,", f='tune.js')
