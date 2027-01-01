# 7b2y3c2 (740): arms/y5.json = y4 plus ERR.drop.outBall, read from out/two740.txt; y5n its null copy, from y4n.   python3 -I arm740.py
import json,os; H=os.path.dirname(os.path.abspath(__file__)); L=[l for l in open(H+'/out/two740.txt') if l.startswith('  by plan.md')]; assert len(L)==1
w=json.loads(L[0][L[0].index('{'):]); w={'popup' if k=='pop' else k:v for k,v in w.items()}
for a,b in (('y4','y5'),('y4n','y5n')): x=json.load(open(H+'/../r24-07b2y3c/arms/%s.json'%a)); x['ERR.drop']['outBall']=w; json.dump(x,open(H+'/arms/%s.json'%b,'w'))
print(w)
