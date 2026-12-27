# 7b2f, 540.2: why the architect's bat test (r24arch/written.py) read little: its own fit on all plays, with every hit, then only hits an outfielder has, then those joined.   python3 -W ignore why.py
from lib import *; b=pd.read_pickle('/root/w/b.pkl'); b=b[b.la.between(-20,6)&(b.ev>=75)&b.p.notna()&b.attack_direction.notna()&b.plate_x.notna()&(b.p.abs()<47)&(b.out|(b.h>0))]; J=pd.read_pickle('/root/w/j.pkl'); J=set(J.game_pk*1000+J.at_bat_number)
Z={'R':((5,-42,-27),(6,-24,-10),(4,2,20),(3,26,40)),'L':((5,-34,-16),(6,-14,2),(4,14,30),(3,30,44))}; N={3:'1B',4:'2B',5:'3B',6:'SS'}
def t(k):
    pc=k.p-k.p.mean(); la=k.la-k.la.mean(); ev=k.ev-k.ev.mean(); X=np.c_[np.ones(len(k)),pc,pc**2,pc**3,la,la**2,ev,ev**2,la*pc,ev*pc,la*ev,k.plate_x,k.plate_x*pc,k.out*1.]; m=np.linalg.lstsq(X,k.attack_direction.values,rcond=None)[0]; r=k.attack_direction.values-X@m; se=(np.linalg.inv(X.T@X)[-1,-1]*r.var())**.5
    H=k[k.h>0]; sl=np.linalg.lstsq(np.c_[np.ones(len(H)),H.p,H.la,H.ev,H.plate_x],H.attack_direction.values,rcond=None)[0][1]; return '%+.1f (%.1f; slope %.2f from its hits, %.2f from its outs)'%(-m[-1]/sl,se/abs(sl),sl,np.linalg.lstsq(np.c_[np.ones(k.out.sum()),k[k.out][['p','la','ev','plate_x']].values],k[k.out].attack_direction.values,rcond=None)[0][1])
print('written outs off by, degrees | all hits | hits an outfielder has | ... and only the fielder\'s own outs | ... and joined plays | infield hits of 100 hits')
for s in 'RL':
    for p,lo,hi in Z[s]: k=b[(b.stand==s)&(b.p>=lo)&(b.p<hi)]; o=k[(k.h==0)|(k.pos>=7)]; q=o[(o.h>0)|(o.pos==p)]; print(s,N[p],'|',t(k),'|',t(o),'|',t(q),'|',t(q[q.ab.isin(J)]),'| %.0f'%(100*((k.h>0)&(k.pos<7)).sum()/(k.h>0).sum()))
