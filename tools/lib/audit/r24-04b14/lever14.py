# 4b14's two levers on 4b13's copy, off until set, and a probe that says who swung (B3.s14: batter, Swing Path, high-low number, Contact's spread, the swing's spread; hook14.js writes it as .s14).   python3 lever14.py COPY
#   SWING.pathMiss { at: [ft ..], fast: [..], slow: [..] }: a hitter's miss spread x e^(Swing Path x the knots' value at the pitch's height): what a steeper bat costs, by height.
#   SWING.highLow { sd, mid, most }: the spread x e^(t x sd x (feet above mid, at most `most` either way)), t hidden, from the player's id (B3.ratings.idZ, 'highLow'). Above 0: beaten up high.
#   SWING.evenH: the league's misses held: the two together, x, count as x - evenH x^2.
#   Both sit in sd only, never in sd50: misses and fouls move, how well the ball is met stays the league's. Neither draws a random number.
import sys
C = sys.argv[1]
def ed(f, a, b):
    p = f'{C}/js/core/{f}'; j = open(p).read(); assert j.count(a) == 1, (f, j.count(a), a); open(p, 'w').write(j.replace(a, b))
ed('ratings.js', "    bat.swingPath = tendZ(tendencyOf(player, 'swingPath'));", "    bat.swingPath = tendZ(tendencyOf(player, 'swingPath'));\n    bat.highLow = player.id === undefined || player.id === null ? 0 : idZ({ id: (B3.SALT || '') + player.id }, 'highLow'); // 4b14: a high-ball or a low-ball hitter (hidden, from the id)")
ed('pitch.js', "    const sd = sdOf(read.contactSd, m, mb);", """    const PM = S.pathMiss, HL = S.highLow, fastP = pitch.type === 'FF' || pitch.type === 'SI' || pitch.type === 'FC';
    const byH = (PM ? sp * knots(PM.at, fastP ? PM.fast : PM.slow, pitch.z) : 0) + (HL ? HL.sd * (w.b.bat.highLow || 0) * clamp(pitch.z - HL.mid, -HL.most, HL.most) : 0);
    const own = byH ? Math.exp(byH - (S.evenH || 0) * byH * byH) : 1; // evenH: a wider spread costs a little more than a tighter one saves
    const sd0 = sdOf(read.contactSd, m, mb), sd = sd0 * own;""")
ed('pitch.js', "=== T().BAT.contactSd ? sd : sdOf(", "=== T().BAT.contactSd ? sd0 : sdOf(")
ed('pitch.js', "return { p9: [velo * life * cost * tilt * path,", "return { p9: [velo * life * cost * tilt * path * own,")
ed('pitch.js', "(B3.q9 = B3.q9 || []).push(who(g).b.bat.square);", "(B3.q9 = B3.q9 || []).push(who(g).b.bat.square); { const q = B3.s14 = B3.s14 || [], M = B3.m14 = B3.m14 || {}, sd = g.teams[g.half], id = String(sd.lineup[sd.spot].id || sd.lineup[sd.spot]), w = who(g).b.bat; if (M[id] === undefined) M[id] = Object.keys(M).length; q.push(M[id], w.swingPath || 0, w.highLow || 0, w.contactSd / T().BAT.contactSd, B3.sd14); }")
ed('pitch.js', "    const e = expect(g, pitch);\n    // With two strikes", "    const e = expect(g, pitch); B3.sd14 = e.sd;\n    // With two strikes")
ed('tune.js', "    swingPath: 0       // tendency", "    highLow: 0,        // 4b14: hidden, from the id (ratings.js); without this row tune.js's merge drops it\n    swingPath: 0       // tendency")
ed('tune.js', "    pathSd: [0, 0.005],", "    pathMiss: null, highLow: null, evenH: 0, // 4b14\n    pathSd: [0, 0.005],")
