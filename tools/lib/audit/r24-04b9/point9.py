# Lever files from fit9.py's numbers.   python3 point9.py OUT.json in= out= up= low= round= cFF= cSI= cSC= two= xSI= xFC= reach=FF,SI,FC,SL,ST,CU,CH,FS share=none,one,two     (what isn't named stays as today)
import sys, json; from math import exp
o = dict(a.split('=') for a in sys.argv[2:]); f = lambda k: float(o.get(k, 0)); T = 'FF SI FC SL ST CU CH FS'.split(); L = {}
if 'in' in o: L['SWING.missAt'] = dict(inside=f('in'), outside=f('out'), up=f('up'), low=f('low'), round=f('round'))
if 'two' in o: c = dict(FF=f('cFF'), SI=f('cSI'), SL=f('cSC'), CH=f('cSC')); L['SWING.fairShare'] = {**{t: round(exp(c.get(t, 0)), 4) for t in T}, 'two': round(exp(f('two')), 4)}
if 'reach' in o: L.update({f'TYPE.{t}.reach': float(v) for t, v in zip(T, o['reach'].split(','))})
for t in ('SI', 'FC'):
    if 'x' + t in o: L[f'TYPE.{t}.chase'] = round(.7 + f('x' + t), 3)
if 'share' in o: a, b, c = map(float, o['share'].split(',')); L.update({'SWING.noStrike': a, 'SWING.oneStrike': b, 'SWING.twoStrike': [c, 1]})
json.dump(L, open(sys.argv[1], 'w'), indent=1); print(json.dumps(L))
