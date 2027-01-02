import numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; q=pd.read_pickle(S+'chops.pkl'); ok=q.ok.values
print('per man on tracked chops: sd mark, sd track, corr, sd gap')
for p,g in q[q.ok].groupby('man'): print(' %d: %.1f %.1f %.2f %.1f'%(p,g.r.std(),g.t0.std(),np.corrcoef(g.r,g.t0)[0,1],g.gap.std()))
P=[10,50,90]; pc=lambda v:np.percentile(v,P); CELLS=[(lo,hi,c,e) for lo,hi in ((-50.5,-36),(-65.5,-50.5),(-99,-65.5)) for c,e in ((0,40),(40,50),(50,60),(60,70))]
def er(v,y,rn): v=np.asarray(v); y=np.asarray(y); return np.maximum(np.std([pc(rn.choice(v,len(v))) for _ in range(200)],0),np.std([pc(v[y==u]) for u in sorted(set(y))],0,ddof=1)/3**.5)
cut=lambda z,c:z[(z.la<=c[1])&(z.la>c[0])&(z.ev>=c[2])&(z.ev<c[3])]
rn=np.random.default_rng(1); OLD={}; ERR={}
for c in CELLS: z=cut(q,c); OLD[c]=pc(z.r); ERR[c]=er(z.r,z.y,rn)
print('old pins: '+' | '.join(' '.join('%.0f'%v for v in OLD[c]) for c in CELLS))
g=q.gap[q.ok].groupby(q.man[q.ok]).mean()
def new(seed,mode):
    r=np.random.default_rng(seed); n=len(q); J=lambda:r.uniform(-7.5,7.5,n)
    if mode=='nojit': t=q.t0.values
    else: t=np.hypot(q.tx+J(),q.ty+J()).values
    if mode=='borrow':   # untracked of the four take a tracked like ball's gap (same man), drawn
        add=np.zeros(n)
        for p in (3,4,5,6):
            k=(q.man==p).values&~ok; pool=(t-q.r.values)[(q.man==p).values&ok]; add[k]=r.choice(pool,k.sum())
    else: add=q.man.map(g).fillna(0).values
    return np.where(ok,t,q.r.values+add)
def nullq(seed):   # the MARK itself put on the track's 15 ft squares and spread: what the squares alone do
    r=np.random.default_rng(seed); n=len(q); four=q.man.between(3,6).values
    X=np.round(q.x/15)*15+r.uniform(-7.5,7.5,n); Z=np.round((q.z-.5)/15)*15+.5+r.uniform(-7.5,7.5,n); return np.where(ok,np.hypot(X,Z),q.r.values)
def count(v,joint=False,rn=np.random.default_rng(2)):
    c1=c2=0; D=[]
    for c in CELLS:
        k=((q.la<=c[1])&(q.la>c[0])&(q.ev>=c[2])&(q.ev<c[3])).values; n_=pc(v[k]); e=ERR[c]
        if joint: e=np.hypot(e,er(v[k],q.y.values[k],rn))
        x=(n_-OLD[c])/e; c1+=(abs(x)>1).sum(); c2+=(abs(x)>2).sum(); D.append(n_-OLD[c])
    return c1,c2,np.array(D)
for mode in ('nojit','jit','borrow'):
    R=[count(new(s,mode)) for s in range(40 if mode!='nojit' else 1)]; a=np.array([r[0] for r in R]); b=np.array([r[1] for r in R]); D=np.mean([r[2] for r in R],0)
    print('%s: past one %.1f (min %d max %d), past two %.1f (min %d max %d) of 36; mean move of 10th 50th 90th by band: %s; numbers moved up %d, down %d (over .5 ft)'%(mode,a.mean(),a.min(),a.max(),b.mean(),b.min(),b.max(),' | '.join(' '.join('%+.1f'%v for v in D[i*4:(i+1)*4].mean(0)) for i in range(3)),(D>.5).sum(),(D<-.5).sum()))
R=[count(new(s,'jit'),joint=True) for s in range(10)]; print('jit, against the joint error (old and new): past one %.1f, past two %.1f'%(np.mean([r[0] for r in R]),np.mean([r[1] for r in R])))
R=[count(nullq(s)) for s in range(40)]; a=np.array([r[0] for r in R]); b=np.array([r[1] for r in R]); D=np.mean([r[2] for r in R],0)
print('NULL (the mark itself on the squares, spread): past one %.1f (min %d max %d), past two %.1f (min %d max %d); mean move by band: %s'%(a.mean(),a.min(),a.max(),b.mean(),b.min(),b.max(),' | '.join(' '.join('%+.1f'%v for v in D[i*4:(i+1)*4].mean(0)) for i in range(3))))
# by year: the new less old medians of the two flatter bands
for y in (2024,2025,2026):
    v=new(7,'jit'); d=[]
    for c in CELLS[:8]:
        k=((q.la<=c[1])&(q.la>c[0])&(q.ev>=c[2])&(q.ev<c[3])&(q.y==y)).values; d.append(np.percentile(v[k],50)-np.percentile(q.r.values[k],50))
    print(' year %d: median moves, flatter bands: %s'%(y,' '.join('%+.0f'%x for x in d)))
