# 7b2g1b part 1.5: is a hitter's own place in front WHEN he swings or WHERE he stands? A hitter who swings early meets every pitch farther out, so he should miss slow pitches more and fastballs less; one who only stands otherwise should not.   python3 -W ignore habit.py [2026]
from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=mlb(Y); d=d[d.ins.notna()&d.z.notna()].reset_index(drop=True); d['m']=(d.c==0)*100.
q=(d.c>0).values; X=lambda D:steps(D.gap.values,GB)+[D.ins.values,D.z.values,D.same.values*1.]+[(D.k==k)*1. for k in range(1,6)]
E=d[q].copy(); E['e']=fit(E.front.values.astype(float),X(E))[1]; d['mr']=fit(d.m.values,X(d)+[d.z.values**2,d.ins.values**2,(d.strikes==2)*1.])[1]
d['id']=d.batter.astype('i8')*2+d.R; E['id']=E.batter.astype('i8')*2+E.R; rng=np.random.default_rng(2); E['h']=rng.integers(0,2,len(E)); p=E.groupby(['id','h']).e.agg(['mean','size']).unstack()
f=d[d.g<=2].groupby('id').mr.agg(['mean','size']); s=d[d.g>=4].groupby('id').mr.agg(['mean','size']); j=pd.DataFrame({'a':p['mean'][0],'b':p['mean'][1],'n':p['size'].min(axis=1),'f':f['mean'],'s':s['mean'],'nf':f['size'],'ns':s['size']}).dropna(); j=j[(j.n>=80)&(j.nf>=150)&(j.ns>=100)]
V=np.cov(j.a,j.b)[0,1]; o=[]
for l,y in (('fastballs',j.f),('slow',j.s),('slow less fast',j.s-j.f)):
    c=(np.cov(j.a,y)[0,1]+np.cov(j.b,y)[0,1])/2; b=c/V; e=y-b*(j.a+j.b)/2; o.append('%s %+.2f (error %.2f)'%(l,b,e.std()/np.sqrt(len(j)*V)))
print(Y,'hitters',len(j),'true spread of place %.2f in | points of misses an inch his own place is farther out:'%np.sqrt(V),', '.join(o))
# what an inch of timing would do inside a hitter: shift every swing by 1 in on MLB's own miss curves by gap
P=np.arange(0,72,3); 
for l,g in (('fastballs',[0,1,2]),('slow',[4,5,6,7,8])):
    D=d[d.g.isin(g)]; b=np.digitize(D.front,P); r=D.groupby(b).m.agg(['mean','size']); r=r[(r['size']>=100)&(r.index>0)]; x=[P[i-1]+1.5 for i in r.index]; print('   told if it were all timing (every swing an inch farther out on the curve of misses by place), %s: %+.2f'%(l,np.mean(np.interp(D.front+1,x,r['mean'])-np.interp(D.front,x,r['mean']))))
