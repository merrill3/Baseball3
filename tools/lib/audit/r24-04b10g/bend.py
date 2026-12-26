# MLB (and ours): misses by the swing's own speed at the same direction, type, place and strikes: the shape of effort's price.   bend.py [REC ..]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from both import *; F=lambda a,f='%+.1f':' '.join(f%v for v in a)
for n,D in [('MLB',mlb())]+[(os.path.basename(a),ours(a)) for a in sys.argv[1:]]:
    c=cells(D).values; N=np.bincount(c); ok=N[c]>=20; r=100*(D.miss.values-(np.bincount(c,D.miss.values)/np.maximum(N,1))[c]); i=grp(D); b=dirb(D); s=np.clip(np.digitize(D.dv.values,DVB)-1,0,9); e=(np.bincount(c,D.miss.values)/np.maximum(N,1))[c]; w=e*(1-e)
    for j in (0,1):
        for l,q in (('all',b>=0),('to -10',b<=3),('-10 to 10',(b==4)|(b==5)),('10 on',b>=6)): m=ok&(i==j)&q; print(n.ljust(12),('fast','slow')[j],l.ljust(10),'points',F([r[m&(s==k)].mean() for k in range(10)]),'| log-odds',F([r[m&(s==k)].sum()/100/w[m&(s==k)].sum() for k in range(10)],'%+.2f'),'| mean direction',F([D.ad.values[(i==j)&(s==k)].mean() for k in range(10)],'%.0f') if l=='all' else '')
