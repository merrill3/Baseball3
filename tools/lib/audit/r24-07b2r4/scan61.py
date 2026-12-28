# 7b2r4 (561): build61.py's three numbers scanned on 24-25 (sum of ((told-MLB)/(luck and 2 points for tries, 1 for outs))^2 over every kind and out), and the best told on 2026.   python3 -W ignore scan61.py
from build61 import *
KK=[k for k in KIND if k!='f12']
def job(k):
    o={}
    for y,ys in (('A',(2024,2025)),('B',(2026,))):
        x=frame(ys,k)
        for u in (0,1,2):
            z=x[x.outs==u]
            if z.id.nunique()<40: continue
            d=Data(z); p,n=100*d.t.mean(),d.n; T=d.t.sum(); q=100*d.o.sum()/T; sp=(p*(100-p)/n+4)**.5; sq=((max(q,50/T)*(100-q)/T)+1)**.5
            for a in [(s,v,c) for s in (.2,.25,.33) for v in (.4,.5,.6,.7) for c in (0,.15,.3,.45)]+['ours']: r=told(z,k,u,*(A if a=='ours' else a),a=='ours'); o[(y,a)]=o.get((y,a),0)+((r[0]-p)/sp)**2+((r[1]-q)/sq)**2
    return o
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job,KK)
    S={}
    for r in R:
        for a,v in r.items(): S[a]=S.get(a,0)+v
    b=sorted((v,a) for a,v in S.items() if a[0]=='A')
    for v,a in b[:6]+[x for x in b if x[1][1]=='ours']: print('sure, unsure, care %s: 24-25 %.0f, 2026 %.0f'%(a[1],v,S[('B',a[1])]),'| by kind, 24-25: '+', '.join('%s %.0f'%(k,r[a]) for k,r in zip(KK,R)))
