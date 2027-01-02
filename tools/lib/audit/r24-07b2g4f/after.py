# 7b2g4f: CHOSEN AFTER THE ROWS WERE SEEN.   python3 -I -B -W ignore after.py
import sys,os,io,contextlib; H6=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H6)
import runpy; from types import SimpleNamespace
with contextlib.redirect_stdout(io.StringIO()): part1=SimpleNamespace(**runpy.run_path(H6+'/part1.py')); globals().update({k:v for k,v in runpy.run_path(H6+'/part2.py').items() if k[0]!='_'})
W3=('fouls and caught foul flies, like for like'); print('1.',W3); m1,o1=part1.m,part1.o; q=m1[(m1.ev>=95)&(m1.la>=25)]; cf=(q.fair&(q.p.abs()>45)); print('  MLB: foul by its file %.1f; caught past the line by Savant\'s mark %.1f; past 47 degrees %.1f'%(100*(~q.fair).mean(),100*cf.mean(),100*(q.fair&(q.p.abs()>47)).mean()))
E=part1.E; b=np.digitize(q.ad,E); print('  MLB foul and caught foul by step',T([100*((~q.fair)|cf)[b==i].mean() for i in range(12)]))
ng=o1.groupby('y').game.nunique().sum(); a=mlb(); gm=a[~a.high].game.nunique(); print('  hard air balls a game: MLB %.2f of them foul by file %.2f; '%(len(q)/gm,(~q.fair).sum()/gm),end='')
for k in ('ev','evw'):
    x=o1[(o1[k]>=95)&(o1.la>=25)].copy(); x['cl']=x.y; rf=pd.Series(part1.rule(x),x.index); u=x[~x.gl]; keep=(~u.fair).sum()/u.foul.sum(); s=np.digitize(x.ad,E)
    f=(100.*(~x.fair)).where(~x.gl,rf*keep); ls=np.array([100*(~u.fair)[np.digitize(u.ad,E)==i].mean() for i in range(12)]); f2=(100.*(~x.fair)).where(~x.gl,pd.Series(ls[s],x.index)); f3=(100.*x.foul).where(~x.gl,rf)
    print('\n  ours',k,'a game %.2f, foul %.2f | of our fouls by the lines %.1f of 100 are not caught'%(len(x)/ng,(~x.fair).sum()/ng,100*keep)); print('   caught as in play: by the lines of all %.1f; put back, the rule %.1f (%.1f), our lines by step %.1f (%.1f)'%(100*((~x.fair)&~x.gl).mean(),*ce(f,x.cl,False)[:2],*ce(f2,x.cl,False)[:2]),'| by step, rule',T([f[s==i].mean() for i in range(12)]),'| caught as foul: rule %.1f'%f3.mean(),'| all foul, caught in play, by step',T([100*(~x.fair)[s==i].mean() for i in range(12)]))
print('\n2. The three pieces, MLB, fair against foul (launch 10 to 25, then all)')
M1,O1=mk(m),mk(o)
for nm,A in (('10-25',air),('all',lambda q:q)):
    a,b=A(M1),A(O1); three(a[a.fair].reset_index(drop=True),True,t=nm+' MLB fair, mean on all touched'); three(a[~a.fair].reset_index(drop=True),True,t=nm+' MLB fouls only'); three(a[a.fair|(a.ad.abs()<20)].reset_index(drop=True),True,t=nm+' MLB all but fouls past 20 degrees')
    three(b[~b.fair&~b.gl].reset_index(drop=True),False,t=nm+' ours fouls by the lines'); three(b[b.gl].reset_index(drop=True),False,t=nm+' ours glanced, paid')
    BN=((-10,-6),(-6,-2),(-2,0),(0,2),(2,4),(4,6),(6,10))
    for t,q in (('MLB',a),('ours',b)):
        G=[q[(q.dm>l)&(q.dm<=h)] for l,h in BN]; print('  ',t,'by speed over the mean -10 -6 -2 0 2 4 6 10: foul of 100',T([100*(~x.fair).mean() for x in G]),'| ev fair',T([x.ev[x.fair].mean() for x in G]),'| ev foul',T([x.ev[~x.fair].mean() for x in G]),'| foul under 60 mph',T([100*(x.ev[~x.fair]<60).mean() for x in G]))
r=M(); r=r[r.bs.notna()&(r.bs>=50)&~r.fair]; r['dm']=r.bs-r.unit.map(M1.groupby('unit').bs.mean()); print('  MLB fouls with no exit speed, of 100, by speed over the mean',T([100*r.ev[(r.dm>l)&(r.dm<=h)].isna().mean() for l,h in BN]))
print('\n3. The bat by depth with no floor at 50 mph, and with a tracked exit speed only')
for n,q in sides():
    q=q[q[['bs','dep','ins','mph','z']].notna().all(axis=1)].reset_index(drop=True); q['b']=np.digitize(q.dep,CUT); q['side']=np.digitize(q.ins,SC); print('  %s under 50 mph: %.2f of 100; at 12 to 18 inches %.2f'%(n,100*(q.bs<50).mean(),100*(q.bs<50)[q.dep.between(12,18)].mean()))
    for t,x in (('no floor',q),('no floor, exit speed tracked',q[q.ev.notna()&q.la.notna()]),('floor, tracked',q[q.ev.notna()&q.la.notna()&(q.bs>=50)])):
        r=[]
        for s in (None,0,1,2): g=x if s is None else x[x.side==s]; h=g[g.b.between(1,4)]; v,e,_=fit(h.bs,[h.dep.values],h.unit,h.cl,n=='MLB'); r.append('%+.3f (%.3f), 36-42 less 12-18 %.1f, SD at 12-18 %.1f'%(v[0],e[0],g.bs[g.dep.between(36,42)].mean()-g.bs[g.dep.between(12,18)].mean(),g.bs[g.dep.between(12,18)].std()))
        print('   ',t,'| all, outside, middle, inside:',' ; '.join(r))
