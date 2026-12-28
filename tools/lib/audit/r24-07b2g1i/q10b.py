# 7b2g1i step 5: is the high inside sinker's miss the pair's, the left-handed pitcher's, or the wide release's? Direction 10 50 90, ours less MLB (pitchers redrawn; hitters redrawn).   python3 -W ignore q10b.py m8
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Q=[.1,.5,.9]; q=setup(json.load(open('out/door-%s.json'%sys.argv[1]))); rng=np.random.default_rng(9)
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&(d.k<2)].reset_index(drop=True); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'qy'+os.path.basename(W))) for s in range(1,7)]
    for i,e in enumerate(ES): d['o%d'%i]=np.where(e.c>0,e.ad,np.nan)
    d['mi']=np.mean([(e.c==0) for e in ES],0); d['w']=d.release_pos_x.abs(); d=d[(d.z>2.75)&(d.ins>.25)]; LP=(d.R!=d.same)
    f=lambda D:np.mean([np.nanquantile(D['o%d'%i],Q) for i in range(6)],0)-D[D.c>0].ad.dropna().quantile(Q).values
    def b(D,k,g=f): G=list(D.groupby(k).indices.values()); return np.std([g(D.iloc[np.concatenate([G[j] for j in rng.integers(0,len(G),len(G))])]) for _ in range(150)],0)
    ms=lambda D:np.array([100*(D.mi.mean()-(D.c==0).mean())])
    print('##',Y,'high inside')
    for l,m in [('sinker '+n,(d.k==1)&(d.R==r)&(d.same==s)) for n,r,s in (('RvR',True,True),('RvL',True,False),('LvL',False,True),('LvR',False,False))]+[('four-seam '+n,(d.k==0)&(d.R==r)&(d.same==s)) for n,r,s in (('RvR',True,True),('RvL',True,False),('LvL',False,True),('LvR',False,False))]+[('sinker %s, release %s'%(n,t),(d.k==1)&LP.eq(h)&d.w.between(a,c)) for n,h in (('left-handers',True),('right-handers',False)) for t,a,c in (('under 1.8 ft',0,1.8),('1.8 to 2.6',1.8,2.6),('over 2.6',2.6,9))]:
        D=d[m]; print('  %-40s n %5d, %3d pitchers | %s (%s; %s) | misses ours less MLB %+.1f (%.1f; %.1f)'%(l,(D.c>0).sum(),D.pitcher.nunique(),T(f(D),'%+.1f'),T(b(D,'pitcher'),'%.1f'),T(b(D,'batter'),'%.1f'),ms(D)[0],b(D,'pitcher',ms)[0],b(D,'batter',ms)[0]))
