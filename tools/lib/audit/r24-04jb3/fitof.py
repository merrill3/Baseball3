# MLB's outfielders' legs from their own chances (range.pkl): the seconds from contact an outfielder needs for d feet, = start + run(d - glove; accel, top) + back x c^pow, c how far the way is straight back; P(caught) = logistic((time left - at) / sd).   SCR=.. python3 fitof.py [NAME=TOSS.f32 ..]
import sys,os; from front import *; from scipy.optimize import minimize
G=4.4
def run(d,a,v): d=np.maximum(d,0); da=v*v/(2*a); return np.where(d<da,np.sqrt(2*np.maximum(d,0)/a),v/a+(d-da)/v)
def need(p,d,g): r,a,v,b,k,s=p; c=np.maximum(0,-np.cos(np.radians(g))); return r+run(d-G,a,v)+b*c**k
def nll(p,q,w=None):
    x=(q.tm.values-need(p,q.d.values,q.g.values))/abs(p[5]); y=q.out.values; return np.mean(np.logaddexp(0,np.where(y==1,-x,x)).clip(0,6))+1e-4*max(0,p[1]-60)**2
def fit(q,fix={}):
    P0=[.6,15,27.,.2,3,.12]; I=[i for i in range(6) if i not in fix]
    def f(z): p=list(P0); [p.__setitem__(i,v) for i,v in fix.items()]; [p.__setitem__(i,v) for i,v in zip(I,z)]; return p
    best=None
    for a0 in(8,14,22):
        P0[1]=a0; o=minimize(lambda z:nll(f(z),q) if min(f(z)[1],f(z)[2],f(z)[5])>0 and 0<f(z)[4]<20 else 9,[P0[i] for i in I],method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-3,fatol=1e-6))
        if best is None or o.fun<best[0]: best=(o.fun,f(o.x))
    return best
if __name__=='__main__':
    r=pd.read_pickle(S+'/m/range.pkl'); r=r[(r.wall==0)&(r.d>=5)]; r=r.assign(tm=r.t-.427,g=side(r)); print(len(r)); near=lambda q:q[(q.tm-need([.9,12,27,.1,3,.1],q.d,q.g)).abs()<.9]; A={'MLB':near(r)}
    for a in sys.argv[1:]: n,f=a.split('='); q=toss(f); q=q[(q.hr==0)&(np.hypot(q.lx,q.ly)<330)&(q.outany==q.out)]; q=q.assign(tm=q.t-.43,g=side(q)); A[n]=near(q)
    for n,q in A.items():
        v,p=fit(q); print('%-6s %6d near the edge | start %.3f accel %.1f top %.1f back %.3f pow %.1f sd %.3f | miss %.4f'%(n,len(q),*p,v),'| feet by 2, 2.5 .. 5.5 s, not back:',' '.join('%.0f'%np.interp(t,need([*p[:3],0,1,1],np.arange(0,160),0*np.arange(160)),np.arange(0,160)) for t in np.arange(2,5.6,.5)))
    q=A["MLB"]; x=q.tm-need(p if len(A)==1 else fit(q)[1],q.d,q.g); 
    for c,E in(('g',[0,22,45,67,90,112,135,157,181]),('tm',[1.5,2.3,2.7,3.1,3.5,4,4.5,5,6])): print(c,' '.join('%s: out %.3f told %.3f (%d)'%(iv,w.out.mean(),(1/(1+np.exp(-x[w.index]/fit_sd))).mean(),len(w)) for iv,w in q.groupby(pd.cut(q[c],E),observed=True) for fit_sd in[p[5]]))
