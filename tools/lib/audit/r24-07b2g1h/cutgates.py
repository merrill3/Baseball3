# 7b2g1h step 5, told beside the gates: 558's pair gates whole, by side in three and by height in three, all swings, luck by people.   python3 -W ignore cutgates.py POINT [2026]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; Y=(2026,) if '2026' in sys.argv else (2024,2025); SZ=json.load(open('../r24-07b2g1e/out/sizes.json')); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; d=swings(None,Y); d=d[d.bat_speed>=50].reset_index(drop=True); write(d); q=setup(json.load(open('out/door-%s.json'%nm))); ES=[told(d,run({**q,'seed':s},'sg'+os.path.basename(W))) for s in (1,2)]; pr=((~d.R)*2+(~d.same.astype(bool))*1).values; rng=np.random.default_rng(6)
I=d.ins.values; SD=[('whole',np.ones(len(d),bool)),('outside',I<-.25),('middle',np.abs(I)<=.25),('inside',I>.25),('low',d.z.values<2),('mid height',d.z.between(2,3).values),('high',d.z.values>3)]; tot={}
for l,s in SD:
    n=bad=past=0; o=[]
    for k in range(6):
        for p in range(4):
            z=SZ.get('%s %s'%(PR[p],KD[k])); g=np.flatnonzero((d.k==k).values&(pr==p)&s); a=np.where((d.c.values[g]>0),d.ad.values[g],np.nan); b=[np.where(e.c.values[g]>0,e.ad.values[g],np.nan) for e in ES]
            if z is None or np.isfinite(a).sum()<400: continue
            f=lambda j:np.mean([np.nanquantile(x[j],Q) for x in b],0)-np.nanquantile(a[j],Q); m=f(np.arange(len(g))); V=0
            for key in ('pitcher','batter'): c=pd.factorize(d[key].values[g])[0]; G=np.split(np.argsort(c,kind='stable'),np.cumsum(np.bincount(c))[:-1]); V=V+np.var([f(np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))])) for _ in range(40)],axis=0)
            s_=np.sqrt(V)
            for j in range(3):
                n+=1; x=abs(m[j])-z[j]
                if x>0: bad+=1; past+=x>2*s_[j]; o.append('%s%s %s %s %+.1f (%.1f; size %.1f)'%('** ' if x>2*s_[j] else '',PR[p],KD[k],('10th','middle','90th')[j],m[j],s_[j],z[j]))
    print('## %s %s %s: over the size %d of %d, %d past luck by people'%(nm,Y,l,bad,n,past)); print('   '+' | '.join(o))
