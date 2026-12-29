# 7b2q10: the infielder's own outs and the plays at third with the luck of the going, the looking and the tag taken out: each logged ball's own chance (lib643.py's formulas), summed; and with every runner's Daring averaged over, so two deals of Daring can be told from two rules.   python3 -I -W ignore luck656.py ARM=FILE.nf ..
import sys; F=[x.split('=') for x in sys.argv[1:]]; sys.argv=sys.argv[:1]; exec(open(__file__.replace('luck656','read656')).read().split('\nT={}')[0])
for a,f in F:
    q=load(f); o=((q.open==1)&(q.occ==2)&(q.code!=4)).values; z=base(q,N)+np.where(q.short,N['clock']*q.F.values+hat(q.sdir.values,N['KI'])@np.array(N['turn']),0); p=sg(z+N['own']*q.u.values); p0=pmean(z,N['own']); th=pth(q,N); at=((q.choice==3)&(q.go==1)).values; out=((q.choice==3)&(q.end==0)).values
    sF=q.F.values; r=np.random.default_rng(1); m=r.normal(N['ask'],N['sd'],(400,len(q))); lk=looks(q,N); wo=(lk*((sF>m)*(tag(sF)))).mean(0)
    v=lambda x:'%.1f (%.1f)'%(K*(x[o]).sum(),K*(x*(1-x))[o].sum()**.5)
    print('%-12s balls %d | thrown at him, second alone, a season: played %.1f, his chances %s, every Daring averaged %s | own outs: played %.1f, chances %s, averaged %s'%(a,o.sum(),K*(at&o).sum(),v(p*th),v(p0*th),K*(out&o).sum(),v(p*wo),v(p0*wo)))
