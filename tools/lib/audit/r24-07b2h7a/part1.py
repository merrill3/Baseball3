# part 1: the gap among homers and among balls in play, by direction and launch, 95 up; the same on made worlds (ours in MLB's place, homers by our fences); then the hang list's survivors.   python -W ignore part1.py
from lib7a import *; from parts import curve,half
NW=6; o=deals(D); o2=deals(S); D['g']=(o.r-D.dist).clip(-90,90); S['z']=like(o2.t,o2.r).clip(-1,1); S['g']=(o2.r-S.dist).clip(-90,90)
K=pd.DataFrame(dict(game_pk=lib7.m.game_pk.astype(int),at_bat_number=lib7.m.at_bat_number.astype(int),kept=S.has.values)); tm=pd.read_pickle(TMP+'/time.pkl'); D['i']=range(len(D)); D=D.merge(K.drop_duplicates(['game_pk','at_bat_number']),how='left',on=['game_pk','at_bat_number']).merge(tm[['game_pk','at_bat_number','wall']].drop_duplicates(['game_pk','at_bat_number']).astype({'game_pk':int}),how='left',on=['game_pk','at_bat_number']); D['kept']=(D.kept==True)*1.
M=curve(D.dist.values,D.f.clip(-45,45).values,D.hr.values*1.); H=np.array(half(M)); sl=np.clip(((D.f.clip(-45,45)+45)//7.5).astype(int),0,11).values; D['mg']=D.dist-H[sl]
bn=lambda x:np.clip((x+120)//8,0,20).astype(int); lb=np.clip(D.la0//5,2,11).astype(int).values; PK=np.zeros((12,21)); 
for i in range(2,12):
    for j in range(21): q=(lb==i)&(bn(D.mg)==j); PK[i,j]=D.kept[q].mean() if q.sum()>20 else 0
W=[]; 
for s in range(NW):
    x=fly(draws(D,700+s),'mw',parks=1,seed=70+s); y=f7(draws(D,800+s)); r0=np.round(x.r); W.append(pd.DataFrame(dict(hr=x.hr1,g=(y.r-r0).clip(-90,90),z=(y.t-(x.t-np.interp(D.la0,[12,16,20,24,28,32.5,37.5,42.5],[.0106,.0128,.0145,.0154,.008,.0018,.0012,.0007])*(r0-y.r))).clip(-1,1),pk=PK[lb,bn(r0-H[sl])])))
pd.to_pickle((D[['y','R','p','d','l','la0','ev0','game_pk','hr','g','kept']],W),TMP+'/p1.pkl')
c=lambda q,f:[[f(q&(D.l==i)&(D.d==j)) for j in range(6)] for i in range(4)]; nm=('25-29','30-34','35-39','40-49'); hot=(D.ev0>=95); hr=D.hr==1
def tab(t,x,f='%+6.1f'): print('\n'+t); [print('  '+n,T(r,f)) for n,r in zip(nm,x)]; return np.array(x)
mean=lambda q:D.g[q].mean() if q.sum()>=30 else np.nan; se=lambda q:D.g[q].std()/np.sqrt(q.sum()) if q.sum()>=30 else np.nan
wm=lambda h:(lambda q:np.mean([w.g[q&(w.hr==h)].mean() for w in W]) if q.sum()>=30 else np.nan)
al=tab('95 up, all: mean ft, ours less MLB (other line to pull line)',c(hot,mean)); tab('median',c(hot,lambda q:D.g[q].median())); tab('made world, all (should be 0)',c(hot,lambda q:np.mean([w.g[q].mean() for w in W])))
tab('homers of 100: MLB',c(hot,lambda q:100*D.hr[q].mean()),'%6.0f'); tab('homers of 100: made worlds',c(hot,lambda q:100*np.mean([w.hr[q].mean() for w in W])),'%6.0f')
for h,n in ((1,'homers'),(0,'balls in play')):
    q=hot&(D.hr==h); a=tab(n+': mean ft as read',c(q,mean)); tab(' error',c(q,se),'%6.1f'); tab(' count',c(q,lambda k:k.sum()),'%6.0f'); b=np.array(c(hot,wm(h))); tab(' made world: choosing alone',b); G=tab(' LESS THE MADE WORLD',a-b)
    L=D.l>0; [print('   launch 30-49, side %d: read %+.1f (%.1f), made %+.1f, less it %+.1f, n %d'%(j,mean(q&L&(D.d==j)),se(q&L&(D.d==j)),wm(h)(hot&L&(D.d==j)),mean(q&L&(D.d==j))-wm(h)(hot&L&(D.d==j)),(q&L&(D.d==j)).sum())) for j in range(6)]
print('\nSURVIVORS, of 100 balls: kept | homers | at or off the wall | not listed or no time; then kept balls')
for a,b in ((88,95),(95,114)):
    e=(D.ev0>=a)&(D.ev0<b)
    for i in range(4): print(a,nm[i],' '.join('%3.0f|%2.0f|%2.0f|%2.0f'%tuple(100*np.array((D.kept[k].mean(),D.hr[k].mean(),((D.kept==0)&~hr&((D.wall==1)|D.offwall))[k].mean(),((D.kept==0)&~hr&~((D.wall==1)|D.offwall))[k].mean()))) for k in [e&(D.l==i)&(D.d==j) for j in range(6)]),'| n',T([D.kept[e&(D.l==i)&(D.d==j)].sum() for j in range(6)],'%4.0f'))
for a,b in ((88,95),(95,114)):
    e=(D.ev0>=a)&(D.ev0<b); eS=S.has&(S.ev0>=a)&(S.ev0<b); sc=lambda f:[[f(eS&(S.l==i)&(S.d==j)) for j in range(6)] for i in range(4)]; w_=lambda v:np.array(c(e,lambda q:np.mean([np.average(w[v][q].fillna(0),weights=w.pk[q]+1e-9) for w in W])))
    f=lambda v:(lambda q:S[v][q].mean() if q.sum()>=30 else np.nan); print('\n== %d to %d'%(a,b)); x=tab('kept balls, seconds at like distance',sc(f('z')),'%+6.2f'); tab(' error',sc(lambda q:S.z[q].std()/np.sqrt(q.sum()) if q.sum()>=30 else np.nan),'%6.2f'); y=w_('z'); tab(' made world',y,'%+6.2f'); tab(' LESS IT',x-y,'%+6.2f'); x=tab('kept balls, feet',sc(f('g'))); tab(' made world',w_('g')); tab(' LESS IT',x-w_('g')); tab('all balls, feet',c(e,mean))
