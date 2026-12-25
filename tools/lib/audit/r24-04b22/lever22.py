# 4b22's levers on 4b19's copy, off until set.   python3 lever22.py COPY
#   SWING.pathFade: the tilt a steeper swing gives the ball, pathLA x Swing Path, x max(0, 1 - pathFade x lost); lost = the share of this swing's most exit speed the ball lost. 0: as v2.
#   SWING.loft [square, bad]: a hitter's own launch, degrees for one SD of a hidden number (bat.loft, from the player's id): square + bad x lost. null: none.
#   Neither draws a random number: exit speed is worked out before launch already.
import sys
C = sys.argv[1]
def ed(f, a, b):
    p = f'{C}/js/core/{f}'; j = open(p).read(); assert j.count(a) == 1, (f, j.count(a), a); open(p, 'w').write(j.replace(a, b))
ed('ratings.js', "    bat.highLow = player.id", "    bat.loft = player.id === undefined || player.id === null ? 0 : idZ({ id: (B3.SALT || '') + player.id }, 'loft'); // 4b22: the hitter's own launch (hidden, from the id)\n    bat.highLow = player.id")
ed('pitch.js', "    const la = S.attack + S.pathLA * path +", "    const lost = clamp(1 - ev / top, 0, 1), LF = S.loft; // 4b22: a ball met square leaves along the bat's path, a badly met one by where it was struck\n    const la = S.attack + S.pathLA * path * (S.pathFade ? Math.max(0, 1 - S.pathFade * lost) : 1) + (LF ? (w.b.bat.loft || 0) * (LF[0] + LF[1] * lost) : 0) +")
ed('tune.js', "    highLow: 0, ", "    loft: 0,           // 4b22: hidden, from the id (ratings.js)\n    highLow: 0, ")
ed('tune.js', "    pathMiss: null,", "    pathFade: 0, loft: null, // 4b22\n    pathMiss: null,")
