# A fitted variant and its launch numbers as levers for season.js.   arm.py FIT.json VARIANT heightLA "lift x 8" OUT.json
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(H + '/../r24-04b9/point.json')); p = json.load(open(sys.argv[1]))[sys.argv[2]]; T = 'FF SI FC SL ST CU CH FS'.split()
L['SWING.meet'] = dict(at=p['M0'], height=p['K'], rise=p['R']); L['SWING.missAt'] = {**L['SWING.missAt'], 'up': p['U'], 'low': p['L'], 'lowFast': p.get('Lf', 0)}
for i, t in enumerate(T): L[f'TYPE.{t}.reach'] = round(L[f'TYPE.{t}.reach'] * p['reach'][i], 4); L[f'TYPE.{t}.lift'] = float(sys.argv[4].split()[i])
s = p['strikes']; L['SWING.noStrike'] = round(L['SWING.noStrike'] * s[0], 4); L['SWING.oneStrike'] = round(L['SWING.oneStrike'] * s[1], 4); L['SWING.twoStrike'] = [round(L['SWING.twoStrike'][0] * s[2], 4), 1]; L['SWING.heightLA'] = float(sys.argv[3])
json.dump(L, open(sys.argv[5], 'w'), indent=1)
