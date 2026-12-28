# 7b2h (553): does MLB show turf faster? MLB's own plays only: low balls (launch under 10) by exit speed and launch cell, the turf parks less the grass ones: feet from home where the infielder has it, hits of 100 he has, of 100 all low balls that get through, hits of 100 all. No model of ours.   python3 -I turf.py [YEARS=2024,2025,2026]
#   Turf: AZ TEX TOR MIA, and TB in 2024 and 2026 (in 2025 Tampa Bay played on grass at Steinbrenner Field: with the grass). COL out. Each ball is set against the average of grass parks in its small cell (5 mph, 5 degrees, batter's side); the error is the parks' own scatter: 25 or so grass parks, each read the same way.
import pandas as pd,numpy as np,sys
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); q=pd.read_pickle('/root/w/q.pkl'); b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab')
q=q[q.y.isin(Y)].copy(); r=np.random.default_rng(9); q['d']=np.hypot(q.cx+r.uniform(-7.5,7.5,len(q)),q.cy+r.uniform(-7.5,7.5,len(q))); h=q.home_team; q['turf']=h.isin(['AZ','TEX','TOR','MIA'])|((h=='TB')&(q.y!=2025)); q['park']=h.astype(str)+np.where((h=='TB')&(q.y==2025),'25','')
q['inf']=q.pos.between(3,6); q['thru']=(q.pos>=7)*100.; q['H']=(q.hit>0)*100.; q['HI']=q.H.where(q.inf); q['D']=q.d.where(q.inf)
for c in ('10','90'): pass
q['c']=np.clip(q.ev//5,6,22)*1000+np.clip((q.la+40)//5,-1,10)*10+q.R
G=q[~q.turf]
E=((40,60),(60,70),(70,80),(80,90),(90,100),(100,125)); L=((-91,10),(-91,-30),(-30,-15),(-15,-5),(-5,5),(5,10))
print(Y,'low balls: turf',int(q.turf.sum()),'grass',len(G),'| turf parks',sorted(q.park[q.turf].unique()))
for v,t in (('D','feet from home where an infielder has it'),('HI','hits of 100 balls an infielder has'),('thru','of 100 low balls, through to the outfield'),('H','hits of 100 low balls')):
    x=q[q[v].notna()]; g=x[~x.turf]; q['e']=x[v]-x.c.map(g.groupby('c')[v].mean()); x=q[q.e.notna()]
    print('\n%s: turf less grass on like balls (error by the parks\' scatter); * past two errors'%t)
    for a,z in E:
        s='  %3d to %3d mph'%(a,z)
        for lo,hi in L:
            y=x[(x.ev>=a)&(x.ev<z)&(x.la>=lo)&(x.la<hi)]; p=y.groupby(['park','turf']).e.agg(['mean','size']).reset_index(); T,W=p[p.turf],p[~p.turf]; T=T[T['size']>=8]; W=W[W['size']>=8]
            if len(T)<4 or len(W)<15: s+=' |      .          '; continue
            m=np.average(T['mean'],weights=T['size'])-np.average(W['mean'],weights=W['size']); sd=np.sqrt(np.average((W['mean']-np.average(W['mean'],weights=W['size']))**2,weights=W['size'])); e=sd*np.sqrt(1/len(T)+1/len(W)); s+=' | %+5.1f (%4.1f)%s %5d'%(m,e,'*' if abs(m)>2*e else ' ',T['size'].sum())
        print(s)
    y=x; p=y.groupby(['park','turf']).e.agg(['mean','size']).reset_index(); W=p[~p.turf]; T=p[p.turf]; m=np.average(T['mean'],weights=T['size'])-np.average(W['mean'],weights=W['size']); print('  all %+.2f (%.2f) | each turf park'%(m,W['mean'].std()*np.sqrt(1/len(T)+1/len(W))),' '.join('%s %+.1f'%(a,c) for a,c in zip(T.park,T['mean'])),'| grass parks, lowest and highest three',' '.join('%s %+.1f'%(a,c) for a,c in W.sort_values('mean')[['park','mean']].values[[0,1,2,-3,-2,-1]]))
print('\nfeet from home where an infielder has it, 10 25 50 75 90, as they are')
for a,z,lo,hi in ((50,60,-30,-15),(50,60,-15,-5),(60,70,-30,-15),(60,70,-15,-5),(70,80,-30,-15),(70,80,-5,5),(80,90,-15,-5),(90,125,-91,10)):
    y=q[q.inf&(q.ev>=a)&(q.ev<z)&(q.la>=lo)&(q.la<hi)]; print('  %d to %d mph, %d to %d: '%(a,z,lo,hi)+' | '.join('%s %s (%d)'%(n,' '.join('%3.0f'%v for v in w.d.quantile([.1,.25,.5,.75,.9])),len(w)) for n,w in (('turf',y[y.turf]),('grass',y[~y.turf]))))
