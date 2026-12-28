# 7b2r4c (570b): is home a slow throw or a ceiling? ex70.py's fit with, at each base: nogo (the share of runners who never go, whatever the seconds: 561's "never", then one number) and noplay (the share of throws that never become a play: he is safe however late he is; 561 had 0). share: a share p of throws home cost X s more, the rest nothing. The runner doesn't know which throw he'll get.   python3 -W ignore ceil70.py
import ex70; from ex70 import *
lg=lambda p:np.log(p/(1-p)); sg=lambda v:1/(1+np.exp(-v)); MZ=MG[:,None]
def cv(S,e,ask,nogo,noplay,p=0.,X=0.,w=.07):
    M=MZ+S*Z[None]; g=(1-nogo)*F((M-ask)/e); L=lambda m:1/(1+np.exp(np.clip(m/w,-60,60))); q=(1-noplay)*((1-p)*L(M)+(p*L(M+X) if p else 0)); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
# v: 0-7 as ex70's | 8 nogo home, 9 nogo third, 10 noplay home, 11 noplay third (logits), 12 p, 13 X | 14-19 asks
V0=np.r_[Z0[:8],-4.5,-4.5,-9,-9,-9,1.,Z0[9:]]
def cost(D,v,parts=False):
    S,E=np.exp(v[4:6]),np.exp(v[6:8]); s=[]
    if not((S>.03).all() and (S<1.5).all() and (E>.05).all() and (E<1.5).all()) or abs(v[:4]).max()>2.5 or not 0<=v[13]<4 or abs(v[8:13]).max()>12: return 1e9
    for i,(k,o,d,m0,r) in enumerate(D):
        hm=TO[k]==4; h=k[0]!='f'; d.k=np.clip(((np.clip(m0+(v[0] if hm else v[1])+v[2]*r+v[3]*h,-5.9,5.9)+6)/.01).astype(int),0,1200)
        c=cv(S[int(h)],E[int(hm)],v[14+i],sg(v[8 if hm else 9]),sg(v[10 if hm else 11]),sg(v[12]) if hm and v[12]>-8.9 else 0.,v[13]); s.append(c if parts else -d.ll(c))
    return s if parts else sum(s)
def fit2(a):
    n,ys,free,hold=a; D=load(ys); best=None; al=set(range(8))|set(range(14,20))|{8,9}|set(free); 
    for st in ((-1.4,-1.8,.25),(-3.,-3.,.43),(.3,-1.,.0)):
        v=V0.copy()
        for i,q in ((10,st[0]),(11,st[1]),(12,st[0])):
            if i in free: v[i]=q
        v[0]=st[2] if (10 in free or 12 in free) else v[0]
        for i,q in hold.items(): v[i]=q
        fr=[i for i in sorted(al) if i not in hold]
        def f(q):
            z=v.copy(); z[fr]=q; return cost(D,z)
        q=v[fr]
        for s in (.15,.1,.06): q,l=nm(f,q,450,s,.04)
        z=v.copy(); z[fr]=q
        if best is None or l<best[1]: best=(z,l)
        if not free: break
    return n,best[0],-best[1]
txt=lambda z,l,b:'home %+.2f third %+.2f turn %.2f hits %+.2f | never go: home %.1f third %.1f of 100 | no play: home %.0f third %.0f of 100 | share %.0f costs %.2f s | err home %.2f | asks fly home %+.2f %+.2f, hit home %+.2f | %+.1f points'%(z[0],z[1],z[2],z[3],100*sg(z[8]),100*sg(z[9]),100*sg(z[10]),100*sg(z[11]),100*sg(z[12]),z[13],np.exp(z[7]),z[14],z[15],z[18],l-b)
if __name__=='__main__':
    J=[]
    for y,ys in Y: J+=[(y+' as 570 (no play 0)',ys,(),{}),(y+' no play free, both bases',ys,(10,11),{}),(y+' no play free, home as third (one clock +0 over third is not forced): home held 0',ys,(10,11),{0:0.}),(y+' home +.10 held',ys,(10,11),{0:.10}),(y+' a share p costs X, home shift 0',ys,(12,13),{0:0.}),(y+' a share p costs X, home shift .10',ys,(12,13),{0:.10})]
    prof=[(y,ys,(10,),{0:h}) for y,ys in Y for h in (.0,.1,.2,.3,.4,.5)]
    with Pool(4) as p: R=p.map(fit2,J,1); Q=p.map(fit2,prof,1)
    B={y:[r[2] for r in R if r[0].startswith(y+' as')][0] for y,_ in Y}
    for n,z,l in R: print(n,'|',txt(z,l,B[n.split()[0]]))
    for y,_ in Y: print('\n%s, home held: its no-play share, points over 570: '%y+' | '.join('%+.1f: %.0f of 100, %+.1f'%(z[0],100*sg(z[10]),l-B[y]) for n,z,l in Q if n==y))
    pd.to_pickle((R,Q),'/root/w9/ceil70.pkl')
