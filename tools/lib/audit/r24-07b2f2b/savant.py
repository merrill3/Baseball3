# 7b2f2b: Savant's extra-bases plays (br.py) joined to the hits: for each batter's try for second, its estimate (from its tracked places at the pick-up: runner, ball, outfielder; his speed; the arm) beside what happened and beside ours. + p: the estimate that he takes it. The page gives the runs: 25 for the base x (1 - p) when taken, -.25 p when held, -.75 - .25 p when out; solved for p.
#   Joined by date and batter where the day's hits to outfielders and the page's plays agree in number; paired by single against double.   python3 -W ignore savant.py
from lib import *; E=pd.read_pickle('/root/w/brall.pkl'); E=E[E.sit=='Batter 1B, Going for 2B'].copy(); inv=lambda r,res:np.select([res=='Safe',res=='Hold',res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25]); E['pr']=inv(E.rr,E.res); E['pf']=inv(-E.fr,E.res); E['up']=E.res=='Safe'
B=pd.read_pickle('/root/w/b.pkl'); B=B[B.h.between(1,3)&(B.pos>=7)&~B.dgr].copy(); B['up']=(B.h>1); K=['game_date','batter','up']; one=lambda d:d[d.groupby(K).batter.transform('size')==1]
J=one(E).merge(one(B),on=K); seen=set(E.batter)&set(B.batter); print('plays %d; hits to outfielders of these batters %d; joined one to one %d'%(len(E),B.batter.isin(seen).sum(),len(J)))
for n,D in (('low',load()),('high',load('ih','hh'))): J=J.merge(D[D.h>0].groupby('ab')[['q_ang','q_d2','q_out','q_m2']].first().add_prefix(n+'_'),left_on='ab',right_index=True,how='left')
for c in ('ang','d2','out','m2'): J['q_'+c]=J['low_q_'+c].fillna(J['high_q_'+c])
J['pp']=(J.pr+J.pf)/2; J.to_pickle('/root/w/sv.pkl'); f=lambda d:'%3.0f %3.0f %3.0f %+4.0f (%.1f) %5d'%(100*d.pr.mean(),100*d.pf.mean(),100*(d.up|(d.res=='Out')).mean(),100*((d.up|(d.res=='Out'))-d.pp).mean(),100*((d.up*1.-d.pp).std()/len(d)**.5),len(d)) if len(d)>=20 else '     .                      '
print('each: Savant\'s estimate with an average runner in his place, with an average fielder, what happened (tried), happened less estimate (error), balls')
for t,m in (('under 14',J.la<14),('14 to 28',J.la.between(14,28)),('over 28',J.la>28)):
    print('\n'+t+' | nobody on; by batter speed under 26.8, 26.8 to 28, 28 up')
    for n,lo,hi in BANDS: d=J[m&(J.p>=lo)&(J.p<hi)]; print('%-12s'%n,' | '.join(f(x) for x in (d[d.b==0],d[(d.v<26.8)],d[d.v.between(26.8,28)],d[d.v>=28])))
L=J[(J.la<14)]; print('\nlow balls, how sure Savant is: share of balls with an estimate under 10, 10 to 50, 50 to 90, over 90 of 100; and how many were doubles in each')
for n,lo,hi in BANDS: d=L[(L.p>=lo)&(L.p<hi)]; k=pd.cut(d.pp,[-1,.1,.5,.9,2],labels=False); print('%-12s'%n,' '.join('%3.0f%%'%(100*(k==q).mean()) for q in range(4)),'|',' '.join('%3.0f'%(100*d[k==q].up.mean()) for q in range(4)))
print('\nhappened less estimate by the angle of the turn (plain ball): lines low | gaps and center low | lines high | gaps and center high')
for u,w in ((0,30),(30,60),(60,80),(80,100),(100,120),(120,181)): d=J[J.q_ang.between(u,w)]; print('%3d-%3d '%(u,w),' | '.join(f(x) for x in (d[(d.la<14)&(d.p.abs()>=38)],d[(d.la<14)&(d.p.abs()<32)],d[(d.la>=14)&(d.p.abs()>=38)],d[(d.la>=14)&(d.p.abs()<32)])))
