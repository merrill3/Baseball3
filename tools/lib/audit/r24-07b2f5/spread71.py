# 571, part 3e: a shift, or a spread? Each play's seconds + a shift + a bell of its own width (no luck otherwise), by the plays' own likelihood; and marks too near for an outfielder.   python3 -W ignore spread71.py
from lib71 import *
q=get('g4x'); q=q.assign(R=np.hypot(q.x,q.yy))
def fit(x):
    x=x.sort_values('id'); d=Data(x); n=d.n; tr=x.groupby('id').tried.first().values; idx=np.searchsorted(np.sort(x.id.unique()),x.id.values); kk=lambda D:np.clip(((x.m.values.clip(-5.9,5.9)+6)/.01).astype(int),0,1200)
    h,sf,ou=curves(0,.001,.17,.121,0,.01); g=sf+ou; X=np.arange(1201)*.01-6; best=(1e9,)
    k=kk(0); w=x.w.values; tab={}
    for s in np.arange(.1,2.6,.2):
        u=np.arange(-3,3.01,.1); p=np.exp(-u*u/2); p/=p.sum()
        for D in np.arange(-1,2.01,.1):
            c=sum(pp*np.interp(X+D+s*uu,X,g) for uu,pp in zip(u,p)); a=np.bincount(idx,w*c[k],minlength=n).clip(.002,.998); ll=-(tr*np.log(a)+(1-tr)*np.log(1-a)).sum()
            tab[(round(s,1),round(D,1))]=ll
            if ll<best[0]: best=(ll,D,s,100*a.mean())
    one=min((v,k_) for k_,v in tab.items() if k_[0]==.1); ok=[k_ for k_,v in tab.items() if v<best[0]+2]
    return n,100*tr.mean(),best,one,(min(k_[1] for k_ in ok),max(k_[1] for k_ in ok)),(min(k_[0] for k_ in ok),max(k_[0] for k_ in ok))
for y,ys in Y:
    x=b2(q,ys)
    for n,a,b in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90)):
        for l,k in (('left line',x.p<=-38),('right line',x.p>=38),('gaps',x.p.abs().between(12,38))):
            r=fit(x[k&x.la.between(a,b,inclusive='left')]); print('%s %-9s %-10s %5d: went %.0f | shift %+.1f (%+.1f to %+.1f), spread %.1f (%.1f to %.1f) s; a shift alone is worse by %.0f of log-likelihood'%(y,n,l,r[0],r[1],r[2][1],*r[4],r[2][2],*r[5],r[3][0]-r[2][0]),flush=True)
d=pd.read_pickle('/root/w9/sav.pkl'); d=d[(d.full==0)&(d.la<10)]
print('\nlow balls hit 95 mph up, marks too near for him to have met the ball (under 190, 190 to 215 ft), of 100, and went there; ours so near')
for l,k in (('left line',d.p<=-38),('left gap',d.p.between(-38,-12)),('center',d.p.abs()<12),('right gap',d.p.between(12,38)),('right line',d.p>=38)): z=d[k&(d.ev>=95)]; print('  %-10s %5d | %s | ours under 215: %.1f'%(l,len(z),' | '.join('%.1f, went %.0f'%(100*u.mean(),100*z.tried[u].mean()) for u in (z.far<190,z.far.between(190,215))),100*(z.R<215).mean()))
