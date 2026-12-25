# 4b19's slow swings on 4b14's copy, off until set (SWING.slow null).   python3 lever19.py COPY
#   SWING.slow: a swing's own speed, mph over the hitter's usual (bat.batSpeed, his median) = e^(own x hidden number) x (up + w - tail x (how far w is under -tip)^bend), w = batSd x z - I
#     I, how badly it was fooled or how far it reaches: late[fast, slow] a ms late past from[..] (soft: over that many ms) + early a ms early past back + reach x (feet off the plate + near)^pow + two with two strikes.
#     climb: degrees of launch a mph of own speed (a slow bat is caught before it climbs). effortBar's own strength is read from this speed too.
#   It draws no random number: z is the draw a swing's speed always had. bat.steady, hidden, from the player's id: how much a hitter's own swings differ.
import sys
C = sys.argv[1]
def ed(f, a, b, n=1):
    p = f'{C}/js/core/{f}'; j = open(p).read(); assert j.count(a) == n, (f, j.count(a), a); open(p, 'w').write(j.replace(a, b))
ed('ratings.js', "    bat.highLow = player.id", "    bat.steady = player.id === undefined || player.id === null ? 0 : idZ({ id: (B3.SALT || '') + player.id }, 'steady'); // 4b19: how much the hitter's own swings differ (hidden, from the id)\n    bat.highLow = player.id")
ed('pitch.js', "    const bat = w.b.bat.batSpeed + S.batSd * z - (two ? S.twoStrike[1] : 0);", """    const SL = S.slow; let dv = S.batSd * z;
    if (SL) {
      const i = pitch.type === 'FF' || pitch.type === 'SI' || pitch.type === 'FC' ? 0 : 1, soft = (x) => SL.soft * (x / SL.soft > 30 ? x / SL.soft : Math.log(1 + Math.exp(x / SL.soft)));
      const I = SL.late[i] * soft(tm - SL.from[i]) + SL.early * soft(SL.back - tm + SL.from[i]) + SL.reach * Math.pow(Math.max(0, B3.data.zoneEdge(pitch.x, pitch.z) + SL.near), SL.pow) + (two ? SL.two : 0);
      const y = dv - I; dv = Math.exp((SL.own || 0) * (w.b.bat.steady || 0)) * (SL.up + y - SL.tail * Math.pow(Math.max(0, -y - SL.tip), SL.bend));
    }
    const bat = w.b.bat.batSpeed + dv - (two ? S.twoStrike[1] : 0), hard = SL ? dv / 3.8 : z;""")
ed('pitch.js', "(S.effortBar || 0) * z)", "(S.effortBar || 0) * hard)")
ed('pitch.js', "+ S.heightLA * (pitch.z - 2.55) + dLA +", "+ S.heightLA * (pitch.z - 2.55) + dLA + (SL && SL.climb ? SL.climb * clamp(dv, -16, 8) : 0) +")
ed('tune.js', "    highLow: 0, ", "    steady: 0,         // 4b19: hidden, from the id (ratings.js)\n    highLow: 0, ")
ed('tune.js', "    pathMiss: null,", "    slow: null, // 4b19\n    pathMiss: null,")
