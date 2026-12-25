# The rule on MLB years it wasn't fitted to, and what our hitters carry as their own.   SCR=.. python3 held15.py ARM-SEED,.. ARM-SEED,..
from lib15 import *; from ours15 import ours,pitches
Y={'2021-23':[2021,2022,2023],'2024-26':[2024,2025,2026]}; M={k:mlb(v) for k,v in Y.items()}; M={k:v[v.pull.abs()<=48].assign(pull=lambda x:x.pull.clip(-45,45)) for k,v in M.items()}
T=[('launch',None,'la',LB)]+[(f'{k} {n}',(a,b),c,B) for k,a,b in KB[:3] for n,c,B in (('speed','ev',EB),('place','inn',IB),('pitch speed','v',VB))]
print('mean gap to MLB, degrees, weighted by MLB\'s balls: direction\'s mean, its 10th, 50th and 90th'); hd=0
for a in sys.argv[1:]:
    O=ours(a.split(','))
    for y,D in M.items():
        r=[]
        for n,k,c,B in T:
            s=lambda x:x if k is None else x[(x.la>=k[0])&(x.la<k[1])]; m,o=s(D),s(O); w=[];g=[]
            for lo,hi in B:
                p,q=m.pull[(m[c]>=lo)&(m[c]<hi)],o.pull[(o[c]>=lo)&(o[c]<hi)]
                if len(p)>99 and len(q)>99: w.append(len(p)); g.append([abs(q.mean()-p.mean())]+[abs(np.percentile(q,z)-np.percentile(p,z)) for z in (10,50,90)])
            r.append((n,np.average(g,axis=0,weights=w)))
        if not hd: print('%-22s'%'','  '.join('%-14s'%n[:14] for n,_ in r),' all'); hd=1
        print('%-12s %-9s'%(a.split(',')[0][:11],y),'  '.join('%-14s'%('%.1f %.0f %.0f %.0f'%tuple(v)) for _,v in r),' %.2f'%np.mean([v[0] for _,v in r]))
print('one MLB period against the other:',' %.2f'%np.mean([np.average([abs(M['2021-23'].pull[(M['2021-23'][c]>=lo)&(M['2021-23'][c]<hi)].mean()-M['2024-26'].pull[(M['2024-26'][c]>=lo)&(M['2024-26'][c]<hi)].mean()) for lo,hi in B]) for n,k,c,B in T[:1]]))
print('hitters\' own centre of pull, one SD of true spread (halves of the balls), 300 balls or more')
def own(D,w): D=D[D.pull.abs()<=45].dropna(subset=['la','ev','inn','v']); x=np.c_[np.ones(len(D)),D[['la','ev','inn','v']]]; r=D.pull.values-x@np.linalg.lstsq(x,D.pull.values,rcond=None)[0]; i=np.unique(D[w].values,return_inverse=True)[1]; h=np.arange(len(D))%2; n=np.bincount(i); m=[np.bincount(i,r*(h==k))/np.maximum(1,np.bincount(i,(h==k)*1.)) for k in (0,1)]; ok=n>=300; c=np.cov(m[0][ok],m[1][ok]); return '%.2f (%d hitters)'%(max(0,c[0,1])**.5,ok.sum())
D=mlb([2024,2025,2026]); print('  MLB',own(D,'batter')); 
for a in sys.argv[1:]: O=ours(a.split(',')); O['who']=O.nm+O.path.round(5).astype(str); print('  '+a.split(',')[0],own(O,'who'))
