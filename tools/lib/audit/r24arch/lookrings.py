import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24arch'); sys.argv.append('--norm')
import looking as K,numpy as np; K.NORM=True
D='/tmp/claude-0/s/436410762147/scratchpad/chk/w2ec/w2-%d/pitches-*'
from multiprocessing import Pool
with Pool(4) as p: R=p.map(K.load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[D%s for s in(104,105,106)])
o=sum(r[0] for r in R[3:]); xs=abs(np.arange(20)*.2-1.9); zs=np.arange(20)*.2+.1; X,Z=np.meshgrid(xs,zs,indexing='ij'); d=np.maximum(X/.83,abs(Z-2.5)/.9)
for lo,hi in((0,.35),(.35,.6),(.6,.8),(.8,1.),(1.,1.25),(1.25,1.6)):
    m=(d>=lo)&(d<hi); f=lambda g:(100*g[0][m].sum()/g[0].sum(),100*g[1][m].sum()/g[0][m].sum(),100*g[2][m].sum()/g[1][m].sum()); print('ring %.2f-%.2f share, taken %%, called %%: ours'%(lo,hi),np.round(f(o),1),*[np.round(f(r[0]),1) for r in R[:3]])
