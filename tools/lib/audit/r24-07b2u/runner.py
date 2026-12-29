# 7b2u: who tries. Runners', clubs', pitchers' tries beyond states and speed: the spread, chance alone, what lasts; fates of a go; throws over.   python3 -I -W ignore runner.py > out/runner.txt
import pickle,numpy as np,pandas as pd
M=pickle.load(open('/root/w/M.pkl','rb')); O=pickle.load(open('/root/w/O.pkl','rb')); rng=np.random.default_rng(658)
def X(d,v,speed,full=True):
    S=np.digitize(d.lead,[-3.5,-1.5,-.5,.5,1.5,3.5]); late=(d.inn>=7).values; c=[np.ones(len(d)),d.outs==1,d.outs==2,d.occ==5,d.occ==3,d.left==1,(d.left==1)&(d.outs==2)]
    for s in range(7):
        if s!=3: c.append(S==s)
        c.append((S==s)&late)
    if speed:
        z=(v-27.5).values; h=lambda k:np.maximum(z-k,0); c+=[z,h(-1),h(0),h(1),z*(d.outs==2),z*(S<=1),z*late]
    return np.column_stack([np.asarray(x,float) for x in c])
def fit(A,y,it=12):
    b=np.zeros(A.shape[1]); b[0]=np.log(y.mean()/(1-y.mean()))
    for _ in range(it): p=1/(1+np.exp(-A@b)); w=p*(1-p); b=b+np.linalg.solve((A*w[:,None]).T@A+1e-3*np.eye(len(b)),A.T@(y-p)-1e-3*b)
    return b
sg=lambda x:1/(1+np.exp(-x)); GX,GW=np.polynomial.hermite_e.hermegauss(21); GW=GW/GW.sum()
def ml(eta,y,g):  # sd of a normal habit in log odds by group, the mean free (a fit)
    u,ix=np.unique(g,return_inverse=True); best=None
    for s in np.arange(0,1.6,.05):
        for m in (-s*s/2,-s*s/3,-s*s/4) if s else (0,):
            L=np.stack([np.bincount(ix,np.where(y==1,np.log(sg(eta+m+s*x)),np.log(1-sg(eta+m+s*x)))) for x in GX]); q=L.max(0); l=(q+np.log((np.exp(L-q)*GW[:,None]).sum(0))).sum()
            if best is None or l>best[0]: best=(l,s,m)
    return best
def mom(d,key,e):  # over a group: tries seen, expected, its own noise
    return d.assign(E=d[e],V=d[e]*(1-d[e])).groupby(key).agg(n=('tr','size'),O=('tr','sum'),E=('E','sum'),V=('V','sum')).reset_index()
def var(g): return ((g.O-g.E)**2-g.V).sum()/(g.E**2).sum()
def pairs(g,k): a=g.assign(y=g.y+1); return a.merge(g,on=[k,'y'],suffixes=('1','2'))
def cov(j): return ((j.O1-j.E1)*(j.O2-j.E2)).sum()/(j.E1*j.E2).sum()
def boot(f,g,k,n=200):
    ids=g[k].unique(); by=dict(list(g.groupby(k))); r=[]
    for _ in range(n):
        s=rng.choice(ids,len(ids)); w=pd.Series(s).value_counts(); r.append(f(g.loc[g.index.repeat(g[k].map(w).fillna(0).astype(int))]))
    return np.nanstd(r)
