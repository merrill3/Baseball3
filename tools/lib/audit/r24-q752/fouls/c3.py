import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
LE=[-20,0,10,18,25,32,40,50]; LN=('under -20','-20 to 0','0 to 10','10 to 18','18 to 25','25 to 32','32 to 40','40 to 50','50 up')
RE=[-60,-40,-20,0,10,25,40,55,70]; RR=np.array([.46,.11,.30,0,0,.145,.02,.055,.125,.045])
def wq(v,w,p):
    i=np.argsort(v); v=v[i]; w=w[i]; c=np.cumsum(w)-w/2; c/=w.sum(); return np.interp(np.array(p)/100,c,v)
if __name__=='__main__':
    m=mlb(); oa=ours(False); o=oa[oa.res>0].copy(); GO=oa.groupby('y').game.nunique().sum(); GM=m[m.res==2].groupby('y').game.nunique().sum()
    f=m[m.res==1].copy(); mis=f.ev.isna().values; fr=f[~mis]; fair=m[(m.res==2)&m.ev.notna()]; nm=mis.sum(); print('MLB fouls %d, unread %d (%.2f of 100); fair with ev %d'%(len(f),nm,100*mis.mean(),len(fair)))
    def rep(lab,ev,w,la=None):
        a=np.r_[fair.ev.values,ev]; wa=np.r_[np.ones(len(fair)),w]
        s='  %-44s fouls: mean %5.1f | %s | 95 up a game %.2f | all touched median %.1f'%(lab,(ev*w).sum()/w.sum(),T(wq(ev,w,PC)),(w*(ev>=95)).sum()/GM,wq(a,wa,[50])[0])
        if la is not None:
            l=np.digitize(la,LE); s+=' | median by launch step: '+T([wq(ev[l==j],w[l==j],[50])[0] for j in range(9)])
        print(s)
    one=np.ones(len(fr))
    print('== MLB fouls under each reading of the unread 12.3 of 100')
    rep('as read (the report)',fr.ev.values,one,fr.la.values)
    rep('A. unread all at 55 mph',np.r_[fr.ev.values,np.full(nm,55.)],np.ones(len(f)))
    rep('B. unread typical (at random)',fr.ev.values,one*len(f)/len(fr),fr.la.values)
    # C hot deck by cells
    rng=np.random.default_rng(11)
    f['c1']=(np.digitize(f.z,[1.6,2.1,2.6,3.1])*1000+np.digitize(f.aa,[0,8,16])*100+np.digitize(f.ad,[-20,-7,7,20])*10+np.digitize(f.dep,[22,30,38]))*3+f.kind; f['c0']=np.digitize(f.z,[1.6,2.1,2.6,3.1])*3+f.kind
    f.loc[f.bs.isna(),'c1']=-1
    evC=[];laC=[]
    for key in ('c1','c0'):
        pass
    grp1={k:g[['ev','la']].values for k,g in f[~mis].groupby('c1')}; grp0={k:g[['ev','la']].values for k,g in f[~mis].groupby('c0')}
    out=np.zeros((nm,2)); i=0
    for (c1,c0),n in f[mis].groupby(['c1','c0']).size().items():
        src=grp1.get(c1) if c1>=0 and c1 in grp1 and len(grp1[c1])>=30 else grp0[c0]; out[i:i+n]=src[rng.integers(0,len(src),n)]; i+=n
    rep('C. unread typical for their pitch and swing',np.r_[fr.ev.values,out[:,0]],np.ones(len(f)),np.r_[fr.la.values,out[:,1]])
    print('     C: the unread fouls, as imputed: median %.1f, 95 up of 100 %.1f (read: %.1f), launch under -20: %.1f of 100 (read %.1f)'%(np.median(out[:,0]),100*(out[:,0]>=95).mean(),100*(fr.ev>=95).mean(),100*(out[:,1]<-20).mean(),100*(fr.la<-20).mean()))
    # D regression rule: lost share by launch step
    rl=np.digitize(fr.la.values,RE); rho=RR/(1-RR); tot=(rho[rl]).sum(); rho=rho*nm/tot; wD=1+rho[rl]; print('     D: rule rescaled x%.2f to give the 12.3; lost share by step: %s'%(nm/tot,' '.join('%.2f'%(x/(1+x)) for x in rho)))
    rep('D. unread by launch step (my fitted rule)',fr.ev.values,wD,fr.la.values)
    # E: all unread are topped (under -40): take read fouls under -40
    lo=fr.ev.values[fr.la.values<-40]; rep('E. unread all like read fouls under -40 deg',np.r_[fr.ev.values,lo[rng.integers(0,len(lo),nm)]],np.ones(len(f)))
    hi=fr.ev.values[(fr.ad.values>7)&(fr.la.values>-20)&(fr.la.values<32)]; rep('F. (unlikely) unread all like pulled low-air fouls',np.r_[fr.ev.values,hi[rng.integers(0,len(hi),nm)]],np.ones(len(f)))
    # ours, cut like MLB
    of=o[o.res==1]; ofair=o[o.res==2]
    def repo(lab,w):
        ev=of.ev.values; a=np.r_[ofair.ev.values,ev]; wa=np.r_[np.ones(len(ofair)),w]; l=np.digitize(of.la.values,LE)
        print('  %-44s fouls kept %.1f of 100: mean %5.1f | %s | 95 up a game %.2f | all touched median %.1f | median by launch step: %s'%(lab,100*w.mean(),(ev*w).sum()/w.sum(),T(wq(ev,w,PC)),(w*(ev>=95)).sum()/GO,wq(a,wa,[50])[0],T([wq(ev[l==j],w[l==j],[50])[0] for j in range(9)])))
    print('\n== OURS, cut to what MLB could have read')
    repo('every foul (the report)',np.ones(len(of)))
    ol=np.digitize(of.la.values,RE); r2=rho/(1+rho); repo('D. my rule by launch step',1-r2[ol])
    cut=np.percentile(of.la.values,12.26); repo('E. lowest launches dropped (under %.0f deg)'%cut,(of.la.values>=cut).astype(float))
    cut=np.percentile(of.ev.values,12.26); repo('softest dropped (under %.1f mph)'%cut,(of.ev.values>=cut).astype(float))
    # fouls a game by step, MLB read / D-adjusted / ours
    lm=np.digitize(fr.la.values,LE); lo_=np.digitize(of.la.values,LE)
    print('\nfouls a game by launch step: MLB read | MLB with D\'s unread added | ours'); 
    for j in range(9): print('   %-10s %5.1f | %5.1f | %5.1f'%(LN[j],(lm==j).sum()/GM,wD[lm==j].sum()/GM,(lo_==j).sum()/GO))
    # errors for the headline medians: batter bootstrap
    e=boot_m(fr,lambda x: np.r_[pct(x.ev),100*(x.ev>=95).mean()],60); print('\nMLB foul percentiles batter-bootstrap SD: %s ; 95up share SD %.2f'%(T(e[:5],'%.2f'),e[5]))
    e=seas(of,lambda x: np.r_[pct(x.ev),100*(x.ev>=95).mean()]); print('ours foul percentiles season error: %s ; 95up share %.2f'%(T(e[:5],'%.2f'),e[5]))
    gy=[((fr.y==y)&(fr.ev>=95)).sum()/m[(m.res==2)&(m.y==y)].game.nunique() for y in (2024,2025,2026)]; print('MLB hard fouls a game by year %s -> mean %.2f err %.2f'%(T(gy,'%.2f'),np.mean(gy),np.std(gy,ddof=1)/np.sqrt(3)))
