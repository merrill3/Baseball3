# Turns a salted copy into a probe: every swing leaves what its miss, foul or ball in play rested on (B3.s9, 18 numbers a swing; hook9.js writes them beside the season as .s9). No random number is drawn, so the season is the same.   python3 probe9.py COPY
#   type, strikes, mean, k (every factor on the spread but the ones below), the hitter's own part, his factor on place, the bite, TYPE.chase as played, effort, the share by strikes, timing error / missMs, the bat's reach (0: mistimed past missMs), the fair core, speed, off, result (0 miss, 1 glancing foul, 2 foul past the lines, 3 in play), feet inside, z
#   and apart (B3.q9, .q9), the hitter's Barrel as the engine uses it (bat.square: the loss off center x this)
import sys
p = sys.argv[1] + '/js/core/pitch.js'; j = open(p).read()
def ed(a, b):
    global j; assert j.count(a) == 1, (j.count(a), a); j = j.replace(a, b)
ed('return { mean: mean, sd: sd, sd50: sd50,', 'return { p9: [velo * life * cost * tilt * path, read.contactSd, m, mb * bite, chase], mean: mean, sd: sd, sd50: sd50,')
ed('  function resolve(g, pitch, swing) {', "  function resolve(g, pitch, swing) {\n    B3.c9 = null; const o = resolve9(g, pitch, swing), c = B3.c9;\n    if (c) { c[15] = o.r === 'S' ? 0 : o.r === 'X' ? 3 : o.contact ? 2 : 1; const A = B3.s9 = B3.s9 || []; for (const v of c) A.push(v); (B3.q9 = B3.q9 || []).push(who(g).b.bat.square); }\n    return o;\n  }\n  function resolve9(g, pitch, swing) {")
ed('    if (Math.abs(tm) > S.missMs || Math.abs(off) > radius) return out; // whiff\n', "    B3.c9 = [['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].indexOf(pitch.type), g.strikes, e.mean, e.p9[0], e.p9[1], e.p9[2], e.p9[3], e.p9[4], Math.max(0.5, 1 + S.effort * z), short, v, Math.abs(tm) > S.missMs ? 0 : radius, 0, pitch.speed, off, 0, w.bats === 'R' ? -pitch.x : pitch.x, pitch.z];\n    { const ty = T().PIT.velo * B3.data.PITCH[pitch.type].v; B3.c9[12] = radius * S.foulBack * Math.pow(S.foulRef / (ty + S.foulSpeedShare * (pitch.speed - ty)), S.foulPow) * Math.max(0, 1 - S.timeFoul * v * v); }\n    if (Math.abs(tm) > S.missMs || Math.abs(off) > radius) return out; // whiff\n")
if 'S.fairShare' in j: ed('* Math.max(0, 1 - S.timeFoul * v * v); }', '* (S.fairShare ? S.fairShare[pitch.type] * (g.strikes >= 2 ? S.fairShare.two : 1) : 1) * Math.max(0, 1 - S.timeFoul * v * v); }')   # the trial's copy (trial.patch)
open(p, 'w').write(j)
