# 7b2a: left less right on grounders: held at the same bat direction, turn and speed; where it comes from; and is the plate's middle marked right?   python3 side7.py
from lib7 import *
m=mlb(); m=m[m.la.notna()&m.fair&(m.p.abs()<60)]; m['r']=np.where(m.R,-m.p,m.p); g=m[(m.la<10)&m.ad.notna()&m.aa.notna()].copy()
print('the lines, all fair balls: share past 42 44 45 46 47 degrees, left line',[round(100*(m.r<-x).mean(),2) for x in (42,44,45,46,47)],'right line',[round(100*(m.r>x).mean(),2) for x in (42,44,45,46,47)])
for n,D in (('all',m),('200 ft up',m[m.far>200])): print(n,'by hitter: left line past 45 R %.2f L %.2f; right line R %.2f L %.2f'%tuple(100*x for x in ((D[D.R].r<-45).mean(),(D[~D.R].r<-45).mean(),(D[D.R].r>45).mean(),(D[~D.R].r>45).mean())))
def held(q,c): # left less right, cells of c held
    k=q.groupby(c+['R']).p.agg(['mean','size']).unstack().dropna(); w=1/(1/k['size'][True]+1/k['size'][False]); d=k['mean'][False]-k['mean'][True]; return (d*w).sum()/w.sum(),1/(w.sum()**.5)*17
g['a']=(g.ad/3).round(); g['b']=(g.u/6).round(); g['i']=(g.ins/.3).round(); g['e']=(g.ev/8).round(); g['h']=(g.hin/1.).round(); g['zz']=(g.z/.4).round()
for n,c in (('nothing',['y']),('bat',['a']),('bat, turn',['a','b']),('+ inside',['a','b','i']),('+ speed',['a','b','i','e']),('+ crossing',['a','b','i','h'])): print('held %-12s %.2f ± %.2f'%(n,*held(g,c)))
for n,i in (('outs, short of 200 ft',(g.far<200)&(g.hit==1 if 'hit' in g else ~g.events.isin(['single','double','triple']))),('hits past 200 ft',(g.far>200)),('95 mph up',g.ev>=95),('under 80',g.ev<80),('visitors',g.top),('home',~g.top)): print('   %-22s bat and turn held %.2f ± %.2f'%(n,*held(g[i],['a','b'])))
for n,lo,hi in KIND: q=m[(m.la>=lo)&(m.la<hi)&m.ad.notna()&m.aa.notna()].copy(); q['a']=(q.ad/3).round(); q['b']=(q.u/6).round(); print('  ',n,'raw %.2f held %.2f ± %.2f'%(q.p[~q.R].mean()-q.p[q.R].mean(),*held(q,['a','b'])))
for lo in range(-25,20,5): q=g[g.ad.between(lo,lo+5)]; print('   bat %4d: held turn %.2f ± %.2f'%(lo,*held(q,['a','b'])),end='')
print(); q=pd.read_pickle('/root/w/m.pkl'); q=q[q.la.lt(10)&q.ad.notna()]; q['a']=(q.ad/3).round(); q['b']=((q.la-q.aa)/6).round(); q['p']=q.fair*100.; print('fair share, left less right, held: %.2f ± (x3) %.2f'%held(q,['a','b']))
