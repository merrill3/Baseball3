# 7b2f5 (571): MLB's hits an outfielder had, nobody on, the batter's second, through our field on a toss (field61.js, 12 draws), with 561's clock and 570's numbers. No luck added.   from lib71 import *
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r4'); os.environ.setdefault('OMP_NUM_THREADS','1'); _a,sys.argv=sys.argv,[sys.argv[0]]
import all61; from all61 import *
sys.argv=_a; A,B=(2024,2025),(2026,); Y=(('24-25',A),('2026',B))
def get(t): return pd.read_pickle('/root/w9/q-%s.pkl'%t)
def b2(q,ys=A+B,P=NEW): x=q[(q.kind=='b2')&q.y.isin(ys)&(q.full==0)].sort_values('id').copy(); x['m']=new(x,P); x['ln']=x.p.abs()>=38; return x
def rate(d,D,t=.121,e=.17): return d.rate(curves(D,.001,e,t,0,.01))[0]
def miss(z,m='m'):   # MLB's share to second, ours, the seconds that would match, and its error from the plays' count
    d=Data(z,m); t=100*z.groupby('id').tried.first().mean(); f=lambda t0:next(iter([a for a in [None]]),None)
    def solve(t0):
        a,c=-2.5,2.5
        for _ in range(16): q=(a+c)/2; a,c=(q,c) if rate(d,q)<t0 else (a,q)
        return a
    e=100*np.sqrt(max(t/100*(1-t/100),1e-3)/d.n); s=solve(t); return d.n,t,rate(d,0),s,abs(solve(min(99.9,t+e))-solve(max(.1,t-e)))/2
def show(z,m='m'): n,t,o,s,e=miss(z,m); return '%5d: MLB %3.0f, ours %3.0f, %+.2f (%.2f) s'%(n,t,o,s,e)
