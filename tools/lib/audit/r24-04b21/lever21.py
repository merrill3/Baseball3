# 4b21's levers in a copy of the engine (never in js/); each is off until set.   python3 lever21.py COPY
#   SWING.meet.by {TYPE: {at, height}}: the bat's middle on its own line for a type.  SWING.missAt.by {TYPE: {up, low, inside, outside}}: feet added to where the bat's error starts to widen.  TYPE.X.loss: the off-centre loss x this.  TYPE.X.early: ms a slow pitch is met further in front when it isn't read.
import sys; p = sys.argv[1] + '/js/core/pitch.js'; s = open(p).read()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("me = B ? B.at - B.height * (pitch.z - 2.55) - B.rise * (pitch.vz - 8) : 0;", "BY = B && B.by && B.by[pitch.type], me = BY ? BY.at - BY.height * (pitch.z - 2.55) : B ? B.at - B.height * (pitch.z - 2.55) - B.rise * (pitch.vz - 8) : 0;")
rep("? M.inside : M.outside), up = z", "? M.inside + (E.inside || 0) : M.outside + (E.outside || 0)), up = z"); rep("const M = T().SWING.missAt, Z = B3.data.ZONE, x = pitch.x, z = pitch.z;\n    if (!M) return B3.data.zoneEdge(x, z);", "const M = T().SWING.missAt, Z = B3.data.ZONE, x = pitch.x, z = pitch.z;\n    if (!M) return B3.data.zoneEdge(x, z);\n    const E = M.by && M.by[pitch.type] || {};")
rep("(up ? M.up : M.low + (M.lowFast", "((up ? E.up : E.low) || 0) + (up ? M.up : M.low + (M.lowFast")
rep("(foul ? S.foulLoss : 1) * cl * sq", "(foul ? S.foulLoss : 1) * (T().TYPE[pitch.type].loss || 1) * cl * sq")
rep("(T().TYPE[pitch.type].foolTime ? fool(pitch.move) : 1);", "(T().TYPE[pitch.type].foolTime ? fool(pitch.move) : 1) + (T().TYPE[pitch.type].early || 0) * unread(w, pitch);")
open(p, 'w').write(s)
# SWING.squareOff: Barrel also brings a fair ball nearer the bat's middle: its offset x bat.square^squareOff (exit speed and launch both read it).
s = open(p).read(); rep("const offQ = foul ? offB : offB / fs;", "const offQ = (foul ? offB : offB / fs) * (S.squareOff && !foul ? Math.pow(w.b.bat.square, S.squareOff) : 1);"); open(p, 'w').write(s)
# TYPE.X.dull: a loss that grows in a straight line with how far off the middle the ball is met (loss grows with the third power, so it falls on the worst balls only). Below 0: kept.
s = open(p).read(); rep("const lossOff = Math.min(0.9, (foul", "const lossOff = Math.min(0.9, (T().TYPE[pitch.type].dull || 0) * Math.min(1, Math.abs(u)) + (foul"); open(p, 'w').write(s)
