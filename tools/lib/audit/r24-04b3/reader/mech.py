# The crude mechanism, in a scratch copy only: the umpire's edge moves a fixed step a ball and a strike (2 numbers on top of 4b4's callOut). Swings and zone % by count need no code: CPU.swing.line, .take and CPU.pitch.zone are there.   python3 mech.py COPY
import sys; c = sys.argv[1]
def sub(f, a, b): s = open(f).read(); assert s.count(a) == 1, (f, a); open(f, 'w').write(s.replace(a, b))
sub(c + '/js/core/pitch.js', 'P.callRound) - P.callOut - frame;', 'P.callRound) - P.callOut - P.callBall * g.balls - P.callStrike * g.strikes - frame;')
sub(c + '/js/core/tune.js', '    callOut: 0, ', '    callBall: 0, callStrike: 0, // feet the called edge moves out a ball, a strike (a trial)\n    callOut: 0, ')
print('mechanism in', c)
