# A point from a swing's levers and a ball's.   python3 point.py SWING.json BALL.json|- VELOSD OUT.json     (a file of fits: its last one)
import json, sys; f = lambda p: (lambda L: L if 'SWING.meet' in L else list(L.values())[-1])(json.load(open(p))); s, b, v, o = sys.argv[1:]; L = f(s); B = {} if b == '-' else f(b)
for k, x in B.items():
    if k.endswith('.lift') or k in ('SWING.offCore', 'SWING.early', 'SWING.rollOver', 'SWING.heightLA', 'SWING.attack', 'SWING.collision', 'SWING.depthBat', 'SWING.offInches', 'SWING.depthLA', 'SWING.depthLoss', 'SWING.offUnder', 'SWING.lateLoss'): L[k] = x
L['SWING.veloSd'] = float(v); json.dump(L, open(o, 'w'), indent=1)
