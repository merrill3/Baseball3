# 7b2f26 (695), part 3: the read.   python3 -I -W ignore read26.py ARM ..   (MLB with its years, then each arm; e: one error)
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib26 import *
AR=sys.argv[1:]; m=mlb26(); O={a:ours26(a,m) for a in AR}; NM=[nm[p] for p in P4]; S=lambda v:' '.join('%.1f'%x for x in v)
def tab(t,q,x,wt='wf'):
    print('\n'+t)
    for p in P4: A=rM(m,(m.end==p)&q(m),x); print('  %-7sMLB %.1f (%s; e %.1f)'%(nm[p],A[0],S(A[2]),A[1]),' '.join('| %s %.1f (e %.1f; %s)'%((a,)+(lambda r:(r[0],r[1],S(r[2])))(rO(o,((o.end==p)&q(o)).values,x(o).values,o[wt].values))) for a,o in O.items()))
tab('PINNED hits and errors of 100 had, 80 up',lambda d:d.ev>=80,HE); print('  four together, 80, 90, 100 up:',' '.join('MLB %.1f'%rM(m,m.end.between(3,6)&(m.ev>=a)&(m.ev<b),HE)[0]+''.join(', %.1f'%rO(o,(o.end.between(3,6)&(o.ev>=a)&(o.ev<b)).values,HE(o).values,o.wf.values)[0] for o in O.values())+' |' for a,b in ((80,90),(90,100),(100,200))))
A=rM(m,m.end.between(3,6),ER); print('PINNED errors of 100 had, four together: MLB %.2f (%.2f)'%A[:2],' '.join('| %s %.2f (%.2f)'%((a,)+rO(o,o.end.between(3,6).values,ER(o).values,o.wf.values)[:2]) for a,o in O.items()))
tab('errors of 100 had, all speeds',lambda d:d.ev>0,ER); tab('under 80: hits and errors of 100 had',lambda d:d.ev<80,HE); tab('under 80: errors of 100 had',lambda d:d.ev<80,ER)
print('\nby the bat: hits of 1,000 low balls, ours less MLB (e), under 60, 60, 70, 80, 90 up, all'); BB=[(0,60),(60,70),(70,80),(80,90),(90,200),(0,200)]; ny=m.groupby('y').size(); n=len(m)
def bb(o,p,l,h):
    a=m[(m.end==p)&m.hit&(m.ev>=l)&(m.ev<h)]; H=[1000*(a.y==y).sum()/ny[y] for y in Y]; H0=1000*len(a)/n; k=((o.end==p)&(o.ev>=l)&(o.ev<h)&o.hit).values; G=[1000*(o.wb.values*k)[o.y==s].sum()/o.wb[o.y==s].sum() for s in SE]; g=1000*(o.wb.values*k).sum()/o.wb.sum(); return g-H0,np.sqrt(max(np.var(H,ddof=1)/3,H0/n*1000)+max(np.var(G,ddof=1)/4,g/len(o)*1000))
for p in P4:
    for a,o in O.items(): print('  %-7s%-4s'%(nm[p],a),' '.join('%+.2f (%.2f)'%bb(o,p,l,h) for l,h in BB))
sz=lambda d,f,w=None:1000*(f(d)*(1 if w is None else d.wf)).sum()/(len(d) if w is None else d.wf.sum())
def fr(t,f):
    print(t); 
    for p in P4: v=[sz(m[m.y==y],lambda d:f(d,p)) for y in Y]; print('  %-7sMLB %.1f (%s)'%(nm[p],np.mean(v),S(v)),' '.join('| %s %.1f, %+.1f (e %.1f)'%(a,np.mean(u),np.mean(u)-np.mean(v),np.hypot(np.std(v,ddof=1)/3**.5,np.std(u,ddof=1)/2)) for a,u in ((a,[sz(o[o.y==s],lambda d:f(d,p),1) for s in SE]) for a,o in O.items())))
