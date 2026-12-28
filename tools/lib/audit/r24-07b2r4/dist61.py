# 7b2r4 (561), part 2 (a): the throw's clock on caught flies by its length and by the turn, home and third in the same steps (the ball's place is known there, so nothing of ours but the clock is in it). seconds our clock is off, + the throw comes later than ours; choice held at each base's own fit.   python3 -W ignore dist61.py
from fit61 import *
def prep(k,ys,P): x=pd.read_pickle('/root/w9/q.pkl'); x=x[(x.kind==k)&x.y.isin(ys)&(x.la<=50)].copy(); x['m']=spare(x,P); return x.sort_values('id')
def off(x,b,n=25):
    if x.id.nunique()<n: return '      .     '
    D=[(Data(x[x.outs==o]),b[2+i]) for i,o in enumerate((0,1)) if (x.outs==o).any()]; G=np.arange(-1.2,1.21,.04); L=np.array([sum(d.ll(curves(g,b[0],b[1],a,0,.01)) for d,a in D) for g in G]); i=L.argmax(); s=G[L>L[i]-.5]; return '%+.2f (%.2f)%s%4d'%(G[i],max(.02,(s[-1]-s[0])/2),'*' if i in(0,len(G)-1) else ' ',x.id.nunique())
def pooled(x):
    D=[Data(x[x.outs==o]) for o in (0,1)]
    f=lambda p:1e9 if not(-4<p[1]<.5 and -4<p[2]<.5) else -sum(d.ll(curves(p[0],np.exp(p[1]),np.exp(p[2]),a,0,.01)) for d,a in zip(D,p[3:]))
    z,l=nm(f,[.2,-1,-1.5,.1,.1],600,.2,.01); return z[0],np.exp(z[1]),np.exp(z[2]),z[3],z[4]
if __name__=='__main__':
    P=dict(P0,one=True)   # the turn, .5 s from 30 to 120 degrees, at both bases
    for ys in ((2024,2025),(2026,)):
        for k in ('f3h','f2t'):
            x=prep(k,ys,P); c=pooled(x); b=c[1:]; print('\n%s, %s, the turn in: level %+.2f, sig %.2f errs %.2f asks %+.2f %+.2f'%(NAME[k],ys,*c))
            E=(120,170,200,220,240,260,280,300,400); print('  feet of throw  '+' '.join('%d-%d: %s'%(i,j,off(x[x.D.between(i,j,inclusive='left')],b)) for i,j in zip(E[:-1],E[1:])))
            E=(0,30,60,90,120,181); print('  turn (in)      '+' '.join('%d-%d: %s'%(i,j,off(x[x.ang.between(i,j,inclusive='left')],b)) for i,j in zip(E[:-1],E[1:]))); y=x.copy(); y['m']=spare(y,P0) if k=='f2t' else spare(y,dict(P,ramp=(30.,120.,0.)))
            for lo,hi in ((0,200),(200,230),(230,260),(260,290)): print('  turn, not in, %3d to %3d ft '%(lo,hi)+' '.join('%d-%d: %s'%(i,j,off(y[y.D.between(lo,hi)&y.ang.between(i,j,inclusive='left')],b)) for i,j in zip(E[:-1],E[1:])))
            print('  arm figure     '+' '.join('%d-%d: %s'%(i,j,off(x[x.arm.between(i,j,inclusive='left')],b)) for i,j in ((70,84),(84,87),(87,90),(90,93),(93,105)))); print('  field          '+' '.join('%s: %s'%(n,off(x[x.pos==i],b)) for i,n in ((7,'left'),(8,'center'),(9,'right')))); print('  sprint speed   '+' '.join('%d-%d: %s'%(i,j,off(x[x.v.between(i,j)],b)) for i,j in ((20,26),(26,27),(27,28),(28,29),(29,32)))); print('  he ran, feet   '+' '.join('%d-%d: %s'%(i,j,off(x[x.ranft.between(i,j)],b)) for i,j in ((0,15),(15,30),(30,45),(45,60),(60,80),(80,150))))
    print('\nflight alone, seconds: ours at 88 mph, and a thrown ball by drag (no wind; hop left out): '+' '.join('%d ft %.2f %.2f;'%(D,thrown(np.array(float(D)),88.),(np.exp(.0017*D)-1)/(.0017*88*1.46667)*(1+.00012*D)) for D in (120,160,200,240,280,320)))
