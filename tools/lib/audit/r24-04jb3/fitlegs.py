# BALL.legs from MLB's own chances, in the lever's own form (lever05.py), with the engine's logistic; a flat share of misses for the rest.   SCR=.. python3 fitlegs.py
from fitof import *
def need2(p,d,g):
    r,a,v,b,k,n,j=p; c=-np.cos(np.radians(g)); far=np.minimum(1,d/20); return r+run(d-G,a,v)+far*np.where(c>0,b*np.abs(c)**k,n*np.abs(c)**j)
def like(z,q):
    if min(z)<0 or z[7]<.02 or z[4]>12 or z[6]>12 or z[1]>60: return 9
    p=1/(1+np.exp(-((q.tm.values-need2(z[:7],q.d.values,q.g.values))/z[7]).clip(-30,30)))*(1-z[8]); p=p.clip(1e-4,1-1e-4); return -np.mean(np.where(q.out==1,np.log(p),np.log(1-p)))
r=pd.read_pickle(S+'/m/range.pkl'); r=r[(r.wall==0)&(r.d>=5)]; r=r.assign(tm=r.t-.427,g=side(r)); q=r[(r.tm-need([.9,12,27,.1,3,.1],r.d,r.g)).abs()<.9]; print(len(q),'balls')
for a in(None,20.):
    f=(lambda z:like(z,q)) if a is None else (lambda z:like([z[0],a,*z[2:]],q)); o=min((minimize(f,[s,a0,28.5,.3,3,.1,3,.13,.01],method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-3,fatol=1e-7)) for s,a0 in((1.,30.),(.7,15.))),key=lambda o:o.fun); z=o.x; print('accel',a,'| start %.3f accel %.1f top %.2f back %.3f pow %.1f in %.3f pow %.1f sd %.3f miss %.3f | %.5f'%(*z,o.fun))
x=q.assign(p=1/(1+np.exp(-((q.tm-need2(z[:7] if a is None else [z[0],a,*z[2:7]],q.d,q.g))/z[7])))*(1-z[8]))
for c,E in(('g',[0,22,45,67,90,112,135,157,181]),('tm',[1.5,2.3,2.7,3.1,3.5,4,4.5,5,6]),('d',[5,20,30,40,50,60,70,80,90,140])): print(c,' '.join('%s %.3f/%.3f(%d)'%(iv,w.out.mean(),w.p.mean(),len(w)) for iv,w in x.groupby(pd.cut(x[c],E),observed=True)))
print('by position, caught/told',x.groupby('pos')[['out','p']].mean().round(3).to_dict('index'))
