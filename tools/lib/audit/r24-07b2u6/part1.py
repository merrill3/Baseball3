# 7b2u6 part 1: MLB's two readings before the build. Counts only.   python3 -I -W ignore part1.py > out/part1.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u3']
from lib661 import *; from scipy.stats import norm
def fit(x,k,n,V=None,link='even'):   # caught k of n: even = a normal's curve; lopsided = a Gumbel's (long tail toward safe, or toward out)
    X=np.column_stack([np.ones(len(x)),x-x.mean()]+([V] if V is not None else []))
    F=dict(even=norm.cdf,safe=lambda e:1-np.exp(-np.exp(e)),out=lambda e:np.exp(-np.exp(-e)))[link]
    f=lambda b:-(k*np.log(q:=np.clip(F(X@b),1e-9,1-1e-9))+(n-k)*np.log(1-q)).sum()
    b0=np.zeros(X.shape[1]); b0[0]=-.6; o=minimize(f,b0,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-6,fatol=1e-7)); return o.x,-o.fun,F(X@o.x)
def fifths(x,k,n,ps):
    o=np.argsort(x); c=np.minimum((n[o].cumsum()/n.sum()*5-1e-9).astype(int),4)
    for i in range(5):
        j=o[c==i]; N=n[j].sum(); p=100*k[j].sum()/N; e=[100*(n[j]*q[j]).sum()/N for q in ps]; s=(e[0]*(100-e[0])/N)**.5; print('   %5.1f ft (%4d tries) caught %4.1f | even %4.1f (off %+.1f errors) | long tail to safe %4.1f (%+.1f) | long tail to out %4.1f (%+.1f)'%((x[j]*n[j]).sum()/N,N,p,e[0],(p-e[0])/s,e[1],(p-e[1])/s,e[2],(p-e[2])/s))
def show(t,x,k,n,V=None):
    r=[fit(x,k,n,V,l) for l in ('even','safe','out')]; b=r[0][0]; print('%s: rows %d, tries %d, caught %.1f; log likelihood even %.2f, tail to safe %+.2f, tail to out %+.2f beside it; a foot %+.2f of 100 (the even curve at its middle)'%(t,len(x),n.sum(),100*k.sum()/n.sum(),r[0][1],r[1][1]-r[0][1],r[2][1]-r[0][1],100*b[1]*norm.pdf(b[0]))); fifths(x,k,n,[q[2] for q in r])
x=pd.concat([tab('run','2B','All-'+h).assign(hand=h) for h in 'LR']); x['t']=x.n_sb+x.n_cs; x['v']=[speed(i,y) for i,y in zip(x.id,x.y)]; q=x[(x.t==1)&x.TG.between(-5,40)&x.v.notna()]; show('661\'s SINGLE TRIES of second (a runner-season\'s only try against one hand), gain at release',q.TG.values,q.n_cs.values*1.,q.t.values*1.)
V=np.column_stack([np.ones(len(q)),q.TG]); lin=lambda V,y:(lambda c,r:(c[1],((r*r).sum()/(len(y)-V.shape[1])*np.linalg.inv(V.T@V)[1,1])**.5))(c:=np.linalg.lstsq(V,y,rcond=None)[0],y-V@c); print('   a straight line: a foot %+.2f of 100 (%.2f); speed held %+.2f (%.2f); gain sd %.2f, 10 50 90 %s'%(*[100*z for z in lin(V,q.n_cs.values)],*[100*z for z in lin(np.column_stack([V,q.v]),q.n_cs.values)],q.TG.std(),pc(q.TG)))
a=tab('run','2B'); a['t']=a.n_sb+a.n_cs; a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; q=a[(a.t==1)&a.TG.notna()&a.v.notna()]; show('SINGLE TRIES of second (runner-seasons of one try), gain at release',q.TG.values,q.n_cs.values*1.,q.t.values*1.)
show('  the same, speed held',q.TG.values,q.n_cs.values*1.,q.t.values*1.,(q.v-27.5).values[:,None])
p=tab('pit','2B'); p['t']=p.n_sb+p.n_cs; w=p[(p.t==1)&p.TG.notna()]; show('another look: PITCHER-SEASONS of one try',w.TG.values,w.n_cs.values*1.,w.t.values*1.)
c=tab('cat','2B',''); c=c[(c.sb_attempts>=1)&c.runner_distance_from_second.notna()]
for l,z in (('CATCHERS, distance from second at the catch, all',c),('  catcher-seasons of 5 tries or fewer (nearer one try each)',c[c.sb_attempts<=5])):
    z=z[z.pop_time.notna()]; show(l+', his time held',z.runner_distance_from_second.values,z.n_cs.values*1.,z.sb_attempts.values*1.,(z.pop_time-1.96).values[:,None])
print('\nTHE ANCHOR: seconds of running from 0 to the gain, by 561\'s curve at each runner-season\'s own speed, weighted by tries')
def inv(d,v,tau):
    t=d/v+.8*tau
    for _ in range(30): t=t-(v*t-tau*v*(1-np.exp(-t/tau))-d)/(v-v*np.exp(-t/tau))
    return t
for b in ('2B','3B'):
    a=tab('run',b); a['t']=a.n_sb+a.n_cs; a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; a=a[(a.t>0)&a.TG.notna()&a.v.notna()&(a.TG>0)]; W=a.t; m=lambda x:np.average(x,weights=W); G=m(a.TG); v=m(a.v); print(' %s: tries %d, caught %.1f, lead %.2f ft, gain %.2f ft, speed %.2f ft/s; 5 tries or more, gain 10 50 90: %s; lead %s'%(b,W.sum(),100*a.n_cs.sum()/W.sum(),m(a.T1),G,v,pc(a.TG[a.t>=5]),pc(a.T1[a.t>=5])))
    for tau in (.6,.74): t=inv(G,v,tau); print('   tau %.2f: %.3f s at the mean gain; from there %.1f ft from the base at release, %.1f ft/s, and %.1f ft at the catch .40 s on, %.1f at .43'%(tau,t,90-m(a.T1)-G,v*(1-np.exp(-t/tau)),*[90-m(a.T1)-(v*(t+f)-tau*v*(1-np.exp(-(t+f)/tau))) for f in (.4,.43)]))
    cu=np.quantile(a.v.repeat(a.t.astype(int)),[1/3,2/3]); i=np.digitize(a.v,cu); print('   gain by thirds of speed: '+' '.join('%.2f'%np.average(a.TG[i==k],weights=a.t[i==k]) for k in range(3))+'; cuts %.2f %.2f; speeds '%tuple(cu)+' '.join('%.2f'%np.average(a.v[i==k],weights=a.t[i==k]) for k in range(3)))
