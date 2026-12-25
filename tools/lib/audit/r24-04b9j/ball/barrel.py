# Barrel's worth on the same seeds in today's engine and in k4, and the paired difference.   W5=DIR python3 barrel.py
import json,os,statistics as st
S=os.environ['W5']+'/'
def g(a,s):
    p=f'{S}w-{a}-{s}.json'
    if not(os.path.exists(p) and os.path.getsize(p)): return None
    q=json.load(open(p)); x=q['rows'][0]; assert x['name']=='barrel'; return [x['v'][k]-q['base'][k] for k in ('runs','LW','HR','K')]
P=[(g('today',s),g('k4',s)) for s in range(21,69)]; P=[x for x in P if x[0] and x[1]]; f=lambda v:'%+.3f (%.3f)'%(st.mean(v),st.stdev(v)/len(v)**.5)
print(len(P),'shared seeds of 1,500 games; ten points of Barrel')
for i,n in enumerate(('runs','linear weights','homers','strikeouts')): print('%-15s today %s  k4 %s  k4 less today %s'%(n,f([p[0][i] for p in P]),f([p[1][i] for p in P]),f([p[1][i]-p[0][i] for p in P])))
