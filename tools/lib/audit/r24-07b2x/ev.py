# 7b2x: exit speed once the time in the air is held (off first, liners at infielders, not marked); and the marked man's rate by kind beside a look-up time.   python3 -I -W ignore ev.py > out/ev.txt
import importlib.util as iu,os,io,contextlib,numpy as np,pandas as pd
def mod(n):
    s=iu.spec_from_file_location(n,os.path.dirname(os.path.abspath(__file__))+'/'+n+'.py'); m=iu.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
b=mod('part2b'); p=mod('paper'); q=b.I[b.I.on1&~b.I.go].copy(); q['mph10']=q.launch_speed/10; q['own']=(q.who=='1B')*1.; q['P']=(q.who=='P')*1.; q['ahead']=q.on2*1.; q['bag']=q.bag1; q['v']=q.v1; q['lead']=q.lead1
for c in (['air','own','P','ahead','bag'],['air','mph10','own','P','ahead','bag'],['air','own','P','ahead','bag','v','lead']):
    z=q.dropna(subset=c); X=np.c_[np.ones(len(z)),z[c].values.astype(float)]; w,s,_=b.fit(X,z.d1.values*1.); print(len(z),'; '.join('%s %+.3f (%.3f)'%(k,w[i+1],s[i+1]) for i,k in enumerate(c)))
M=p.M; g=M[M.on1&M.go&~p.mi]; kinds=(('infielder',~g.of,p.k1),('outfielder, under 3.5 s',g.of&(g.air<3.5),p.k2),('outfielder, 3.5 s and up',g.of&(g.air>=3.5),p.k3))
for n,m,o in kinds: print('going, in the air,',n,'MLB %d of %d, %.1f of 100; ours now %.0f; looking up at .5 .7 .9 1.1 1.3 s: %s'%(g[m].d1.sum(),m.sum(),100*g[m].d1.mean(),100*p.air[o].out.mean(),' '.join('%.1f'%(100*p.look(p.air[o],L).mean()) for L in(.5,.7,.9,1.1,1.3))))
