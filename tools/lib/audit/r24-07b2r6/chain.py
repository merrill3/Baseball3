# 7b2r6: one link at a time, our own seasons.   python3 -W ignore chain.py > out/chain.txt
from ctl1b import *
def sub(x,k): return x[x.id.isin(k)]
def one(n):
    F_=pd.concat([ourfly(*q) for q in SET[n]],ignore_index=True); X=pd.concat([ourhit(*q).assign(id=lambda d,i=i:d.id+i*10**7) for i,q in enumerate(SET[n])],ignore_index=True); few=X[X.id<X.id.min()+1]   # J wants some hits: a handful, no number of these links hangs on them
    s=X.assign(a=X.w*X.ramp).groupby('id')[['a','w']].sum(); lo=s.index[(s.a/s.w)<.2]; t=T[n.split()[0]]; o=[]
    p1=solve(J2(F_[F_.to==3].reset_index(drop=True),few),('turn','third')); o.append((('turn','third'),p1)); h={'turn':p1[0]['turn']}
    p2=solve(J2(F_[F_.to==4].reset_index(drop=True),few),('home','S','U','plate'),h); o.append((('home','S','U','plate'),p2)); h.update({k:p2[0][k] for k in ('home','S','U')})
    p3=solve(J2(F_.head(5),sub(X,lo)),('pick',),h); o.append((('pick',),p3)); hs=dict(home=t['home'],turn=t['turn'],S=t['S'],U=t['U']); p4=solve(J2(F_.head(5),sub(X,lo)),('pick',),hs)
    return n,[(k,t[k],p[0][k],p[2][k]) for ks,p in o for k in ks]+[('pick, rest held true',t['pick'],p4[0]['pick'],p4[2]['pick'])]
if __name__=='__main__':
    scatter()
    with Pool(3) as p: R=dict(p.map(one,list(SET),1))
    for n,v in R.items(): print('%-26s '%n+' | '.join('%s %.3f %.3f (%.3f) %+.1f'%(k,t,x,e,(x-t)/e) for k,t,x,e in v))
    for n in list(R)[::2]: print('cF less %s: '%n+' | '.join('%s put in %+.2f read %+.3f (%.3f) %+.1f'%(b[0],b[1]-a[1],b[2]-a[2],np.hypot(a[3],b[3]),(b[2]-a[2]-b[1]+a[1])/np.hypot(a[3],b[3])) for a,b in zip(R[n],R['cF 591-598'])))
