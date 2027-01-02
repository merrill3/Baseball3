import json,glob,sys
import numpy as np
from scipy.stats import chi2
sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v751/code/my')
R='/tmp/claude-0/s/436410762147/scratchpad/v751/code/'
Y=json.load(open(R+'lite/tools/lib/audit/r24-07b2y3d3/arms/y8.json')); B=Y['ERR.bases']
def load(files):
    st={}
    for f in files:
        for k,v in json.load(open(f))['draws'].items():
            kind,o,s,i=k.split('|'); d=st.setdefault((kind,int(o),int(s)),{}); d[int(i)]=d.get(int(i),0)+v
    return st
rng=np.random.default_rng(11)
def distort(p,how):
    p=np.array(p,float)
    if how is None: return p
    c=np.concatenate([[0],np.cumsum(p)]); c[-1]=1.0
    if how=='m02':  # every boundary but the last moved down .02
        b=c.copy(); b[1:-1]=np.clip(b[1:-1]-0.02,0,1); b=np.maximum.accumulate(b); return np.diff(b)
    if how=='m05':  # u scaled by .9: only cumulative mass below .9 reachable, stretched
        b=np.minimum(c,0.9)/0.9; q=np.diff(b); 
        # the last entry always takes what is left (fallback)
        return q
    if how=='m03r': return p
def run(st,reps,how=None):
    keys=list(st.keys()); out=np.zeros((reps,5)); meta=None
    tot=[np.zeros(reps) for _ in range(2)]
    A=np.zeros(reps); Bv=np.zeros(reps); cells=0; lists_any=0; lists_full=0; cellsB=0; listsB=0; sump=0
    for key in keys:
        L=B[key[0]][key[1]][key[2]]; n=sum(st[key].values()); p=np.array([e[0] for e in L]); p=p/p.sum(); ex=n*p; keep=ex>=5
        q=distort(p,how); q=q/q.sum()
        X=rng.multinomial(n,q,size=reps)
        if keep.any():
            A+=(((X[:,keep]-ex[keep])**2)/ex[keep]).sum(1); Bv+=(((X[:,keep]-ex[keep])**2)/ex[keep]).sum(1)
            cells+=keep.sum(); lists_any+=1; sump+=p[keep].sum(); cellsB+=keep.sum()
            if keep.all(): lists_full+=1; listsB+=1
        re=ex[~keep].sum()
        if (~keep).any() and re>=5:
            rx=X[:,~keep].sum(1); Bv+=(rx-re)**2/re; cellsB+=1; listsB+=1
    return A,Bv,dict(cells=int(cells),lists_any=lists_any,lists_full=lists_full,mean_exact=float(cells-sump),cellsB=int(cellsB),listsB=listsB)
def obs(st):
    A=0;Bv=0
    for key,c in st.items():
        L=B[key[0]][key[1]][key[2]]; n=sum(c.values()); p=np.array([e[0] for e in L]); ex=n*p; keep=ex>=5; x=np.array([c.get(i,0) for i in range(len(L))])
        A+=(((x[keep]-ex[keep])**2)/ex[keep]).sum(); Bv+=(((x[keep]-ex[keep])**2)/ex[keep]).sum(); re=ex[~keep].sum()
        if (~keep).any() and re>=5: Bv+=(x[~keep].sum()-re)**2/re
    return A,Bv
files=sorted(glob.glob(R+'runs/y8_*.json'))
sets=[('16,000 games',files),('8,000 games (first 8 seeds)',files[:8]),('8,000 games (last 8)',files[8:]),('4,000 games',files[:4]),('1,000 games (seed 7)',[f for f in files if f.endswith('y8_7.json')])]
for name,fs in sets:
    st=load(fs); n=sum(sum(c.values()) for c in st.values()); reps=20000
    A,Bv,m=run(st,reps); oA,oB=obs(st)
    d1=m['cells']; d2=m['cells']-m['lists_any']; d3=m['cells']-m['lists_full']; dB=m['cellsB']-m['listsB']
    f=lambda S,d: (S>chi2.ppf(0.95,d)).mean()
    print('%s: draws %d, cells with expected>=5: %d in %d lists (%d lists whole)'%(name,n,d1,m['lists_any'],m['lists_full']))
    print('   observed chi2 %.1f; a sound build: mean %.1f (exact %.1f), 95th pct %.1f, 99th %.1f; observed sits at the %.0fth pct'%(oA,A.mean(),m['mean_exact'],np.quantile(A,.95),np.quantile(A,.99),100*(A<oA).mean()))
    print('   share of sound builds past the chi-square 95th pct: df=cells (%d) %.4f; df=cells-lists (%d) %.4f; df=cells-whole lists (%d) %.4f'%(d1,f(A,d1),d2,f(A,d2),d3,f(A,d3)))
    print('   with the rest of each list pooled (B): observed %.1f, df %d, naive p %.3f; sound mean %.1f, 95th %.1f; share of sound past chi-square 95th %.4f; observed at the %.0fth pct'%(oB,dB,chi2.sf(oB,dB),Bv.mean(),np.quantile(Bv,.95),f(Bv,dB),100*(Bv<oB).mean()))
    if name.startswith('16,000') or name.startswith('4,000'):
        qa=np.quantile(A,.95); qb=np.quantile(Bv,.95)
        for how,txt in (('m02','every boundary .02 low (my mutation m02)'),('m05','the draw scaled by .9 (m05)')):
            A2,B2,_=run(st,4000,how)
            print('   power, %s: flagged by A at the true 95th pct %.3f, by A with df=cells-lists %.3f, by B %.3f'%(txt,(A2>qa).mean(),(A2>chi2.ppf(.95,d2)).mean(),(B2>qb).mean()))
