# 7b2g3 part 1b and 2a: missed, foul, fair of 100 swings along each reading, the whole shape (MLB's own 5 10 25 50 75 90 95 as edges), ours less MLB's, each year alone; controls first.   python3 -W ignore rule.py
from sw3 import *; M=mlbs(); X=our(); Mall=mlbs(bat=False)
RD=[('kind','t',None),('bat speed','bat',1),('speed over own','dv',1),('direction','ad',1),('climb','aa',1),('depth met','front',1),('speed','v',1),('gap','gap',1),('side','ins',1),('height','z',1),('rise in','vz',1),('run in','tow',1),('strikes','strikes',None),('balls','balls',None)]
ED={c:M[c].quantile(Q7).values for n,c,e in RD if e}
def cell(d,c): return np.digitize(d[c],ED[c]) if c in ED else d[c].values.astype(int)
def tab(d,c,w=None,n=None): g=cell(d,c); n=n or (8 if c in ED or c=='t' else 3 if c=='strikes' else 4); w=np.ones(len(d)) if w is None else w; N=np.bincount(g,weights=w,minlength=n); return np.array([100*np.bincount(g,weights=w*(d.c.values==k),minlength=n)/np.maximum(N,1) for k in range(3)]),N/N.sum()
def worst(a,b,s): return np.sqrt(((a-b)**2*s).sum(1))   # the usual miss of a cell, weighted by MLB's swings
if __name__=='__main__':
    print('swings: MLB',len(M),M.groupby('yr').size().to_dict(),'ours',len(X)); h=X.yr<106; print('\nCONTROLS (usual difference of a cell: missed foul fair)')
    r=np.random.default_rng(1); Y=X.copy(); hi=(Y.z>2.9).values&(Y.c.values>0)&(Y.t.values<2); fl=hi&(r.random(len(Y))<.10); Y.loc[fl,'c']=0; true_=Y
    for n,c,_ in RD:
        a,s=tab(X[h],c); b,_1=tab(X[~h],c); e,_2=tab(Y,c); f,s2=tab(X,c); X2=our.__defaults__ and None
        print('  %-15s zero, two halves of ours %s | a tenth of touched high fastballs made misses, read %s'%(n,T(worst(a,b,s),'%.2f'),T((e-f)[0],'%+.1f')))
    a=X[X.z>2.9]; print('   put in, by hand: all swings %+.2f; high fastballs %+.2f of 100'%(100*fl.mean(),100*fl[((X.z>2.9)&(X.t<2)).values].mean()))
    print('\nthe camera: same swings with and without its error, the change of the missed row'); X0=our(err=0.)
    for n,c in (('bat speed','bat'),('speed over own','dv'),('direction','ad'),('climb','aa'),('depth met','front')): print('  %-15s with %s | without %s'%(n,T(tab(X,c)[0][0],'%.0f'),T(tab(X0,c)[0][0],'%.0f')))
    print('\nOURS LESS MLB (edges: MLB\'s 5 10 25 50 75 90 95)')
    for n,c,_ in RD:
        t,sx=tab(X,c); print('\n %s %s share of swings ours %s'%(n,'' if c not in ED else 'edges '+T(ED[c],'%.1f'),T(100*sx,'%.0f')))
        for y in ((2024,),(2025,),(2026,)): m,s=tab(M[M.yr.isin(y)],c); print('   %d missed MLB %s less %s | foul less %s | fair less %s | usual %s'%(y[0],T(m[0],'%.0f'),T((t-m)[0],'%+.1f'),T((t-m)[1],'%+.1f'),T((t-m)[2],'%+.1f'),T(worst(t,m,s),'%.1f')))
        if n not in ('bat speed','speed over own','direction','climb','depth met'): ma,_a=tab(Mall[Mall.yr<2026],c); print('   2024-25, all of MLB\'s swings: missed less %s'%T((t-ma)[0],'%+.1f'))
