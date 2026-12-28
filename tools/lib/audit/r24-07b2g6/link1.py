# 7b2g6 link 1: the turn (launch less climb) of every touched ball, MLB by year under both bounds, and ours.   python -W ignore link1.py [ARM ..]
from g6 import *; r=np.random.default_rng(1)
arms=ARG[1:] or ['g8','cA']; X={a:ours6(a) for a in arms}
for x in X.values(): x['u']=x.la-x.aa
a,b=(X['g8'][X['g8'].yr.isin(s)] for s in ((611,612),(613,614))); print('ours against ours',T(wq(a.u.values,a.w.values)-wq(b.u.values,b.w.values),'%+.2f'))
B={(y,h):mlb6((y,),h) for y in (2024,2025,2026) for h in ('shared','edge')}; tails=lambda u,w:[100*(w*(u<-45)).sum()/w.sum(),100*(w*(u>60)).sum()/w.sum()]
print('5 10 25 50 75 90 95 of the turn; of 100 under -45, over 60')
for by,nm in (('all',['all']),('bat points',['to -16','-8','-1','6','14','22','past']),('depth',['to 17','23','30','38','46','past']),('height',['to 1.9','2.4','2.9','past']),('kind',KN6),('own',['flat','middle','steep']),('speed',['to 66','71','76','past'])):
    for i,n in enumerate(nm):
        o=[]; print('%s %s'%(by,n))
        for h in ('shared','edge'):
            Z=[(q:=B[y,h],k:=cuts(q,by)==i,wq(q.u.values[k],q.w.values[k]),tails(q.u.values[k],q.w.values[k]))[2:] for y in (2024,2025,2026)]; m=np.mean([z[0] for z in Z],0); o.append((m,np.mean([z[1] for z in Z],0))); print('   MLB %-6s %s | %s   (years apart at most %.1f at 10 to 90)'%(h,T(m,'%.1f'),T(o[-1][1],'%.1f'),max(np.ptp([z[0][j] for z in Z]) for j in range(1,6))))
        for a in arms: q=X[a]; k=cuts(q,by)==i; v=wq(q.u.values[k],q.w.values[k]); print('   %-4s less shared %s | %s;  less edge %s'%(a,T(v-o[0][0],'%+.1f'),T(tails(q.u.values[k],q.w.values[k]),'%.1f'),T(v-o[1][0],'%+.1f')))