out=lambda d,p:(d.end==p)&~d.hit&~d.err; print('\nfair ruler, of 1,000 low balls'); fr(' hits',lambda d,p:(d.end==p)&d.hit); fr(' errors',lambda d,p:(d.end==p)&d.err); fr(' outs',out)
v=[sz(m[m.y==y],lambda d:sum(out(d,p) for p in P4)*(d.f<10)) for y in Y]; print(' the four\'s outs within 10 ft: MLB %.1f'%np.mean(v),' '.join('| %s %+.1f'%(a,np.mean([sz(o[o.y==s],lambda d:sum(out(d,p) for p in P4)*(d.f<10),1) for s in SE])-np.mean(v)) for a,o in O.items()))
a=relM(m); R={k:relO(o) for k,o in O.items()}; print('\nrelay: seconds to take off; turned of 100, all | under 75, 75, 90 up | batter under 4.25, 4.25, 4.45, 4.65 up'); r=np.random.default_rng(5)
q=lambda z,w:100*np.average(z.turn,weights=w) if len(z)>40 else np.nan; cut=lambda z:[z.ev>0,z.ev<75,(z.ev>=75)&(z.ev<90),z.ev>=90,z.t<4.25,(z.t>=4.25)&(z.t<4.45),(z.t>=4.45)&(z.t<4.65),z.t>=4.65]
for p in P4:
    x=a[a.man==p]; print('  %-7sMLB '%nm[p],S(q(x[c],None) for c in cut(x)),'years',S(100*x.turn[x.y==y].mean() for y in Y))
    for k,z in R.items(): z=z[z.man==p]; e=np.std([shift(x.sample(frac=1,replace=True,random_state=r.integers(1e9)),z.sample(frac=1,replace=True,random_state=r.integers(1e9))) for _ in range(15)]); print('         %-4s'%k,S(q(z[c],None) for c in cut(z)),'B %+.3f (%.3f)'%(shift(x,z),e),'width of arrival less batter, sd %.2f'%(z.tb-z.t1b).std())
dp=lambda d:(d.bases%2==1)&(d.outs<2); print('\ndouble plays of 100 chances (first taken, under two outs, balls had)')
for p in P4: x=m[dp(m)&(m.end==p)]; print('  %-7sMLB %.1f (%s)'%(nm[p],100*x.turn.mean(),S(100*x.turn[x.y==y].mean() for y in Y)),' '.join('| %s %.1f (%s)'%(k,100*(z.code==5).mean(),S(100*(z.code[z.y==s]==5).mean() for s in SE)) for k,z in ((k,o[dp(o)&(o.end==p)]) for k,o in O.items())))
print('\nguards: hits, errors of 1,000 low balls: MLB | arms.  pitcher, catcher'); 
for p,t in ((1,'pitcher'),(2,'catcher')): print('  %s MLB %.1f %.1f'%(t,sz(m,lambda d:(d.end==p)&d.hit),sz(m,lambda d:(d.end==p)&d.err)),' '.join('| %s %.1f %.1f'%(k,sz(o,lambda d:(d.end==p)&d.hit,1),sz(o,lambda d:(d.end==p)&d.err,1)) for k,o in O.items()),'; double plays of 100 chances MLB %.1f'%(100*m.turn[dp(m)&(m.end==p)].mean()),' '.join('%s %.1f'%(k,100*(o.code[dp(o)&(o.end==p)]==5).mean()) for k,o in O.items()))
c=lambda d:(d.la<-35)&(d.end<7)&(d.end>0); print('  chops (under -35), feet when had, 10 50 90:',' '.join('| %s %s'%(k,pct(np.hypot(o.x,o.z)[c(o)],f='%.0f')) for k,o in O.items()),'\n  all hits on low balls: MLB %.1f'%(1000*m.hit.mean()),' '.join('| %s %.1f'%(k,sz(o,lambda d:d.hit,1)) for k,o in O.items()))
