# 7b2g3 part 1a: what MLB's bat tracking leaves out, and whether it is picked.   python3 -W ignore out1.py
from sw3 import *; d=mlbs(bat=False); no=d.bat_speed.isna()|d.front.isna(); sl=d.bat_speed<50; k=np.where(no,'no bat',np.where(sl,'under 50','read'))
P=lambda q:T([100*(q.c==i).mean() for i in range(3)],'%.1f')
print('of 100 swings: missed, foul, fair (bunts apart)')
for y in (2024,2025,2026): q=d[d.yr==y]; kk=k[d.yr==y]; print(y,'all',P(q),' | '.join('%s %.2f of 100: %s'%(g,100*(kk==g).mean(),P(q[kk==g])) for g in ('read','under 50','no bat')))
u=d[sl]; print('under 50 mph, bat speed 5 10 25 50 75 90 95',T(u.bat_speed.quantile(Q7),'%.0f'),'| by speed 0-20 20-30 30-40 40-50 missed',T([100*(u.c[(u.bat_speed>=a)&(u.bat_speed<b)]==0).mean() for a,b in ((0,20),(20,30),(30,40),(40,50))],'%.0f'),'n',T([((u.bat_speed>=a)&(u.bat_speed<b)).sum() for a,b in ((0,20),(20,30),(30,40),(40,50))],'%.0f'))
print('\nby strikes, side, height, kind: share left out (no bat | under 50), and misses of 100: all less read')
for n,g in (('strikes',d.strikes),('kind',d.t),('inside ft -.8 -.4 0 .4 .8',np.digitize(d.ins,[-.8,-.4,0,.4,.8])),('height 1.5 1.9 2.4 2.9 3.4',np.digitize(d.z,[1.5,1.9,2.4,2.9,3.4]))):
    g=np.asarray(g); G=np.unique(g); print('  %-26s no bat %s | under 50 %s | all less read %s'%(n,T([100*(k[g==i]=='no bat').mean() for i in G],'%.1f'),T([100*(k[g==i]=='under 50').mean() for i in G],'%.1f'),T([100*(d.c[g==i]==0).mean()-100*(d.c[(g==i)&(k=='read')]==0).mean() for i in G],'%+.1f')))
f=d[(d.c==2)&d.ev.notna()]; kf=k[f.index]; print('\nfair balls with no bat: exit 10 50 90',T(f[kf=='no bat'].ev.quantile([.1,.5,.9]),'%.1f'),'read',T(f[kf=='read'].ev.quantile([.1,.5,.9]),'%.1f'),'launch',T(f[kf=='no bat'].la.quantile([.1,.5,.9]),'%.0f'),'read',T(f[kf=='read'].la.quantile([.1,.5,.9]),'%.0f'))
g=d.assign(nb=(k=='no bat')*1.).groupby('home_team').nb.mean(); print('no bat by park, least and most of 100',T(np.sort(g.values)[[0,1,-3,-2,-1]]*100,'%.1f')); x=our(); print('ours: all %s | under 50 mph %.2f of 100'%(P(x),100*(pd.concat([pd.Series(np.fromfile('/root/w/s7/g8-%d.f32'%s,'f4').reshape(-1,51)[:,33]) for s in (104,105)])<50).mean()))
print('climb rebuilt less the ball\'s own, 1 50 99:',T((x.climb-x.aa.where(x.aa.isna(),x.climb)).quantile([.01,.5,.99]),'%.2f'))
