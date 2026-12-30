# 7b2u11 part 2.2: luck in a catcher-season's mean distance, the same code on both sides.   python3 -W ignore both673.py > out/both673.txt
from lib673 import *; from mlb673 import used; from concurrent.futures import ProcessPoolExecutor as Pool
NS=200
def bs(a):                  # catcher-seasons drawn whole, eight splits each
    k,s=a; rng=np.random.default_rng(s); ix=k.groupby('g').indices; ids=rng.choice(list(ix),len(ix)); q=k.iloc[np.concatenate([ix[i] for i in ids])].copy(); q['g']=np.repeat(np.arange(len(ids)),[len(ix[i]) for i in ids]); return np.mean([split(q,s*10+j) for j in range(8)],0)
if __name__=='__main__':
    M=used(mlbtries()); O=ourtries(); print('200 splits; errors: catcher-seasons drawn whole, 200\n%-22s| lasting share of a season\'s mean distance (pop, speed held) | the row, luck in | luck out (one half\'s distance for the other\'s) | half-seasons\' plain row | spread lasting, ft'%'side')
    for nm,k in (('MLB',M),('ours, eight seasons',O),('ours, judged four',O[O.y>678].assign(g=lambda q:pd.factorize(q.g)[0]))):
        k=k[['g','y','out','pop','d','sp']].reset_index(drop=True)
        with Pool(4) as p: B=np.array(list(p.map(bs,[(k,s) for s in range(200)],chunksize=5)))
        A=np.array([split(k,s) for s in range(NS)]); a=A.mean(0); e=1.4826*np.median(np.abs(B-np.median(B,0)),0); r=row(k); print('%-22s| %.2f (%.2f) | %.2f (%.2f) | %.2f (%.2f); redrawn 10 25 50 75 90: %s | %.2f (%.2f) | %.2f of %.2f'%(nm,a[1],e[1],r[0],r[1],a[4]and A[:,2].mean(),e[2],pcs(B[:,2]),a[3],e[3],max(a[4],0)**.5,((a[5]+a[4])/2)**.5))
        n=np.bincount(k.g); k2=k[n[k.g]>=15]; sd=(k2.d-k2.groupby('g').d.transform('mean')).std(); m=means(k,['d']); vv=np.average((m['d']-np.average(m['d'],weights=m['n']))**2,weights=m['n']); luck=sd**2*len(m['n'])/m['n'].sum(); print('  from the tries\' own spread: sd of one try %.2f ft, %.0f tries a catcher-season (10 25 50 75 90: %s); sd of means %.2f, luck alone gives %.2f: %.0f of 100 of the spread is lasting'%(sd,m['n'].mean(),pcs(m['n'],f='%.0f'),vv**.5,luck**.5,100*(1-luck/vv)))
        w=within(k); print('  between tries of the same catcher-season (all luck): a foot %.2f (%.2f)'%w)
