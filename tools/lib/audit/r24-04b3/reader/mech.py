# The crude mechanism, in a scratch copy only: the umpire's edge moves a fixed step a ball and a strike (2 numbers on top of 4b4's callOut). Swings and zone % by count need no code: CPU.swing.line, .take and CPU.pitch.zone are there.   python3 mech.py COPY
import sys; c = sys.argv[1]
def sub(f, a, b): s = open(f).read(); assert s.count(a) == 1, (f, a); open(f, 'w').write(s.replace(a, b))
if len(sys.argv) < 3: sub(c + '/js/core/pitch.js', 'P.callRound) - P.callOut - frame;', 'P.callRound) - P.callOut - P.callBall * g.balls - P.callStrike * g.strikes - frame;')
if len(sys.argv) < 3: sub(c + '/js/core/tune.js', '    callOut: 0, ', '    callBall: 0, callStrike: 0, // feet the called edge moves out a ball, a strike (a trial)\n    callOut: 0, ')
print('mechanism in', c)
if len(sys.argv) > 2 and sys.argv[2] == 'type':                         # a second copy: the hitter's line also moves by the pitch's family (3 numbers): fastballs, breaking, off-speed
    sub(c + '/js/core/manager.js', 'const line = S.line[d.balls][k] +', 'const line = S.line[d.balls][k] + S.lineType[{ FF: 0, SI: 0, FC: 0, SL: 1, ST: 1, CU: 1 }[g.pitch.type] === undefined ? 2 : { FF: 0, SI: 0, FC: 0, SL: 1, ST: 1, CU: 1 }[g.pitch.type]] +')
    sub(c + '/js/core/tune.js', '      eyeRound: 0, ', '      lineType: [0, 0, 0], // feet the line moves out by family (a trial)\n      eyeRound: 0, ')
