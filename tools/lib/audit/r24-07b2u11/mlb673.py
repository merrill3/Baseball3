# 7b2u11 part 2, MLB's own tries: the list against the table, the row by year, seconds a foot, what a right model reads. Counts only.   python3 -W ignore mlb673.py > out/mlb673.txt
from lib673 import *
from scipy.optimize import brentq
from scipy.special import ndtr
CAP=87.75
def curve(d,v):             # 561's curve on a run of 87.75 ft less a 12 ft lead: his speed d feet from second, and the seconds he still needs
    x=np.maximum(CAP-12.-d,1.); t=crun(x,v); T=crun(np.full(len(v),CAP-12.),v); return v*(1-np.exp(-t/TAU)),T-t
def onto(k): return k.assign(g=pd.factorize(k.g)[0])
def used(k): return onto(k[k.d.notna()&k.sp.notna()])
if __name__=='__main__':
    k=mlbtries(); K=mtabs()['c']; print('tries listed %d; caught %.2f of 100; without: distance %d, speed %d, pop %d, seconds to go %d; delayed %d, pitchouts %d, throw held %d'%(len(k),100*k.out.mean(),k.d.isna().sum(),k.sp.isna().sum(),k['pop'].isna().sum(),k.s.isna().sum(),k.is_sba_delayed.sum(),k.is_pitchout.sum(),k.is_throw_held.sum()))
    print('throws: '+', '.join('%s %d (caught %.0f)'%(a,len(q),100*q.out.mean()) for a,q in k.groupby('throw')))
    g=k.groupby(['cat','y']).agg(n=('out','size'),cs=('out','sum'),pop=('pop','mean'),d=('d','mean'),sp=('sp','mean')).reset_index(); j=K.merge(g,left_on=['id','y'],right_on=['cat','y'],suffixes=('','x')); print('against the table: %d catcher-seasons there, %d matched; tries the same in %d, outs in %d; biggest gap in mean distance %.2f ft, pop %.3f s, speed %.2f'%(len(K),len(j),(j.n==j.nx).sum(),(j.cs==j.csx).sum(),(j.dist-j.d).abs().max(),(j['pop']-j.popx).abs().max(),(j.sp-j.spx).abs().max()))
    k=used(k); print('years   a foot (error)  tenth (error)  catcher-seasons')
    for y in ([2024],[2025],[2026],[2024,2025,2026]):
        r=row(onto(k[k.y.isin(y)]),full=True); q=K[K.y.isin(y)]; c=R.catch(q); print('%-18s list %.2f (%.2f) %6.2f (%.2f) %d | table %.2f (%.2f) %6.2f (%.2f)'%(' '.join(map(str,y)),*r[:5],*c['a foot farther at the catch'],*c["catcher's tenth, distance and speed held"]))
    # seconds a foot
    vc,sc=curve(k.d.values,k.sp.values); q=k.s.notna(); X=np.column_stack([np.ones(q.sum()),k.d[q]-56,k.sp[q]-27.5,(k.d[q]-56)**2]); b,*_=np.linalg.lstsq(X,k.s[q],rcond=None); e=k.s[q]-X@b
    print("Savant's seconds to go on feet to go and top speed: %.4f s a foot, %.4f s a ft/s; left over %.3f s (of %.3f)"%(b[1],b[2],e.std(),k.s[q].std())); print("561's curve at his top speed: speed at the catch 10 25 50 75 90 %s (mean %.2f, %.0f of 100 of top); %.4f s a foot; its seconds to go less Savant's: mean %+.3f, sd %.3f"%(pcs(vc,f='%.1f'),vc.mean(),100*(vc/k.sp).mean(),(1/vc).mean(),np.nanmean(sc-k.s),np.nanstd(sc-k.s)))
    k['sc']=sc; k['m1']=k.s; k['m2']=k.sc; k['m1']=k.m1.fillna(k.m1.mean()); z=[row(k,x,x=1.)[0] for x in ('m1','m2')]; T=row(k)[2]; print('seconds a foot between catchers: by Savant\'s seconds %.4f, by the curve %.4f. MLB\'s tenth %.2f asks a foot of %.2f and %.2f; it reads %.2f'%(*z,T,T*10*z[0],T*10*z[1],row(k)[0]))
    # tries of one catcher-season against each other, and parts of the list
    print('between tries of one catcher-season, speed held: a foot %.2f (%.2f); seconds to go in place of feet: %.1f men a tenth'%(*within(k),within(k.assign(d=k.m1),'out')[0]/10)); w=within(k,'exp_cs'); print("Savant's own expected chance: between tries a foot %.2f; the row on it: a foot %.2f, tenth %.2f; caught expected %.1f"%(w[0],*[row(k,'exp_cs')[i] for i in (0,2)],100*k.exp_cs.mean()))
    for nm,m in (('no delayed steals',k.is_sba_delayed==0),('tracked throws only',k.is_throw_tracked==1),('throws made (none held)',k.is_throw_held==0)): x=onto(k[m]); r=row(x); print('  %-26s %5d tries: row %.2f (%.2f), tenth %.2f (%.2f); between tries %.2f (%.2f)'%(nm,len(x),*r,*within(x)))
    f=k.d.round(0); print('caught of 100 (tries) by feet to go: '+' | '.join('%d-%d %.1f (%d)'%(a,b,100*k.out[(k.d>=a)&(k.d<b)].mean(),((k.d>=a)&(k.d<b)).sum()) for a,b in zip((40,50,52,54,56,58,60,62,64),(50,52,54,56,58,60,62,64,80))))
    # the right model: MLB's own tries; out if a normal curve of seconds to spare says so; its width set so that the row's tenth is MLB's
    a=means(k,['pop'],1)['pop']; pc=np.where(a[k.g]>0,a[k.g],np.nan); pc=np.where(np.isnan(pc),np.nanmean(pc),pc); pt=k['pop'].fillna(pd.Series(pc,index=k.index)).values; o=k.out.mean(); rng=np.random.default_rng(673); real=row(k); print("the right model (own pop: each try's own time; else the catcher's mean): expected tenth set to %.2f"%real[2])
    for nm,s,p in (("Savant's seconds, the catcher's mean pop",k.m1.values,pc),("the curve's seconds, the catcher's mean pop",k.sc.values,pc),("Savant's seconds, the try's own pop",k.m1.values,pt),("the curve's seconds, the try's own pop",k.sc.values,pt)):
        def P(A): u=p-s; L=brentq(lambda l:ndtr(-(u+l)/A).mean()-o,-3,3); return ndtr(-(u+L)/A)
        F=lambda A:row(k.assign(q=P(A)),'q')[2]-real[2]; G=[(A,F(A)) for A in np.arange(.08,.8,.04)]; hit=[(x,y) for x,y in zip(G,G[1:]) if x[1]*y[1]<=0]
        if not hit: print('  %-44s no width gives MLB\'s tenth: %.1f at most'%(nm,max(x[1] for x in G)+real[2])); continue
        A=brentq(F,hit[-1][0][0],hit[-1][1][0]); q=P(A); r=row(k.assign(q=q),'q'); D=np.array([row(k.assign(q=(rng.random(len(q))<q)*1.),'q') for _ in range(400)]); kap=r[0]/r[2]; J=D[:,0]-kap*D[:,2]; sd=D[:,0].std(); print('  %-44s width %.3f s; a foot %.2f, tenth %.2f; between tries %.2f | drawn outs: sd of the foot %.2f, 10 25 50 75 90 %s; at %.2f or less %.1f of 100 | MLB sits %.1f of these errors off, %.1f of the judged .58; with the tenth\'s own error in it %.1f'%(nm,A,r[0],r[2],within(k.assign(q=q),'q')[0],sd,pcs(D[:,0]),real[0],100*np.mean(D[:,0]<=real[0]),(real[0]-r[0])/sd,(real[0]-r[0])/.58,(real[0]-kap*real[2])/J.std()))
