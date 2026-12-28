# 7b2r (549): the same model (tagfit.py) for runners on a hit: MLB's own balls, our clock as if he left on contact in both games (start49.py's m0, mean over eight draws, so our luck washes out). With two out he does leave on contact, so there the clock's error is the throw's and the way's; what more he lacks with fewer out is his start. No full counts. Tested on our own rule on the same balls (one draw taken for its outcome). python3 -W ignore hitfit.py
import sys; sys.argv=['x','o8']
import same49; _s=same49.same; same49.same=lambda *a,**k:_s('o8')
from start49 import *; from apart49 import nm,F,Z,PZ
r=np.random.default_rng(2); d['key']=d.ab.astype(str)+d.kind; g=d.groupby('key'); a=g.first()[['kind','ab','outs','y','la','p','v','pos','tried','out','occ','L'] if 'L' in d else ['kind','ab','outs','y','la','p','v','pos','tried','out','occ']].copy()
d['wm']=d.m0*d.w; d['wt']=d.u_true*d.w; a['m']=g.wm.sum()/g.w.sum(); a['mt']=g.wt.sum()/g.w.sum(); q=d[d.w>0].assign(r=lambda x:r.random(len(x))**(1/x.w)).sort_values('r').groupby('key').tail(1).set_index('key'); a['ugo']=q.ugo.reindex(a.index).astype(float); a['uout']=(q.uout*q.ugo).reindex(a.index).astype(float); a=a[a.m.notna()&a.ugo.notna()]; a.to_pickle('/root/w9/hits.pkl')
def cells(x,m,t,o): k=np.round(x[m].clip(-3,4)/.1)*.1; return pd.DataFrame(dict(m=k,h=(x[t]==0)*1.,s=((x[t]==1)&(x[o]==0))*1.,o=x[o]*x[t])).groupby('m',as_index=False).sum()
def P(p,m): c0,ls,lt,c,n=p; M=m[:,None]+c0+np.exp(ls)*Z[None]; st=1/(1+np.exp(-n)); g=(1-st)*F((M-c)/np.exp(lt)); q=1/(1+np.exp(np.clip(M/.07,-50,50))); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
def nll(p,C):
    if not(-4<p[1]<1 and -4<p[2]<1.2 and -9<p[4]<2 and abs(p[0])<4): return 1e9
    h,s,o=P(p,C.m.values); return -(C.h*np.log(h+1e-9)+C.s*np.log(s+1e-9)+C.o*np.log(o+1e-9)).sum()
def best(C,full=True): return min((nm(lambda p:nll(p,C),x0) for x0 in (([-.4,-.7,-.7,.4,-3],[-1,-.3,-.3,.2,-2],[.2,-1.2,-1.5,.1,-4]) if full else ([-.5,-.6,-.6,.4,-3],))),key=lambda t:t[1])
def line(n,x,m='m',t='tried',o='out',B=4):
    p,l=best(cells(x,m,t,o)); e=np.std([best(cells(x.iloc[r.integers(0,len(x),len(x))],m,t,o),False)[0] for _ in range(B)],0); M=np.clip(p[3],-9,9); print('  %-34s %5d tried %3.0f out %4.1f | clock %+.2f (%.2f) | sig %.2f | asks %+.2f (%.2f), +- %.2f; never %2.0f | half go at %+.2f'%(n,len(x),100*x[t].mean(),100*x[x[t]==1][o].mean(),p[0],e[0],np.exp(p[1]),p[3],e[3],np.exp(p[2]),100/(1+np.exp(-p[4])),p[3]-p[0])); return p
if __name__=='__main__':
    for k in ('s13','s2h','d1h'):
        x=a[a.kind==k]; t,u=x[x.outs==2],x[x.outs<2]; print('\n== '+KN[k]); line('OURS on these balls, two out',t,'mt','ugo','uout'); line('OURS, fewer (its own start in)',u,'mt','ugo','uout')
        for n,y in [('MLB, two out',t),('  2024, 2025',t[t.y.isin([2024,2025])]),('  2026',t[t.y==2026]),('  slow (under 26.5)',t[t.v<26.5]),('  fast (28.5 up)',t[t.v>28.5]),('MLB, fewer than two',u),('  none out',u[u.outs==0]),('  one out',u[u.outs==1]),('  2024, 2025',u[u.y.isin([2024,2025])]),('  2026',u[u.y==2026]),('  on the ground (under 5)',u[u.la<5]),('  10 to 30',u[u.la.between(10,30)]),('  two out, on the ground',t[t.la<5]),('  two out, 10 to 30',t[t.la.between(10,30)])]: line(n,y)
