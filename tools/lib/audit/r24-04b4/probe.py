# Turns a trial copy into a probe: before every swing choice it notes what the choice and the call rest on (no random number drawn, so the season is the same).   python3 probe.py COPY
import sys
def ed(p, L):
    j = open(p).read()
    for a, b in L: assert j.count(a) == 1, a; j = j.replace(a, b)
    open(p, 'w').write(j)
C = sys.argv[1]
ed(C + '/js/core/pitch.js', [('  function look(g, pitch) {', '  function look(g, pitch, note) {'), ('    return { x: x, z: z, edge: roundEdge(x, z, C.eyeRound)', '    if (note) return { x: x, z: z, off: lay - w.b.bat.judgeLean - rush - side, sd: sd, frame: clamp(w.c.fld.framing, -T().PITCH.framingCap, T().PITCH.framingCap), left: w.bats === "L" ? 1 : 0 };\n    return { x: x, z: z, edge: roundEdge(x, z, C.eyeRound)')])
ed(C + '/js/core/manager.js', [("      // Early in the count he sometimes takes whatever comes", "      { const p = g.pitch, q = B3.pitch.look(g, p, true); (B3.probe = B3.probe || []).push(p.x, p.z, q.x, q.z, q.off, q.sd, q.frame, S.line[d.balls][k] + agg * S.agg[k] * bat.judgeLean / B3.tune.BAT.judgeLean, S.take[d.balls][k] * (1 - S.aggTake * agg), ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].indexOf(p.type), 3 * d.balls + d.strikes, q.left); }\n      // Early in the count he sometimes takes whatever comes")])
