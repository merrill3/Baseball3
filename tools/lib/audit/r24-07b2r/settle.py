# 7b2r (549), Part 3: which pairs (seconds taken off our runner's clock, seconds he asks) give MLB's share who try AND MLB's outs among them, on MLB's own balls.   python3 -W ignore settle.py [NAME]
#   For each delay D: the ask that gives MLB's tries, and the outs that then follow. J: how well he knows his seconds (added to our own .11 to .14); one row each. Out = 1/(1+exp(margin/.07)), ours.
from same49 import *
d=same(sys.argv[1] if len(sys.argv)>1 else 'o'); d=d[d.reach&d.u_true.notna()].copy(); rng=np.random.default_rng(7); d['z']=rng.normal(size=len(d))
def go(x,D,J,ask):
    m=x.u_true.values-D; e=x.u_est.values-D+J*x.z.values; g=e>ask; w=x.w.values; o=1/(1+np.exp(np.clip(m/.07,-50,50))); return 100*np.average(g,weights=w),100*np.average(o[g],weights=w[g]) if g.any() else np.nan
def ask(x,D,J,t):
    lo,hi=-6,6
    for _ in range(30):
        a=(lo+hi)/2; lo,hi=(a,hi) if go(x,D,J,a)[0]>t else (lo,a)
    return a
for k in ('s13','s2h','d1h'):
    for n,m in (('none out',d.outs==0),('one out',d.outs==1),('two out',d.outs==2)):
        x=d[(d.kind==k)&m]; t=100*np.average(x.tried,weights=x.w); y=x[x.tried==1]; o=100*np.average(y.out,weights=y.w); r=go(x,0,0,0); print('\n%s, %s: MLB tried %.1f, out %.1f of 100 tries (+-%.1f); ours tried %.1f'%(KN[k],n,t,o,100*np.sqrt(o/100*(1-o/100)/y.ab.nunique()),100*np.average(x.ugo,weights=x.w)))
        for J in (0,.25,.4,.6,.8): print('  knows it %.2f worse: '%J+' | '.join('off %.1f: asks %+.2f, out %.1f'%(D,a,go(x,D,J,a)[1]) for D in (0,.2,.4,.6,.8,1.) for a in [ask(x,D,J,t)]))
