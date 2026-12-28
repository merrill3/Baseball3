# 7b2r4b (566): the ball off the ground, by the kind of ball. (0) when the outfielder has it, g4 less g3, the same balls and draws. (1) as in 561: two-out singles (first to third, second to home), his error and asks held at 561's, the pick-up P and the luck S free in each cell; P's error from 40 re-draws of the plays. What is left over, 10 50 90: P less and more 1.28 S. (2) the P that matches the share that goes with no luck added, at the build's own error and price (the batter's second is never used: it judges).   python3 -W ignore pick66.py TOSS
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r4'); os.environ.setdefault('OMP_NUM_THREADS','1'); sys.argv,T=[sys.argv[0]],(sys.argv[1:] or ['g4x'])[0]
import all61; from all61 import *
Q=lambda t:pd.read_pickle('/root/w9/q-%s.pkl'%t)
ASK={3:.45,4:-.20}
def cells(x):
    lr=(x.landr*x.w).groupby(x.id).transform('sum'); gr=lr<130; ln=x.p.abs()>=38; C=[('all',x.w>0),('through the infield',gr),('lands in the outfield',~gr)]
    for n,a,b in (('under 80 mph',0,80),('80 to 90',80,90),('90 to 100',90,100),('100 up',100,200)): m=x.ev.between(a,b,inclusive='left'); C+=[(n,m),('  through, '+n,gr&m),('  lands, '+n,~gr&m)]
    return C+[('the lines',ln),('  through, lines',gr&ln),('  lands, lines',~gr&ln),('the rest',~ln),('left',x.pos==7),('center',x.pos==8),('right',x.pos==9)]
def prep(ys,t=T):
    q=Q(t); x=q[q.kind.isin(['s13','s2h'])&q.y.isin(ys)&(q.full==0)&(q.outs==2)].sort_values('id').copy(); x['m']=new(x,pu=0); return x
def fit(z,g=None):
    P=np.arange(-.6,1.41,.05); S=(.4,.55,.7,.85,1.05); L=np.zeros((len(S),len(P))); W=None
    for to in (3,4):
        y=z[z.to==to]
        if y.id.nunique()<1: continue
        d=Data(y); w=np.ones(d.n) if g is None else np.bincount(g.integers(0,d.n,d.n),minlength=d.n)
        for i,s in enumerate(S):
            for j,p in enumerate(P):
                h,a,o=(np.bincount(d.inv,d.w*c[d.k],d.n) for c in curves(p,s,ER[to],ASK[to],0,.01)); L[i,j]+=(w*np.log(np.clip(np.where(d.t==0,h,np.where(d.o==1,o,a)),1e-7,1))).sum()
    i,j=np.unravel_index(L.argmax(),L.shape); v=L[i]
    if 0<j<len(P)-1: e=(v[j-1]-v[j+1])/(2*(v[j-1]-2*v[j]+v[j+1])+1e-12)*.05
    else: e=0
    return P[j]+e,S[i]
def zero(z):
    lo,hi=-1.5,2.
    D=[(to,Data(z[z.to==to])) for to in (3,4) if z[z.to==to].id.nunique()]; t=sum(d.t.sum() for _,d in D)
    for _ in range(16):
        c=(lo+hi)/2; r=sum(d.rate(curves(c,.001,.2,np.hypot(.2,.12)*zz(BE[to][2]),0,.01))[0]*d.n/100 for to,d in D); lo,hi=(c,hi) if r<t else (lo,c)
    return lo
def job(a):
    ys,i=a; x=prep(ys); n,m=cells(x)[i]; z=x[m]; N=z.id.nunique()
    if N<60: return (n,N)+(np.nan,)*5
    p,s=fit(z); r=np.random.default_rng(i); e=np.std([fit(z,r)[0] for _ in range(int(os.environ.get("B","12")))]); return n,N,p,e,s,zero(z),z.groupby('id').tried.first().mean()*100
if __name__=='__main__':
    q3,q4=Q('g3x'),Q('g4x'); k=['ab','kind','run','draw']; a=q3[q3.kind.isin(['s13','s2h'])&(q3.outs==2)]; b=q4[q4.kind.isin(['s13','s2h'])&(q4.outs==2)]; j=a[k+['t','landr','ev','p','w','pos']].merge(b[k+['t']],on=k,suffixes=('','4')); d=j.t4-j.t
    print('when he has the ball, g4 less g3 (s), 10 50 90 and mean:'); g=j.landr<130
    for n,m in (('through the infield',g),('  under 80 mph',g&(j.ev<80)),('  80 to 90',g&j.ev.between(80,90)),('  90 to 100',g&j.ev.between(90,100)),('  100 up',g&(j.ev>=100)),('  at the lines',g&(j.p.abs()>=38)),('lands in the outfield',~g)): print('  %-24s %s | %+.3f (%d tosses)'%(n,pc(d[m],j.w[m],(10,50,90),'%+.2f'),np.average(d[m],weights=j.w[m]),m.sum()))
    nc=len(cells(prep((2026,)))); J=[(ys,i) for ys in ((2024,2025),(2026,)) for i in range(nc)]
    with Pool(4) as p: R=p.map(job,J,1)
    print('\n%s: the pick-up (error), left over 10 90, plays; with no luck'%T)
    for i in range(nc): print('%-24s'%R[i][0]+' || '.join('%s %+.2f (%.2f), %+.2f %+.2f, %d; no luck %+.2f, went %.0f'%(y,r[2],r[3],r[2]-1.28*r[4],r[2]+1.28*r[4],r[1],r[5],r[6]) for y,r in (('24-25',R[i]),('2026',R[nc+i]))))
