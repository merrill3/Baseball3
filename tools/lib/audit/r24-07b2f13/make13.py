# 7b2f13 (667), part 1: the levers of mlb3 from 666's fitted table (../r24-07b2f12/out/fit12.txt) and mix13.py's two depths (mix13.json, once it is there); then hb3.json, P3.json. adj13.json: the reader's shortfall, added once (plan.md).   python3 -I make13.py
import re,json,os; A='../'; h=json.load(open(A+'r24-07b2w/arms/hbfw2.json')); P=json.load(open(A+'r24-07b2f6/arms/P0.json')); PO={'third':'3B','short':'SS','second':'2B','first':'1B'}; T={'empty':{'R':{},'L':{}},'first':{'R':{},'L':{}}}
for l in open(A+'r24-07b2f12/out/fit12.txt'):
    m=re.match(r'\s+(nobody on|man on first)\s+v (R|L) (\w+)\s+\d+ MLB\s+([\d.]+)\s+([\d.]+) \(',l)
    if m: T['empty' if m[1]=='nobody on' else 'first'][m[2]][PO[m[3]]]=[float(m[5]),float(m[4])]   # deep, across
adj=json.load(open('adj13.json')) if os.path.exists('adj13.json') else {}
for k,v in adj.items(): s,b,p=k.split('.'); T[s][b][p]=[max(.05,round(T[s][b][p][i]+v[i],2)) for i in (0,1)]
if os.path.exists('mix13.json'):
    for s,v in json.load(open('mix13.json')).items(): T[s]['L']['3B']=v
T['other']=T['empty']; assert all(len(T[s][b])==4 for s in T for b in 'RL'); S={'inf':{'P':[7.5,7.5]},'by':T}; h['BALL.spot.inf']=json.load(open(A+'r24-07b2f11/meas2.json'))['BALL.spot.inf']; h['BALL.spot.by']=T; json.dump(h,open('hb3.json','w')); p=dict(h); 
for k in ('BALL.quick','BALL.after','BALL.way'): p[k]=P[k]
json.dump(p,open('P3.json','w')); print(json.dumps(T,indent=None))
