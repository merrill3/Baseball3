# Where do MLB's hitters who miss little gain it: their timing, or what a mistimed swing costs them? Thirds of hitters by misses on the other half of the games; same places; and ours by Contact is read in reads.py.   whocontact.py
import sys; from swings import *
D=pd.read_pickle('/root/w/mlbsw.pkl'); D['h']=(D.game%2).astype(int); K=D.t*3+D.s; D['e']=D.miss-(D.miss.groupby(D.c).transform('mean')); r=D.groupby(['bat','h']).e.agg(['mean','size']); r=r[r['size']>=300]['mean']; r.index=pd.MultiIndex.from_tuples([(int(a),int(b)) for a,b in r.index]); v=r.reindex(pd.MultiIndex.from_arrays([D.bat.astype(int),1-D.h])).values; q=np.nanquantile(v,[0,1/3,2/3,1]); e=[-91,-30,-20,-10,0,10,20,30,91]
for g in range(3):
    m0=(D.g==g).values&np.isfinite(v); ref=np.bincount(D.c.values[m0],minlength=400).astype(float); P=[]
    for l,u in zip(q,q[1:]):
        d=D[m0&(v>=l)&(v<=u)]; n=np.bincount(d.c.values,minlength=400); w=np.where(n>=5,ref/np.maximum(n,1),0)[d.c.values]; b=np.clip(np.digitize(d.ad.values,e)-1,0,7); H=np.bincount(b,w,8); R=np.bincount(b,w*d.miss.values,8)/np.maximum(H,1); mu=np.average(d.ad,weights=w); P.append((H/H.sum(),R)); print(GN[g],'missed %.1f | direction %.1f sd %.1f | missed by direction'%(100*np.average(d.miss,weights=w),mu,np.average((d.ad-mu)**2,weights=w)**.5),' '.join('%.0f'%(100*x) for x in R))
    (a,A),(c,C)=P[0],P[2]; print('   best to worst third: %.1f points, of them the timing\'s spread %.1f, the misses at the same direction %.1f'%(100*((c*C).sum()-(a*A).sum()),100*(((c-a)*(A+C)/2).sum()),100*((a+c)/2*(C-A)).sum()))
