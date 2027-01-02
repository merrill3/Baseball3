import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); pk=pd.read_pickle(W+'/o749.pkl'); o['evp']=pk.ev.values; o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
E_=np.arange(-20,31,5)
def steps(ad,f): s=np.digitize(ad,E_); return np.array([100*f[s==i].mean() if (s==i).any() else np.nan for i in range(12)])
for bx,lo,hi,a,b in (('95 up, 25 up',95,999,25,91),('85 to 95, 10 to 25',85,95,10,25)):
    print('\n===',bx)
    q=m[m.ad.notna()&(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)]; mf=steps(q.ad.values,(~q.fair).values); mfc=steps(q.ad.values,((~q.fair)|q.fterr).values); print(' MLB foul (file)      ',T(mf),'| whole %.1f'%(100*(~q.fair).mean())); mw=np.bincount(np.digitize(q.ad,E_),minlength=12)/len(q)
    g=o[(o.ev>=lo)&(o.ev<hi)&(o.lar>=a)&(o.lar<b)&(o.route>=3)]; fo=g.route.isin([3,4,5]).values; foc=(g.route!=6).values
    of=steps(g.ad.values,fo); print(' ours unglanced lines, caught in play',T(of),'| whole %.1f ; caught as foul whole %.1f'%(100*fo.mean(),100*foc.mean())); print(' gap ours-MLB         ',T(of-mf),'| sum of |gap| weighted by MLB mix %.2f'%(np.abs(of-mf)*mw).sum())
    r=np.random.default_rng(5)
    for sd in (2,4,6):
        D=np.array([steps(g.ad.values+r.normal(0,sd,len(g)),fo) for _ in range(20)]).mean(0); print(' ours + noise SD %d     '%sd,T(D),'| gap',T(D-mf),'| wtd |gap| %.2f'%(np.abs(D-mf)*mw).sum())
    # shift test: move our bat direction by a constant (as if our ball went more to pull) and see the gap
    for sh in (1,2,3,4):
        D=steps(g.ad.values+sh,fo); print(' ours shifted +%d deg (no noise)'%sh,T(D),'| wtd |gap| %.2f'%(np.abs(D-mf)*mw).sum())
    for sh,sd in ((2,2),(2,4),(3,2),(3,4)):
        D=np.array([steps(g.ad.values+sh+r.normal(0,sd,len(g)),fo) for _ in range(20)]).mean(0); print(' ours shifted +%d and noise %d'%(sh,sd),T(D),'| wtd |gap| %.2f'%(np.abs(D-mf)*mw).sum())
    # my own put-back: each glanced ball gets the line-foul share of unglanced balls in a finer cell (bat direction 2.5 deg x pitch side third x undercut half)
    x=o[(o.evp>=lo)&(o.evp<hi)&(o.lar>=a)&(o.lar<b)].copy(); x['gl']=x.route<=2; x['lf']=x.route.isin([3,4,5]); x['lfc']=x.route.isin([3,4,5,7])
    x['c1']=np.clip(np.floor(x.ad/2.5),-12,14); x['c2']=np.digitize(x.ins,[-.304,.168]); x['c3']=(x.lar-x.aa>np.median(x.lar-x.aa)).astype(int); x['c4']=np.digitize(x.evp,[100,105]) if lo>=95 else 0
    for cells,t in ((['c1'],'2.5-deg steps'),(['c1','c2','c3'],'+ side, undercut'),(['c1','c2','c3','c4'],'+ exit speed class')):
        u=x[~x.gl]; sh=u.groupby(cells)[['lf','lfc']].mean(); j=x.join(sh,on=cells,rsuffix='_c'); f1=np.where(x.gl,j.lf_c.fillna(u.lf.mean()),x.lf)*100; f2=np.where(x.gl,j.lfc_c.fillna(u.lfc.mean()),x.lfc)*100
        v=ys_mean(f1,x.y); v2=ys_mean(f2,x.y); print(' my put-back (%s): caught in play %.1f (%.1f) ; caught as foul %.1f (%.1f) | by step'%(t,v[0],v[1],v2[0],v2[1]),T(steps(x.ad.values,f1/100)))
    print(' MLB with caught foul flies as foul: whole %.1f | by step'%(100*((~q.fair)|q.fterr).mean()),T(mfc))
    # bound on untracked MLB fouls: fouls with no ev (all fouls); if a share s of them were hard air balls
    f=m[~m.fair&m.ad.notna()]; nev=f.ev.isna().sum(); h=((f.ev>=lo)&(f.ev<hi)&(f.la>=a)&(f.la<b)).sum(); tr=f.ev.notna().sum(); print(' MLB fouls with bat tracked: %d, no exit speed %d (%.1f of 100); hard-air share among tracked fouls %.2f of 100; if the untracked had the same share: whole foul share %.1f; if double that share %.1f; if none %.1f'%(len(f),nev,100*nev/len(f),100*h/tr,100*(h+nev*h/tr)/(len(q)+nev*h/tr),100*(h+2*nev*h/tr)/(len(q)+2*nev*h/tr),100*h/len(q)))
    # MLB fair lacking bat tracking: is the hard-air share the same with and without tracking
    fa=m[m.fair]; print(' MLB fair: hard-air share with bat tracked %.2f, without %.2f (n %d)'%(100*((fa.ev>=lo)&(fa.ev<hi)&(fa.la>=a)&(fa.la<b))[fa.ad.notna()].mean(),100*((fa.ev>=lo)&(fa.ev<hi)&(fa.la>=a)&(fa.la<b))[fa.ad.isna()].mean(),fa.ad.isna().sum()))
