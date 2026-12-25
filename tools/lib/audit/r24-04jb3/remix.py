# Is it which grounders we hit? Our double plays for 100 chances if each kind of grounder came as often as MLB's.   SCR=.. python3 remix.py ARM:901,902 ..
from dp import *
C=lambda d:d[(d.la<10)&((d.on&1)>0)&(d.outs<2)]; m=C(mlb()[0]); E={'ev':[-1,70,80,90,97,104,130],'la':[-91,-25,-12,-4,3,10],'spray':[-46,-27,-9,9,27,46],'L':[-1,0,1],'on':[0,1,3,5,7],'outs':[-1,0,1]}
key=lambda d,c:sum((pd.cut(d[k],E[k],labels=False)*50**i for i,k in enumerate(c)))
for a in sys.argv[1:]:
    u=C(ours(a)[0]); D=lambda x:100*(x.k=='DP').mean(); print(a,'MLB %.1f ours %.1f'%(D(m),D(u)))
    for c in(['ev'],['la'],['spray'],['L'],['on','outs'],['ev','la'],['spray','L'],['ev','la','spray'],['ev','la','spray','L']):
        p,q=key(m,c),key(u,c); w=p.value_counts(normalize=True); y=(u.k=='DP').groupby(q).agg(['mean','size']); x=y.join(w.rename('w'),how='inner'); x=x[x['size']>=20]; z=(m.k=='DP').groupby(p).mean()
        print('  %-20s ours on MLB\'s mix %.1f | MLB\'s fielders on our mix %.1f | covered %.3f'%(' '.join(c),100*(x['mean']*x.w).sum()/x.w.sum(),100*(q.value_counts(normalize=True)*z).sum()/q.value_counts(normalize=True)[lambda s:s.index.isin(z.index)].sum(),x.w.sum()))
