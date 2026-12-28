# 7b2r4 (561): what all61.py's clocks still miss. The seconds missing d, his error E and his ask, free together, a base and an out; the ridge: ll within 2 at each E. d - : he has less time than the clocks say. never/out: share out from the clock against share out for something else (e: a throw that beats him fails). python3 -W ignore miss61.py
from all61 import *
J=[('s2h','0 out',lambda x:x.outs==0),('s2h','1 out',lambda x:x.outs==1),('s2h','u2, ground, not in front',lambda x:(x.outs<2)&(x.la<10)&~(((x.occ.astype(int)&1)==0)&(x.dirr<5))),('s2h','u2, in the air',lambda x:(x.outs<2)&(x.la>=10)),('s2h','2 out',lambda x:x.outs==2),('s13','0 out',lambda x:x.outs==0),('s13','1 out',lambda x:x.outs==1),('s13','2 out',lambda x:x.outs==2),('d1h','under two',lambda x:x.outs<2),('d1h','2 out',lambda x:x.outs==2),('b3','all',lambda x:x.outs<9),('b2','all',lambda x:x.outs<9)]
def one(a):
    y,ys,i=a; k,n,f=J[i]; x=frame(ys,k); x['m']=new(x); x=x[f(x)]; d=Data(x); L=LUCK(k); R=[]
    for E in (.12,.17,.25,.35,.5,.7):
        for D in np.arange(-1.2,.81,.1):
            C=[(d.ll(curves(D,L,E,A,0,.01)),A) for A in np.arange(-.8,1.61,.1)]; l,A=max(C); R.append((l,D,E,A))
    R.sort(reverse=True); l=R[0][0]; s='%s %-26s %-26s %d, went %.0f, out %.1f | best'%(y,NAME[k],n,d.n,100*d.t.mean(),100*d.o.sum()/d.t.sum())
    for r in [R[0]]+[max(z for z in R if z[2]==E) for E in (.17,.25,.35,.5)]: s+=' d %+.1f err %.2f asks %+.1f (%.1f): %.0f %.1f;'%(r[1],r[2],r[3],l-r[0],*d.rate(curves(r[1],L,r[2],r[3],0,.01)))
    g=max(z for z in R if abs(z[1])<.01); return s+' with d 0: err %.2f asks %+.1f (%.1f): %.0f %.1f'%(g[2],g[3],l-g[0],*d.rate(curves(0,L,g[2],g[3],0,.01)))
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(one,[(y,ys,i) for y,ys in (('24-25',(2024,2025)),('2026',(2026,))) for i in range(len(J))],1): print(r,flush=True)
