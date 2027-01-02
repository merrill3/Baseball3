# 7b2g4e (749) part 2: fouls by band.   python3 -I -B -W ignore part2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib749 import *
d,o,_=load(); f=fouls(); f=f[~f.high&f.dep.notna()].copy(); m=mlb(); m=m[~m.high&m.dep.notna()&m.p.notna()].copy(); m['fair'],f['fair']=True,False; U=pd.concat([m,f],ignore_index=True); U['b']=np.digitize(U.dep,CUT); U['side']=np.digitize(U.ins,SC)
def line(q,v,mlb_): # mean by band, error: batters drawn (MLB) or seasons, years
    r=[]; rng=np.random.default_rng(749); g=q.assign(v=v)
    Y=np.array([[x.v[x.b==j].mean() for j in range(6)] for _,x in g.groupby('y')]); M=g.groupby('b').v.mean().reindex(range(6)).values
    if mlb_: t=g.groupby(['who','b']).v.agg(['sum','size']).unstack(fill_value=0); a,n=t['sum'].reindex(columns=range(6),fill_value=0).values,t['size'].reindex(columns=range(6),fill_value=0).values; w=rng.multinomial(len(a),np.ones(len(a))/len(a),300); e=((w@a)/(w@n)).std(0)
    else: e=Y.std(0,ddof=1)/2
    return ' '.join('%5.1f (%.1f)'%x for x in zip(M,e)),' ; '.join(T(y,'%.1f') for y in Y),q.b.value_counts().reindex(range(6)).min()
for s,n in ((None,'ALL'),(2,'inside'),(1,'middle'),(0,'outside')):
    print('\n== %s'%n); w=lambda q:q if s is None else q[q.side==s]
    for t,q,ml in (('MLB, tracked',d,1),('MLB, and fouls with no speed',U,1),('ours',o,0)): q=w(q); a=line(q,100.*(~q.fair),ml); print('  foul of 100   %-29s'%t,a[0],'| years',a[1],'| thinnest',a[2])
    for t,q,ml in (('MLB',d,1),('ours',o,0)):
        for fo,nm in ((0,'hard, fouls'),(1,'hard, fair')): x=w(q); x=x[x.fair==bool(fo)]; a=line(x,x.h,ml); print('  %-13s %-29s'%(nm,t),a[0],'| years',a[1],'| thinnest',a[2])
    x=w(o); x=x[~x.fair]; print('  hard, fouls   %-29s'%'ours, as written',line(x,100.*(x.evw>=95),0)[0])
    for t,q in (('MLB',d),('ours',o)): q=w(q); print('  of the touched %-5s by band'%t,T([100*(q.b==j).mean() for j in range(6)]),'| all bands foul %.1f hard %.1f, hard fouls %.1f, hard fair %.1f'%(100*(~q.fair).mean(),q.h.mean(),q.h[~q.fair].mean(),q.h[q.fair].mean()))
