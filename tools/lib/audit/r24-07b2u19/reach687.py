# 7b2u19 part 4: is there a point on paper that meets the rule of 684a? Outcomes redrawn on the logged tries of ARM (675 to 682): held at MLB's rate by feet, one coin, one level; all rows by 686's reader. Who goes is unchanged.   python3 -W ignore reach687.py ARM [shift] > out/reach-ARM.txt
from lib687 import *; from scipy.optimize import minimize; import copy
arm=sys.argv[1]; SH=float(sys.argv[2]) if len(sys.argv)>2 else 0; S=S12 if len(sys.argv)>3 else S8; L=json.load(open(HB+'/rule684.json')); M=lists(); l=lev5(arm); A,LV=l['after'][0],l['level'][0]; O=oursT(arm,S); DS=SH*np.polyfit(O.d,O.s,1)[0]; O['d']+=SH; O['margin']-=DS      # SH: every runner that many feet farther from second from release on
mm=M.d.mean(); mo=O.d.mean(); c=np.arange(-8,8.1,2); hb=np.array([M.is_throw_held[((M.d-mm)>=v-1)&((M.d-mm)<v+1)].mean() for v in c]); held=lambda d:np.interp(d-mo,c,hb)
print('held of 100 by feet from the mean: '+' '.join('%+d:%.0f'%z for z in zip(c,100*hb)),'| on our tries %.1f (MLB %.1f)'%(100*held(O.d.values).mean(),100*M.is_throw_held.mean()))
R={k:v for p in ('rows','guard') for k,v in L[p].items()}; x=(O.d-mo).values; lo=O['pop'].values
F5=[k for k in L['rows'] if k.startswith('caught, catchers fifth')]
def odds(a,lv,h): return (1-h*held(O.d.values))*ndtr(-(O.margin.values+lv)/a)
def aims(p):
    r=[(100*p[(x>=q-1)&(x<q+1)].mean(),*R['caught, %+d ft from the mean'%q]) for q in (-4,-2,0,2,4,6)]; r.append((100*p.mean(),*R['caught'])); g=pd.DataFrame(dict(c=O.c.astype(str)+'/'+O.y.astype(str),p=p,q=lo)).groupby('c').agg(n=('p','size'),p=('p','mean'),q=('q','mean')); g=g[g.n>=15].sort_values('q'); th=np.minimum((np.cumsum(g.n)/g.n.sum()*5).astype(int),4); f=[100*np.average(g.p[th==i],weights=g.n[th==i]) for i in range(5)]
    y=sorted([R[k][0] for k in F5]); r.append((abs(f[4]-f[0]),y[-1]-y[0],1.5)); return r
def loss(v,h): return sum(((a-m)/e)**2 for a,m,e in aims(odds(v[0],v[1],h)))
pts={}
for n,h in (('no held ball',0),('held ball',1)):
    f=minimize(loss,[.2,LV],args=(h,),method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-3)); pts[n]=(f.x[0],f.x[1],h); print('fit, %-13s coin %.4f (was %.4f), level %+.3f (was %+.3f), sum of squares %.1f on 8 aims (as played %.1f) | bins %s; caught %.1f; fifths apart %.1f'%(n,f.x[0],A,f.x[1],LV,f.fun,loss((A,LV),0),*[' '.join('%.1f'%a[0] for a in aims(odds(*f.x,h))[:6])],*[a[0] for a in aims(odds(*f.x,h))[6:]]))
Z=[season((DR,arm,s)) for s in S]; pts={'as played':None,**pts}; J=[k for k in L['rows']]; G=['caught']
for n,p in pts.items():
    acc={}; N=1 if p is None else 20
    for d in range(N):
        rng=np.random.default_rng(6870+d); Y=[]
        for z in Z:
            z=dict(z); t=z['t'].copy(); q1=t.base==1; t.loc[q1,'d']+=SH; t.loc[q1,['T2','gain']]-=SH; t.loc[q1,'margin']-=DS
            if p: q=(t.base==1).values; o=(1-p[2]*held(t.d.values))*ndtr(-(t.margin.values+p[1])/p[0]); t['out']=np.where(q,rng.random(len(t))<o,t.out).astype(int)
            z['t']=t; Y.append(z)
        feet(arm); r=ours(Y,lev5(arm)['feet'],halves=6,rng=rng); r.update(tens(Y)); k=pd.concat([z['t'] for z in Y]); r['caught']=(100*k.out[k.base==1].mean(),0)
        for q in J+G: acc.setdefault(q,[]).append(r[q][0])
    E=rows30(arm,S); off={q:(np.mean(acc[q])-R[q][0])/np.hypot(R[q][1],E[q][1]*(len(S)/4)**.5) for q in J+G}      # ours' error as on four seasons, as judged
    p2=[q for q in J if abs(off[q])>2]; p3=[q for q in J if abs(off[q])>3]
    print('%s, %s: past two %d, past three %d; caught %.1f (%+.1f): %s'%(arm,n,len(p2),len(p3),np.mean(acc['caught']),off['caught'],'MEETS THE RULE' if len(p2)<=L['K'] and not p3 and abs(off['caught'])<=3 else 'DOES NOT')); print('   '+'; '.join('%s %.2f for %.2f (%+.1f)'%(q.strip(),np.mean(acc[q]),R[q][0],off[q]) for q in J if abs(off[q])>1.2))
