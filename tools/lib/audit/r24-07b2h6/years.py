# 7b2h6 (602), 4: why the years disagree. How much farther or shorter MLB's own balls carried than our flight says, by year, month, park and hitter (ft, MLB less ours: + they carried farther). Launch 20 to 40, 92 mph up, Denver out.   python3 -W ignore years.py
from lib6 import *
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[(d.park!='COL')&(d.ev0>=90)&(d.la0>=14)].copy(); d['x']=(d.B-d.A).clip(-70,70); d['x1']=d.B.clip(-60,60); Y=(2024,2025,2026); q=d[d.la0.between(20,40)&(d.ev0>=92)].copy()
W=lambda g: '%+5.1f (%.1f)'%(g.mean(),g.std()/np.sqrt(len(g)))
q['x']=q.x1-q.x1.mean()
print('all, year less the three years\' middle:',{y:W(q.x[q.y==y]) for y in Y})
print('by launch, 14-20 20-25 25-30 30-35 35-40 40-50 50-60, MLB less ours'); [print('  ',y,T([-(z.A.median()-z.B.median()) for a,b in ((14,20),(20,25),(25,30),(30,35),(35,40),(40,50),(50,61)) for z in [d[(d.y==y)&(d.la0>=a)&(d.la0<b)]]],'%+5.1f')) for y in Y]
print('homers\' own country, 98 up, 24 to 34: middle, 10th, 90th'); [print('  ',y,T([-(z.A.quantile(p)-z.B.quantile(p)) for p in (.5,.1,.9)],'%+5.1f')) for y in Y for z in [d[(d.y==y)&(d.ev0>=98)&d.la0.between(24,34)]]]
print('by month 3/4 5 6 7 8 9'); q['m']=q.mo.clip(4,9); [print('  ',y,' '.join(W(q.x[(q.y==y)&(q.m==m)]) for m in range(4,10))) for y in Y]
# parks: roofed or air held (closed most of the time) apart; those that moved out
roof=['TB','TOR','MIA','HOU','TEX','AZ','MIL','SEA']; hold=['MIA','HOU','TEX','AZ']; mv=['TB','ATH']; print('parks'); 
for n,k in (('roof mostly closed (MIA HOU TEX AZ)',q.park.isin(hold)),('sometimes (TOR MIL SEA)',q.park.isin(['TOR','MIL','SEA'])),('open, same park all three years',~q.park.isin(roof+mv)),('Tampa Bay',q.park=='TB'),('Athletics',q.park=='ATH')): print('  %-38s'%n,' '.join(W(q.x[(q.y==y)&k]) for y in Y))
P=q[~q.park.isin(mv)].groupby(['park','y']).x.mean().unstack(); D=(P[2025]-(P[2024]+P[2026])/2); print('  2025 less the other two, each park, ft: 0 25 50 75 100',T(D.quantile([0,.25,.5,.75,1]),'%+.1f'),'parks below 0: %d of %d'%((D<0).sum(),len(D)))
b=q.groupby(['batter','y']).x.agg(['mean','size']).unstack(); 
def pairs(a,c): m=(b['size'][a]>=10)&(b['size'][c]>=10); w=1/(1/b['size'][a][m]+1/b['size'][c][m]); v=(b['mean'][c]-b['mean'][a])[m]; return '%+.1f (%.1f) on %d hitters'%((v*w).sum()/w.sum(),15/np.sqrt(w.sum()),m.sum())
print('same hitter: 2025 less 2024',pairs(2024,2025),'| 2026 less 2025',pairs(2025,2026),'| 2026 less 2024',pairs(2024,2026))
# with park, month, hitter and the ball held together
import itertools
r=q[~q.park.isin(mv)].copy(); 
def fe(r,cols):
    v=r.x.values.copy(); X=np.c_[(r.y==2025)*1.,(r.y==2026)*1.,(r.la0-30)/10,((r.la0-30)/10)**2,r.ev0-100,r.aa-10,r.p/45,(r.p/45)**2,r.L]
    A=np.c_[X,v]; 
    for _ in range(12):
        for c in cols: g=r[c].values; u=pd.DataFrame(A).groupby(g).transform('mean').values; A=A-u
    A=A-A.mean(0); X,v=A[:,:-1],A[:,-1]; c=np.linalg.lstsq(X,v,rcond=None)[0]; e=v-X@c; s=np.sqrt(np.diag(np.linalg.inv(X.T@X))*e.var()); return '2025 less 2024 %+.2f (%.2f); 2026 less 2024 %+.2f (%.2f)'%(c[0],s[0],c[1],s[1])
r['pm']=r.park+r.m.astype(str); print('held: the ball only',fe(r,[])); print('held: park x month',fe(r,['pm'])); print('held: park x month and hitter',fe(r,['pm','batter'])); print('  roofed parks',fe(r[r.park.isin(hold)],['pm']))
r['day']=r.game_pk; g=r.groupby('game_pk').x.agg(['mean','size']); print('error with games as the unit: about %.2f'%np.sqrt(2*((r.x-0).groupby(r.game_pk).sum()**2).sum()/len(r)**2*3))
print('the bat\'s climb by year (it feeds the flight), middle',{y:round(q.aa[(q.y==y)&q.has].median(),2) for y in Y},'; carry with one climb for all: spread of year means would move under .5 ft a degree at 20 to 25 only')
