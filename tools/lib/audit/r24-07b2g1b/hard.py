# 7b2g1b: the same gap from a harder thrower: place and misses by the speed of his fastballs, by gap; and hitters' true spread in misses.   python3 -W ignore hard.py [2026]
from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=mlb(Y); d=d[d.ins.notna()&d.z.notna()&d.v.notna()].reset_index(drop=True); d['f']=d.v+d.gap; d['m']=(d.c==0)*100.; fb=[80,91,92.5,94,95.5,97,105]; print('##',Y,'his fastballs average: under 91, 92.5, 94, 95.5, 97, up')
for l,gs in (('near',[0,1,2]),('4-9',[3,4]),('9-14',[5,6]),('14 up',[7,8])):
    D=d[d.g.isin(gs)]; X=steps(D.gap.values,[-9,-1.5,0,1.5,4,5,6.5,8,9,10,11.5,13,14,15.5,17,40])+[D.ins.values,D.z.values,D.z.values**2,D.ins.values**2,D.same.values*1.]+[(D.k==k)*1. for k in range(1,6)]
    for c,q in (('place, touched',D.c>0),('place, all',D.c>=0),('misses',D.c>=0)):
        q=q.values; y=(D.m if c=='misses' else D.front).values.astype(float)[q]; r=fit(y,[x[q] for x in X])[1]; b=np.digitize(D.f.values[q],fb)-1; u=D.f.values[q]; u=u-u.mean(); s=(u*r).sum()/(u*u).sum(); print('  %-6s %-15s'%(l,c),T([r[b==j].mean() if (b==j).sum()>300 else np.nan for j in range(6)],'%+5.1f'),'| a mph %+.2f'%s)
z=np.random.default_rng(1).integers(0,2,len(d)); d['id']=d.batter*2+d.R; d['h']=z
for l,q in (('fastballs',[0,1]),('slow',[3,4,5])): h=d[d.k.isin(q)].groupby(['id','h']).m.agg(['mean','size']).unstack(); h=h[(h['size']>=60).all(axis=1)]; w=h['size'].sum(axis=1); a,b=h['mean'][0],h['mean'][1]; am,bm=np.average(a,weights=w),np.average(b,weights=w); print('  MLB hitters, true spread of misses (by swings) on %s: %.1f points, hitters %d'%(l,np.sqrt(np.average((a-am)*(b-bm),weights=w)),len(h)))