pc=lambda x:' '.join('%5.1f'%q for q in np.percentile(x,[10,50,90]))
B={}
for base,nm,least in ((1,'SECOND',60),(2,'THIRD',40)):
    print('\n==== TRIES OF %s: runner-seasons of %d chances or more'%(nm,least))
    for n,D in (('MLB',M),('ours',O)):
        d=D['C'][(D['C'].base==base)&D['C'].v.notna()].reset_index(drop=True); y=d.tr.values.astype(float); A0=X(d,d.v,0); A1=X(d,d.v,1); b0,b1=fit(A0,y),fit(A1,y); d['e0']=sg(A0@b0); d['e1']=sg(A1@b1); B[n,base]=(b1,d)
        d['rs']=d.who.astype(str)+'/'+d.y.astype(str); d['cs']=d.club.astype(str)+'/'+d.y.astype(str)
        for k,l,cut in (('rs','runners',least),('cs','clubs',0)):
            g0=mom(d,k,'e0'); g1=mom(d,k,'e1'); K=(g0.n>=cut).values; r=100*g0.O/g0.n; z=d[d[k].isin(g0[k][K])]; dr=[[],[]]
            for i,e in enumerate(('e0','e1')):
                for _ in range(60): q=z.assign(t=rng.random(len(z))<z[e]).groupby(k).t.mean(); dr[i].append(np.percentile(100*q,[10,50,90]))
            print('  %-4s %-8s [%4d] of 100: seen %s | chance alone, states only %s | states and speed %s | share of its size squared, sd: beyond states %.2f, beyond speed too %.2f'%(n,l,K.sum(),pc(r[K]),*[' '.join('%5.1f'%x for x in np.mean(q,0)) for q in dr],max(var(g0),0)**.5,max(var(g1),0)**.5))
        l,s,m=ml(np.log(d.e1/(1-d.e1)).values,y,d.rs.values); l0,s0,_=ml(np.log(d.e0/(1-d.e0)).values,y,d.rs.values); sp=np.log(d.e1/(1-d.e1))-np.log(d.e0/(1-d.e0)); print('  %-4s a habit by runner-season as a normal in log odds (a fit): beyond states %.2f, beyond speed %.2f; the part speed gives, sd over chances %.2f'%(n,s0,s,sp.std()))
        # own against club: teammates' shared part
        g=mom(d,['rs','cs'],'e1'); r=g.O-g.E; a=pd.DataFrame(dict(c=g.cs,r=r,E=g.E,r2=r*r,E2=g.E**2)).groupby('c').sum(); shared=((a.r**2-a.r2).sum())/((a.E**2-a.E2).sum()); print('  %-4s of a runner-season\'s lean beyond speed (%.2f squared): shared by the club %.3f, his own %.3f'%(n,var(g),shared,var(g)-shared))
        if n=='MLB':
            for e,t in (('e0','beyond states'),('e1','beyond states and speed')):
                for k in ('who','club'):
                    g=mom(d,[k,'y'],e); j=pairs(g,k); f=lambda q:cov(pairs(q,k)); c=cov(j); v=var(g); big=j[(j.n1>=least)&(j.n2>=least)]; print('  a year on, %-4s %-24s: shared %.3f of %.3f, so %.2f lasts (error %.2f); plain tie r %.2f [%d pairs]; by pair of years %s'%(k,t,c,v,c/v,boot(lambda q:cov(pairs(q.drop_duplicates([k,'y']) if 0 else q,k)),g,k,40)/v if k=='x' else np.std([cov(j[j[k].isin(set(rng.choice(j[k].unique(),j[k].nunique()//2,replace=False)))]) for _ in range(200)])/v,np.corrcoef(big.O1/big.E1,big.O2/big.E2)[0,1],len(big),' '.join('%.2f'%(cov(j[j.y==q])/v) for q in (2025,2026))))
            # last year's lean, this year's outs (no sorting on the outcome read)
            g=mom(d,['who','y'],'e1'); g=g[g.n>=least]; g['lean']=(g.O+2)/(g.E+2); T=D['T']; T=T[(T.base==base)&T.code.isin(['SB','CS','POCS'])&T.v.notna()].copy(); t=T.assign(y0=T.y-1).merge(g[['who','y','lean']].rename(columns={'y':'y0'}),on=['who','y0']); q=pd.qcut(t.lean,3,labels=False); z=np.polyfit(T.v,T.out,2); t['x']=t.out-np.polyval(z,t.v)
            print('  out of 100 tries this year by last year\'s lean (thirds, low to high; less what his speed gives):',' | '.join('%.1f (%.1f), %+.1f'%(100*t.out[q==i].mean(),100*(t.out[q==i].mean()*(1-t.out[q==i].mean())/(q==i).sum())**.5,100*t.x[q==i].mean()) for i in range(3)))
            T['e']=np.polyval(z,T.v); g=T.groupby(['who','y']).agg(O=('out','sum'),E=('e','sum'),V=('e',lambda x:(x*(1-x)).sum())).reset_index(); j=pairs(g,'who'); print('  put out beyond his speed, runners: sd of his size %.2f, shared with the next year %.3f of %.3f'%(max(var(g),0)**.5,cov(j),var(g)))
        # the other side
        for k in ('p','opp'):
            if k in d: g=mom(d,[k,'y'],'e1'); j=pairs(g,k); print('  %-4s against %-7s: sd of its size %.2f; shared with the next year %.3f of %.3f'%(n,{'p':'pitcher','opp':'club'}[k],max(var(g),0)**.5,cov(j) if n=='MLB' else np.nan,var(g)))
# what our chances would give at MLB's rates (the fit), cell by cell
print('\n==== OUR CHANCES AT MLB\'S RATES (a fit), a season; ours less that; largest cells')
for base in (1,2):
    b,dm=B['MLB',base]; d=B['ours',base][1].copy(); d['m']=sg(X(d,d.v,1)@b); print(' base',base,'chances a season: ours %.0f, MLB %.0f; tried: ours %.0f, ours at MLB rates %.0f, MLB %.0f'%(len(d)/4,len(dm)/3,d.tr.sum()/4,d.m.sum()/4,dm.tr.sum()/3))
    L=np.select([d.lead<=-4,d.lead<=-2,d.lead==-1,d.lead==0,d.lead==1,d.lead<=3],['a -4','b -3,-2','c -1','d 0','e +1','f +2,+3'],'g +4'); d['score']=L; d['fifth']=np.digitize(d.v,np.quantile(dm.v,[.2,.4,.6,.8]))+1; d['late']=np.where(d.inn>=7,'7 on','1-6'); d['hand']=np.where(d.left==1,'left','right')
    for k in (['outs'],['occ'],['score'],['late'],['hand'],['fifth'],['score','late'],['outs','fifth']):
        g=d.groupby(k).agg(n=('tr','size'),o=('tr','sum'),m=('m','sum')); e=(g.o-g.m)/4; s=np.sqrt(g.o)/4; print('  %-14s'%'x'.join(k),' '.join('%s %+.0f (%.0f)'%('/'.join(map(str,i if isinstance(i,tuple) else (i,))),a,c) for i,a,c in zip(g.index,e,s)),'| up %.0f, down %.0f'%(e[e>0].sum(),e[e<0].sum()))
# fates of a go from first
print('\n==== A GO FROM FIRST, first alone: how it ends, of 100 goes; goes of 1,000 pitches')
for n,D,Y in (('MLB',M,3),('ours',O,4)):
    p=D['P']; p=p[p.occ==1]; g=(p.go.values&1)>0
    for l,w in (('all',p.outs>=0),('full, under two',(p.b==3)&(p.s==2)&(p.outs<2)),('full, two out',(p.b==3)&(p.s==2)&(p.outs==2)),('other counts, under two',~((p.b==3)&(p.s==2))&(p.outs<2)),('other counts, two out',~((p.b==3)&(p.s==2))&(p.outs==2))):
        q=p[g&w]; f=q.fate.replace('-','no try written').value_counts(normalize=True); print('  %-4s %-24s pitches %6d a season, goes %5.1f of 1,000 (%5.0f a season) | %s'%(n,l,w.sum()/Y,1000*len(q)/max(w.sum(),1),len(q)/Y,', '.join('%s %.1f'%(a,100*b) for a,b in f.items())))
print('\n==== THE DEFENSE (MLB)'); p=M['P']; p=p[p.occ==1]; t=M['T']; t=t[(t.base==1)&(t.occ==1)&t.code.isin(['SB','CS'])&(t.onpitch==1)]
for k in (0,1,2,3): print('  throws over so far %s: pitches %d, tries of 1,000 %.1f, out of 100 %.1f [%d]'%(k if k<3 else '3+',(p.over.clip(upper=3)==k).sum(),1000*(t.over.clip(upper=3)==k).sum()/max(1,(p.over.clip(upper=3)==k).sum()),100*t.out[t.over.clip(upper=3)==k].mean(),(t.over.clip(upper=3)==k).sum()))
a=M['T']; q=a[a.code=='PO']; print('  picked off, a season, out: first %.0f second %.0f third %.0f; the same with the throw away: %.0f'%(*[((q.base==k)&(q.out==1)).sum()/3 for k in (1,2,3)],(q.out==0).sum()/3)); s=a[a.code.isin(['SB','CS','POCS'])]; print('  behind a try, a season: safe, then put out going on %.0f; another man put out %.0f; nobody tries to stop him %.0f'%(s.more.sum()/3,(s.behind>0).sum()/3,(a.code=='DI').sum()/3)); i=a[(a.code=='DI')]; print('  that by score: ',(i.lead.clip(-5,5).value_counts().sort_index()/3).round(0).to_dict(),'innings 9 on %.2f'%(i.inn>=9).mean())
