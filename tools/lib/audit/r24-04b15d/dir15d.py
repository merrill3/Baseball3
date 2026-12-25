# Part 1 of 4b15d: where the ball goes by where the bat points and by launch less the bat's angle (u), before the foul lines cut it; MLB 2024 to 2026.   SCR=.. python3 dir15d.py    (after 4b15c's prep15c.py)
#   Two ways: from fair balls alone (the architect's), then the free test: the share the lines would keep against the share of MLB's hit balls (fouls with a launch angle too) that were in play; and from fair balls and fouls together, with c, the chance of staying in front whatever the direction.
import os,sys,numpy as np,pandas as pd; from multiprocessing import Pool; from scipy.optimize import minimize; from scipy.stats import norm
S=os.environ['SCR']; B=[-60,-40,-25,-15,-5,5,15,25,40,60]; Q=[10,25,50,75,90]
def con():
    f=S+'/m/dir15d.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/sw.pkl'); d=d[(d.whiff!=1)&d.launch_angle.notna()&d.launch_speed.notna()&(d.bat_speed>50)&d.attack_angle.notna()&d.attack_direction.notna()&d.front.notna()].copy()
    a=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); s=np.where(d.stand=='R',-1,1); d['pull']=np.where(d.inplay==1,a*s,np.nan); d['a']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle; d['inn']=np.where(d.stand=='R',-1,1)*d.plate_x; d['fair']=(d.inplay==1).values
    d=d[(d.a.abs()<30)&~(d.fair&~(d.pull.abs()<45))]; d.to_pickle(f); return d
def fair_only(x):
    x=x[x.fair]; p,q=x.pull.values,x.a.values
    def cost(v): m=v[0]+v[1]*q; s=np.exp(v[2]); return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
    r=min((minimize(cost,[c,1.5,2.6],method='Nelder-Mead',options=dict(maxiter=900)) for c in(0,20)),key=lambda r:r.fun).x; return r[0],r[1],np.exp(r[2])
def joint(x,w=1.):   # w: weight of a foul, for those with no launch
    f=x.fair.values; p,q=x.pull.values[f],x.a.values[f]; o=x.a.values[~f]
    def cost(v): s=np.exp(v[2]); c=1/(1+np.exp(-v[3])); m=v[0]+v[1]*q; n=v[0]+v[1]*o; return -np.sum(norm.logpdf(p,m,s)+np.log(c))-w*np.sum(np.log(1-c*(norm.cdf((45-n)/s)-norm.cdf((-45-n)/s))+1e-12))
    r=min((minimize(cost,[c,1.5,2.6,k],method='Nelder-Mead',options=dict(maxiter=1500)) for c in(0,20) for k in(0,3)),key=lambda r:r.fun).x; return r[0],r[1],np.exp(r[2]),1/(1+np.exp(-r[3]))
def keep(x,r): m=r[0]+r[1]*x.a.values; return norm.cdf((45-m)/r[2])-norm.cdf((-45-m)/r[2])
def tell(x,r,g):   # fair balls' percentiles told by a rule, from the bats of every ball hit
    p=r[0]+r[1]*np.repeat(x.a.values,4)+r[2]*g.standard_normal(4*len(x)); return np.percentile(p[abs(p)<45],Q)
def job(k):
    n,a,b,x=k; x=x if len(x)<24000 else x.sample(24000,random_state=1); r=fair_only(x); j=joint(x); w=joint(x,1.136); return n,a,b,len(x),r,keep(x,r).mean(),keep(x[x.fair],r).mean(),x.fair.mean(),j,keep(x,j).mean(),w,np.percentile(x.pull[x.fair],Q),tell(x,j,np.random.default_rng(1))
if __name__=='__main__':
    d=con(); print('balls hit with bat tracking',len(d),'in play',d.fair.sum()); G=[('2024',d[d.y==2024]),('2025',d[d.y==2025]),('2026',d[d.y==2026])]; H=[('all',d)]+[(n,d[(d.launch_speed>=u)&(d.launch_speed<v)]) for n,u,v in(('under 60',0,60),('60-85',60,85),('85-95',85,95),('95+',95,130))]+[('right',d[d.stand=='R']),('left',d[d.stand=='L'])]+[(t,d[d.t==t]) for t in 'FF SI FC SL ST CU CH FS'.split()]
    K=[(n,a,b,x[(x.u>=a)&(x.u<b)]) for n,x in G+H for a,b in zip(B,B[1:])]; K=[k for k in K if k[3].fair.sum()>250]
    print('fair balls alone: centre at bat 0, a degree of bat, spread | share the lines keep of all hit, of fair | MLB in play | FAIR AND FOULS TOGETHER: centre, a degree, spread, c | lines keep | with fouls x1.136: the same | fair 10 25 50 75 90th seen, told')
    f=lambda r:' '.join('%6.2f'%v for v in r)
    with Pool(4) as P:
        l=''; 
        for n,a,b,k,r,s,s2,m,j,js,w,q,t in P.imap(job,K,chunksize=2):
            if n!=l: print(n); l=n
            print('%4d %3d %6d | %s | %.2f %.2f | %.2f | %s | %.2f | %s | %s  %s'%(a,b,k,f(r),s,s2,m,f(j),js,f(w),'/'.join('%.0f'%v for v in q),'/'.join('%.0f'%v for v in t)))
