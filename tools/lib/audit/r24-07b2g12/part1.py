# 7b2g12 (755) part 1: the spread of bat speed over the hitter's own mean at a held pitch.   python3 -I -B -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
P=[10,25,50,75,90]; PN='SD | 10 25 50 75 90 | 90 less 10'
def cells(q,touched): # cell number, kind, depth step
    return cell84(q) if touched else (pd.Series(vcl(q)*1e6+gx(q)).values)
def spread(q,w,touched,sub=None): # one mix w (Series by cell): SD inside cells and percentiles of d less the cell's mean
    c=cells(q,touched); i=np.isin(c,w.index.values); i&=True if sub is None else sub(q); d=q.d.values[i]; c=c[i]; f,u=pd.factorize(c); n=np.bincount(f); k=w.reindex(u).fillna(0).values; r=d-(np.bincount(f,d)/n)[f]; v=np.bincount(f,r*r)/np.maximum(n-1,1); z=(k/n)[f]; z=np.where(n[f]>1,z,0); a=wq(r,z,P); return np.array([np.sqrt((v*k)[n>1].sum()/k[n>1].sum())]+a+[a[4]-a[0]])
def mix(a,b,touched,least):
    a,b=(pd.Series(cells(q,touched)).value_counts() for q in (a,b)); i=a.index[(a>=least)].intersection(b.index[b>=least]); print('  cells %d, hold of MLB %.1f and ours %.1f of 100'%(len(i),100*a[i].sum()/a.sum(),100*b[i].sum()/b.sum())); return (a[i]/a[i].sum()+b[i]/b[i].sum())/2
def fill(m,seed=5): # MLB's untracked swings given the whole read (bat speed, depth) of a random tracked swing: result, kind, strikes, exit speed in fives; for misses speed class and height too
    g=np.random.default_rng(seed); m=m.copy(); k=(m.res*1e5+m.kind*1e4+(m.st>=2)*1e3+np.where(m.res==0,0,np.nan_to_num(np.clip(np.round(m.ev/5),8,24),nan=40))).values; b=m.groupby('unit').bs.transform('mean'); dv=(m.bs-b).values.copy(); dp=m.dep.values.copy(); no=m.bs.isna().values&b.notna().values
    for c in np.unique(k[no]):
        t=np.flatnonzero((k==c)&~m.bs.isna().values&((m.res.values==0)|m.dep.notna().values)); u=np.flatnonzero((k==c)&no)
        if len(t): j=g.choice(t,len(u)); dv[u]=dv[j]; dp[u]=np.where(np.isnan(dp[u]),dp[j],dp[u])
    m['bs']=b+dv; m['dep']=dp; return m
if __name__=='__main__':
    m,o=theirs(),mine(); S={'MLB (a) untracked out':own(m),'MLB (b) untracked filled':own(fill(m)),'MLB no floor':own(m,0),'MLB own mean by season':own(m.assign(unit=m.unit*10+m.y-2024)),'ours as recorded':own(o),'ours, tracker 1.0':own(o,noise=1.),'ours, tracker 1.5':own(o,noise=1.5),'ours no floor':own(o,0)}
    for touched,least in ((True,100),(False,30)):
        T={n:(q[(q.res>0)&q.dep.notna()].reset_index(drop=True) if touched else q) for n,q in S.items()}; A=T['MLB (a) untracked out']; U=T['ours as recorded']; print('\n=== %s:'%('TOUCHED BALLS, inside kind x depth step x strikes' if touched else 'ALL SWINGS, inside kind x speed class x 3-inch place'),PN); w=mix(A,U,touched,least)
        for n,q in T.items(): line(n,spread(q,w,touched),'%6.2f')
        R=lambda nm,f=None,q=None:[spread(T[x] if q is None else q,w,touched,f)[0] for x in nm]; N=['MLB (a) untracked out','ours as recorded','ours, tracker 1.0','ours, tracker 1.5']
        print('  by season SD | 90 less 10: MLB',*('%d %.2f %.2f;'%(y,*spread(A[A.y==y].reset_index(drop=True),w,touched)[[0,6]]) for y in (2024,2025,2026)),'ours',*('%.2f %.2f;'%tuple(spread(U[U.y==y].reset_index(drop=True),w,touched)[[0,6]]) for y in SEEDS))
        def tab(t,G):
            print('  %s: SD of MLB, ours, ours +1.0, ours +1.5 | ours +1.0 and +1.5 wider than MLB, of 100 | MLB a season | 90 less 10: MLB, ours +1.0, ours +1.5'%t)
            for n,f in G: r=[spread(T[x],w,touched,f) for x in N]; s=[spread(A[A.y==y].reset_index(drop=True),w,touched,f)[0] for y in (2024,2025,2026)]; print('   %-14s'%n,'%.2f %.2f %.2f %.2f'%tuple(v[0] for v in r),'| %+5.1f %+5.1f'%tuple(100*(v[0]/r[0][0]-1) for v in r[2:]),'|','%.2f %.2f %.2f'%tuple(s),'|','%.1f %.1f %.1f'%(r[0][6],r[2][6],r[3][6]))
        tab('by kind',[('all',None)]+[(KN[k],lambda q,k=k:(q.kind==k).values) for k in range(3)])
        if touched:
            DN=['under 12']+['%d to %d'%(a,a+3) for a in range(12,48,3)]+['48 up']; tab('by depth',[(DN[j],lambda q,j=j:dst(q)==j) for j in range(14) if (w.index.values//2%14==j).any()]); tab('by strikes',[('under two',lambda q:(q.st<2).values),('two',lambda q:(q.st>=2).values)])
        else: tab('by height',[(n,lambda q,a=a,b=b:((q.z>=a)&(q.z<b)).values) for n,a,b in (('under 1.75',-9,1.75),('1.75 to 2.5',1.75,2.5),('2.5 to 3.25',2.5,3.25),('3.25 up',3.25,99))])
