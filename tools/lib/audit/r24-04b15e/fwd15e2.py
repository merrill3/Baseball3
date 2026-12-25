# fwd15e.py again with one bell for every type (bell15e.py) and balls past the ball and bat's edge as tips.   SCR=.. python3 fwd15e2.py
from fwd15e import *; from bell15e import allm,SH
d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.y>=2025]; o=pd.read_pickle(S+'/m/sw.pkl'); o=o[(o.y>=2025)&(o.whiff!=1)]; miss=[1-o[o.t==t].launch_angle.notna().mean() for t in T]; bt=[bats(d,i) for i in range(8)]; tg=np.array([(1-miss[i])*np.histogram(d.launch_angle[d.t==t],LE)[0]/(d.t==t).sum() for i,t in enumerate(T)]); N=np.array([(d.t==t).sum() for t in T]); N=N/N.sum(); P=lambda n,x:print('%-24s'%n,' '.join('%4.1f'%v for v in 100*x)); print('launch from             ',' '.join('%4d'%x for x in LE[:-1])); P('MLB, of all hit',N@tg)
for s,sg,ed in((1.7,.2,2.7),(1.5,.4,2.8),(1.5,.4,2.9),(1.7,.2,2.9)):
    h,m=allm(s,sg,ed)
    for rho in(0,-.3):
        for mu in(.3,.15):
            g=[]
            for i in range(8):
                r=np.random.default_rng(3); n=len(bt[i][0]); G2=np.linspace(-ed,ed,541); w=np.cumsum(norm.pdf(G2,m[i],s)); w/=w[-1]; a=bt[i][3].argsort().argsort()/n; za=norm.ppf(np.clip(a,1e-4,1-1e-4)); u=norm.cdf(rho*za+np.sqrt(1-rho*rho)*r.standard_normal(n)); L,e=launch(np.interp(u,w,G2),bt[i],i,mu); g.append(np.histogram(fold(L),LE)[0]/n)
            g=np.array(g); print('spread %.1f blur %.1f edge %.1f rho %.1f friction %.2f: MLB over told %.1f, by type %s'%(s,sg,ed,rho,mu,100*(N[:,None]*np.maximum(0,tg-g)).sum(),' '.join('%.1f'%x for x in 100*np.maximum(0,tg-g).sum(1)))); P('',N@g)
