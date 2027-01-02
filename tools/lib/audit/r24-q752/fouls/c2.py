import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
from scipy.optimize import nnls
if __name__=='__main__':
    m=mlb(); f=m[(m.res==1)&m.bs.notna()&m.z.notna()&m.dep.notna()].copy(); f['mis']=f.ev.isna()
    LE=[-60,-40,-20,0,10,25,40,55,70]; f['l']=np.where(f.mis,-1,np.digitize(f.la,LE)); nl=len(LE)+1
    def fit(f,cells):
        c=pd.factorize(cells)[0]; C=c.max()+1; N=np.zeros((C,nl)); ok=~f.mis.values; np.add.at(N,(c[ok],f.l.values[ok]),1); M=np.bincount(c[f.mis.values],minlength=C).astype(float); tot=N.sum(1)+M; g=tot>=200
        w=1/np.sqrt(np.maximum(M[g],1)); rho,_=nnls(N[g]*w[:,None],M[g]*w); r=rho/(1+rho); pred=N[g]@rho
        return r,np.corrcoef(pred/tot[g],M[g]/tot[g])[0,1],g.sum(),(rho*N.sum(0))/ (rho*N.sum(0)).sum()
    zc=np.digitize(f.z,[1.3,1.6,1.9,2.2,2.5,2.8,3.1,3.4]); ac=np.digitize(f.aa,[-5,2,8,14,20,26]); ic=np.digitize(f.ins,[-.5,-.1,.3,.7]); dc=np.digitize(f.ad,[-20,-7,7,20]); pc=np.digitize(f.dep,[20,28,36,44])
    for lab,cells in (('z x aa x kind',zc*100+ac*10+f.kind),('z x aa x ins x kind',zc*1000+ac*100+ic*10+f.kind),('z x aa x ad x dep',zc*1000+ac*100+dc*10+pc),('z x ins x ad x kind',zc*1000+ic*100+dc*10+f.kind)):
        r,cc,n,shr=fit(f,cells.values if hasattr(cells,'values') else cells)
        print('%-22s cells %4d fit corr %.2f | share of each launch step\'s fouls lost (steps under -60,-40,-20,0,10,25,40,55,70,up): %s | where the lost fouls are, of 100: %s'%(lab,n,cc,' '.join('%.2f'%x for x in r),' '.join('%.0f'%(100*x) for x in shr)))
    # bootstrap by batter on the second spec
    cells=(zc*1000+ac*100+ic*10+f.kind).values; r0=fit(f,cells)[0]; rng=np.random.default_rng(3); ids=f.who.values; u,inv=np.unique(ids,return_inverse=True); order=np.argsort(inv,kind='stable'); cnt=np.bincount(inv); st=np.r_[0,np.cumsum(cnt)]; R=[];S=[]
    for _ in range(30):
        pick=rng.integers(0,len(u),len(u)); idx=np.concatenate([order[st[p]:st[p+1]] for p in pick]); a=fit(f.iloc[idx],cells[idx]); R.append(a[0]); S.append(a[3])
    print('batter bootstrap SD of lost shares:',' '.join('%.2f'%x for x in np.std(R,0)),'| of where-lost:',' '.join('%.0f'%(100*x) for x in np.std(S,0)))
    # proxies: missing vs present means
    print('\nproxies, fouls without a reading beside fouls with: mean (SD)')
    for c in ('bs','dep','ad','aa','tl','sl','z','ins','mph'): print('  %-4s no reading %6.2f (%5.2f) | reading %6.2f (%5.2f) | read & la<-40: %6.2f (%5.2f) | read & la>55: %6.2f (%5.2f) | read & ev>=95: %6.2f (%5.2f)'%(c,f[c][f.mis].mean(),f[c][f.mis].std(),f[c][~f.mis].mean(),f[c][~f.mis].std(),f[c][(f.la<-40)].mean(),f[c][(f.la<-40)].std(),f[c][(f.la>55)].mean(),f[c][(f.la>55)].std(),f[c][(f.ev>=95)].mean(),f[c][(f.ev>=95)].std()))
    # share of read fouls with la<-40 and missing share by z
    print('\nby pitch height (ft edges 1.3..3.4): no reading of 100 | of read: la<-40 | la>55 | ev>=95 | ev<60')
    for j in range(9):
        x=f[zc==j]; g=x[~x.mis]; print('  z step %d n %6d: %5.1f | %5.1f | %5.1f | %5.1f | %5.1f'%(j,len(x),100*x.mis.mean(),100*(g.la<-40).mean(),100*(g.la>55).mean(),100*(g.ev>=95).mean(),100*(g.ev<60).mean()))
