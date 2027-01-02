import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
from scipy.optimize import minimize; from scipy.stats import norm
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
LO,HI,A,B=[float(x) for x in (sys.argv[1:5] if len(sys.argv)>4 else (95,999,25,91))]; PK=sys.argv[5] if len(sys.argv)>5 else 'p2'
E_=np.arange(-20,31,5); LB=['<-20']+['%d'%a for a in E_[:-1]]+['30+']
a=m[m.ad.notna()&(m.ev>=LO)&(m.ev<HI)&(m.la>=A)&(m.la<B)].copy(); a['foul']=(~a.fair)|a.fterr; a['sp']=a[PK].where(~a.foul); a['cl']=a.who; a['u']=a.la-a.aa; a=a[(a.foul|a.sp.notna())&a.ins.notna()&a.u.notna()].reset_index(drop=True)
b=o[(o.ev>=LO)&(o.ev<HI)&(o.lar>=A)&(o.lar<B)&(o.route>=3)].copy(); b['foul']=b.route!=6; b['sp']=b.p.where(~b.foul); b['cl']=b.y; b['u']=b.lar-b.aa
print('hard air %s, unglanced; MLB n %d (foul %.1f), ours n %d (foul %.1f)  [caught foul flies count as foul on both]; spray mark %s'%(sys.argv[1:5],len(a),100*a.foul.mean(),len(b),100*b.foul.mean(),PK))
print('ours fair with |p|>45: %d ; MLB fair not-foul-territory with |sp|>45: %.2f of 100'%((b.sp.abs()>45).sum(),100*(a.sp.abs()>45).sum()/(~a.foul).sum()))
def cfit(sp,foul): # two-sided censored normal: fair balls density (cut to +-45), fouls P(|y|>45)
    y=np.clip(sp[~foul],-45,45); nf=foul.sum()
    def nll(t):
        mu,s=t[0],np.exp(t[1]); pf=norm.cdf((-45-mu)/s)+norm.sf((45-mu)/s); return -(norm.logpdf((y-mu)/s).sum()-len(y)*t[1]+nf*np.log(max(pf,1e-300)))
    best=None
    for mu0 in (y.mean(),45,-45,60,-60,30,-30):
        r=minimize(nll,[mu0,np.log(15)],method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-6,maxiter=4000))
        if best is None or r.fun<best.fun: best=r
    return best.x[0],np.exp(best.x[1])
print('\nby step of bat direction: n | foul of 100 | FAIR balls spray: mean SD p10 p50 p90 | censored-normal fit: middle, spread')
R={}
for nm,q in (('MLB',a),('ours',b)):
    s=np.digitize(q.ad,E_); R[nm]=[]
    for i in range(12):
        g=q[s==i]; f=g.sp.dropna(); mu,sg=cfit(g.sp.values,g.foul.values); R[nm].append((g.ad.mean(),mu,sg,len(g)))
        print(' %-4s %5s n %5d | foul %5.1f | fair mean %5.1f SD %4.1f  %5.1f %5.1f %5.1f | fit mid %6.1f spread %5.1f'%(nm,LB[i],len(g),100*g.foul.mean(),f.mean(),f.std(),*np.percentile(f,[10,50,90]),mu,sg))
print('\nfit middles: ours less MLB by step:',T([R['ours'][i][1]-R['MLB'][i][1] for i in range(12)]),'| spreads ours, MLB:',T([R['ours'][i][2] for i in range(12)]),'/',T([R['MLB'][i][2] for i in range(12)]))
for nm in ('MLB','ours'):
    x=np.array([r[0] for r in R[nm]]); y=np.array([r[1] for r in R[nm]]); w=np.array([r[3] for r in R[nm]]); k=slice(1,11); c=np.polyfit(x[k],y[k],1,w=np.sqrt(w[k])); print(' %s: line through the steps -20..30: degrees of spray a degree of bat %.2f, at bat 0: %.1f'%(nm,c[0],c[1]))
# pooled censored regression on ad (linear), ins, u; spread log-linear in |ad|? keep constant; errors: MLB batter bootstrap (40 draws), ours by season
def creg(q,cols,w=None):
    X=np.column_stack([np.ones(len(q))]+[q[c].values for c in cols]); f=q.foul.values; y=np.clip(q.sp.fillna(0).values,-45,45); w=np.ones(len(q)) if w is None else w
    def nll(t):
        mu=X@t[:-1]; s=np.exp(t[-1]); pf=norm.cdf((-45-mu)/s)+norm.sf((45-mu)/s); ll=np.where(f,np.log(np.maximum(pf,1e-300)),norm.logpdf((y-mu)/s)-t[-1]); return -(w*ll).sum()/w.sum()
    t0=np.zeros(X.shape[1]+1); t0[-1]=np.log(15); t0[0]=q.sp.mean(); r=minimize(nll,t0,method='BFGS',options=dict(gtol=1e-6)); t=r.x.copy(); t[-1]=np.exp(t[-1]); return t
for cols in (['ad'],['ad','ins','u']):
    print('\ncensored regression of spray on',cols,'(const,',', '.join(cols),', spread)')
    t=creg(a,cols); r=np.random.default_rng(3); ids,inv=np.unique(a.who.values,return_inverse=True); D=[]
    for _ in range(10): wb=np.bincount(r.integers(0,len(ids),len(ids)),minlength=len(ids))[inv].astype(float); D.append(creg(a,cols,wb))
    print('  MLB ',' '.join('%+.3f(%.3f)'%(v,e) for v,e in zip(t,np.std(D,0))))
    t=creg(b,cols); Y=np.array([creg(b[b.y==s],cols) for s in (631,632,633,634)]); print('  ours',' '.join('%+.3f(%.3f)'%(v,e) for v,e in zip(t,Y.std(0,ddof=1)/2)))
