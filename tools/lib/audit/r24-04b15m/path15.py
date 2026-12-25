# What one SD of Swing Path does to a hitter's pull, MLB's hitters by their own mean attack angle and ours by their Swing Path (nothing is changed by this; pathPull is the owner's).   SCR=.. python3 path15.py ARM:901-904 ..
from lib15 import *; from ours15 import ours
def rd(D,g,n):
    D=D[D.pull.abs()<=48].copy(); D['pull']=D.pull.clip(-45,45); o=[]
    for nm,sel,c in (('all, place and pitch held',D.la>-91,['inn','v']),('launch held too',D.la>-91,['inn','v','la','e']),('depth held too',D.la>-91,['inn','v','la','e','depth']),('grounders',D.la<10,['inn','v']),('liners',D.la.between(10,25),['inn','v']),('flies',D.la.between(25,50),['inn','v']),('flies 95+',D.la.between(25,50)&(D.ev>=95),['inn','v']),('share of flies pulled 15+, %',D.la.between(25,50),['inn','v'])):
        q=D[sel].dropna(subset=c+['P']); y=(100.*(q.pull>15)).values if 'share' in nm else q.pull.values; x=np.c_[np.ones(len(q)),q.P,(q[c]-q[c].mean())]; XX=np.linalg.inv(x.T@x); b=XX@x.T@y; r=y-x@b; k,w=np.unique(q[g].values,return_inverse=True); U=np.stack([np.bincount(w,x[:,i]*r,len(k)) for i in range(x.shape[1])],1); V=XX@U.T@U@XX; o.append((nm,b[1],V[1,1]**.5))
    y=[(D.depth[D.depth.notna()&D.P.notna()],D.P[D.depth.notna()&D.P.notna()])]; o.append(('depth, inches',np.polyfit(y[0][1],y[0][0],1)[0],0)); return n,o
R=[]
for ys in ([2024,2025,2026],[2025]):
    M=parts(mlb(ys)); g=M.groupby('batter').aa.agg(['mean','size']); g=g[g['size']>=200]; s=g['mean'].std(ddof=1); M['P']=M.batter.map((g['mean']-g['mean'].mean())/s); R.append(rd(M,'batter','MLB %s (SD %.2f, %d)'%(ys[-1] if len(ys)==1 else 'all',s,len(g))))
for a in sys.argv[1:]:
    n,s=a.split(':'); x,y=map(int,s.split('-')); O=ours([f'{n}-{i}' for i in range(x,y+1)]); O['P']=O.path; O['who']=O.nm+O.path.round(4).astype(str); R.append(rd(O,'who',n))
print('%-32s'%'degrees of pull a SD (error)','  '.join('%22s'%n for n,_ in R)); [print('%-32s'%R[0][1][i][0],'  '.join('%15.2f (%.2f)'%o[i][1:] for _,o in R)) for i in range(len(R[0][1]))]
