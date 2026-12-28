# 7b2r4 (561): every kind of play on ONE set of clocks, none fitted to it here: the start's shape (Savant's splits), a turn at a base .33 (published runs), the game's own .5 of a turn on every throw, a ball picked up off the ground +.33, a throw home +.42, the full arm at every length; his error .33 to third, .17 home, .2 to second. Under two out off second: +.45 in the air, .65 sooner on a grounder in front of him. What he asks: fitted on 24-25 a base and an out (n), then told on 2026; and the run table's own price for that error (p). Doubles: only those off our wall.   python3 -W ignore all61.py [one]
import sys; from fit61 import *
NEW=dict(P0,one=True,ramp=(30.,120.,.5),tau=.74,eff=1.,turn=.33); ER={2:.2,3:.33,4:.17}; PU,HOME=.33,.42; W2,FR2=.45,-.65
BE={2:(.72,.72,.72),3:(.73,.73,.9),4:(.93,.75,.42)}
def zz(p): a=np.linspace(-3,3,6001); return a[np.searchsorted(F(a),p)]
def new(q,P=NEW,pu=PU,home=HOME,w2=W2,f2=FR2):
    m=spare(q,P); hit=q.fly.values==0; m=m+pu*hit+home*(q.to.values==4); s=(q.kind.values=='s2h')&(q.outs.values<2); fr=((q.occ.values.astype(int)&1)==0)&(q.dirr.values<5)&(q.la.values<10); return m-w2*(s&(q.la.values>=10))-f2*(s&fr)
def frame(ys,k):
    q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind==k)&q.y.isin(ys)&(q.full==0)].sort_values('id').copy()
    if k[0]=='f': x=x[x.la<=50]
    if k in('d1h','b3'): x=x[(x.wall*x.w).groupby(x.id).transform('sum')>.8]
    return x
LUCK=lambda k:.51 if k[0]=='f' else 1.1 if k in('d1h','b3') else .9 if k=='b2' else .68
def table(k):
    s=''; T={y:frame(ys,k) for y,ys in (('24-25',(2024,2025)),('2026',(2026,)))}; E=ER[TO[k]]; ask={}
    for x in T.values(): x['m']=new(x)
    O=((0,1,2),) if k[0]=='b' else ((0,),(1,)) if k[0]=='f' else ((0,),(1,),(2,))
    for o in O:
        d=Data(T['24-25'][T['24-25'].outs.isin(o)]); A=np.arange(-2,3,.05); ask[o]=A[np.argmax([d.ll(curves(0,LUCK(k),E,a,0,.01)) for a in A])]
    pr=lambda o:np.hypot(E,.12)*zz(BE[TO[k]][o[0]])
    s+='\n%s: asks '%NAME[k]+', '.join('%s out %+.2f (price %+.2f)'%('/'.join(map(str,o)) if len(o)<3 else 'any',ask[o],pr(o)) for o in O)
    for y,x in T.items():
        G=[('all',x.w>0)]+[('%d out'%o,x.outs==o) for o in range(3)]+[('left',x.pos==7),('center',x.pos==8),('right',x.pos==9),('ground',x.la<10),('air u2',(x.la>=10)&(x.outs<2)),('air 2',(x.la>=10)&(x.outs==2)),('slow',x.v<26.5),('mid',x.v.between(26.5,28)),('fast',x.v>28)]
        s+='\n  %s'%y
        for n,m in G:
            t=to=u=uo=n0=r=ro=0
            for o in O:
                z=x[m&x.outs.isin(o)]
                if len(z)==0: continue
                d=Data(z); n0+=d.n; r+=d.t.sum(); ro+=d.o.sum(); a,b=d.rate(curves(0,LUCK(k),E,ask[o],0,.01)); t+=a*d.n/100; to+=a*b*d.n/1e4; a,b=d.rate(curves(0,LUCK(k),E,pr(o),0,.0)); u+=a*d.n/100; uo+=a*b*d.n/1e4
            if n0>=40 and not(k[0]=='f' and n[:3] in('gro','air')): s+=' | %s %d: %.0f %.1f, told %.0f %.1f, price %.0f %.1f'%(n,n0,100*r/n0,100*ro/max(1,r),100*t/n0,100*to/max(t,1e-9),100*u/n0,100*uo/max(u,1e-9))
    return s
def alone(k):
    x=frame((2024,2025,2026),k); x=x[x.outs==2] if k in('s13','s2h','d1h') else x; w=x.w; b=spare(x,P0); f=lambda m:'%+.2f'%np.average(m-b,weights=w)
    c=[('one turn on every throw',spare(x,dict(P0,one=True,turn3=1))),('full arm on hits',spare(x,dict(P0,eff=1.))),('pick-up +.33',b+.33*(x.fly==0)),('home +.42',b+.42*(x.to==4)),("start's shape",spare(x,dict(P0,tau=.74))),('turn at a base .33',spare(x,dict(P0,turn=.33))),('all',new(x))]
    n=new(x)-b; return '%-26s'%NAME[k]+' | '.join('%s %s'%(a,f(m)) for a,m in c)+' | 10 25 50 75 90 of all: '+pc(n,w)
if __name__=='__main__':
    KK=[k for k in KIND if k!='f12']
    with Pool(4) as p:
        for r in p.imap(alone,KK,1): print(r)
        for r in p.imap(table,KK,1): print(r,flush=True)
