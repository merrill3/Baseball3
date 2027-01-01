# 7b2f55: chosen after part 1d's first fit. The even point with the margin's own blur in the model: read margin = true margin + noise; true margins normal; r = the share of the read spread that is true.
# out | read m = top x Phi((mu + r(m - mu) - h) / sqrt(s^2 + r(1-r) var m)); s (how much hands vary) given, top given.   python3 -I -W ignore latent.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from part1cd import *; from scipy.stats import norm
def lat(m,o,w,s=.2,top=.96):
    m,o,w=[np.asarray(v,float) for v in (m,o,w)]; mu=np.average(m,weights=w); V=np.average((m-mu)**2,weights=w)
    def L(p): r=1/(1+np.exp(-p[1])); q=np.clip(top*norm.cdf((mu+r*(m-mu)-p[0])/np.sqrt(s*s+r*(1-r)*V)),1e-6,1-1e-6); return -(w*(o*np.log(q)+(1-o)*np.log(1-q))).sum()/w.sum()
    x=min((minimize(L,[h0,0.],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-10)) for h0 in (.5,1.)),key=lambda r:r.fun).x; r=1/(1+np.exp(-x[1])); return np.array([x[0],r,np.sqrt(V*(1-r))])
def lev(d,B=12,**k):
    a=lat(d.m,~d.hit,d.w,**k); b=[]
    for _ in range(B): q=d.iloc[RG.integers(0,len(d),len(d))]; b.append(lat(q.m,~q.hit,q.w,**k))
    y=np.array([lat(d.m[d.y==t],~d.hit[d.y==t],d.w[d.y==t],**k) for t in np.unique(d.y)]); return a,np.maximum(np.std(b,0,ddof=1),y.std(0,ddof=1)/len(y)**.5)
if __name__=='__main__':
    p=Out('latent.txt'); S=pd.read_pickle(W+'s55.pkl')
    G=[(q,cn,c) for q in (4,5,6) for cn,c in [('all',lambda d:d.ev>0)]+[(n,(lambda a,b:lambda d:(d.ev>=a)&(d.ev<b))(a,b)) for n,a,b in EB]+[('front',lambda d:d.front),('side',lambda d:~d.front)]]
    def one(g):
        q,cn,c=G[g]; s='%-6s %-6s'%(NM[q],cn)
        for k,d in S.items():
            x=d[(d.man==q)&c(d)]
            if x.hit.sum()<60: s+=' | %s few'%k; continue
            a,e=lev(x); s+=' | %s h %.2f +-%.2f true share %.2f noise %.2f'%(k,a[0],e[0],a[1],a[2])
            if k=='MLB': s+=' [s .1/.3: %.2f %.2f; top .94/.98: %.2f %.2f; 5 mph less %.2f]'%(*[lat(x.m,~x.hit,x.w,**z)[0] for z in (dict(s=.1),dict(s=.3),dict(top=.94),dict(top=.98))],lat(x.m5,~x.hit,x.w)[0])
            if k=='k75': z=x.assign(m=x.m+np.random.default_rng(g).normal(0,.35,len(x))); t=x[x.sp.notna()]; s+=' [with .35 s of noise added: %.2f; hands spent, mean %.2f, 50th %.2f]'%(lat(z.m,~z.hit,z.w)[0],t.sp.mean(),t.sp.median())
        return s
    with Pool(4) as P: [p(r) for r in P.map(one,range(len(G)),chunksize=1)]
