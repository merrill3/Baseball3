# The outside answer on low balls, its own tests on MLB's balls (state.md 534).   python3 -I bouncetests.py 'pitches glob' OUT.pkl
import pandas as pd,numpy as np,glob,sys,os
from multiprocessing import Pool
C='game_date type bunt events launch_speed launch_angle hit_distance_sc home_team stand plate_z hc_x hc_y on_1b on_2b on_3b outs_when_up batter'.split()
def one(p): d=pd.read_csv(p,sep='\t',usecols=C,low_memory=False); return d[(d.type=='X')&d.bunt.astype(str).str.lower().isin(['0','false','0.0'])&d.launch_speed.notna()&d.launch_angle.between(-40,20)&d.events.notna()]
if not os.path.exists(sys.argv[2]):
    with Pool(4) as P: pd.concat(P.map(one,sorted(glob.glob(sys.argv[1]))),ignore_index=True).to_pickle(sys.argv[2])
d=pd.read_pickle(sys.argv[2]); d['y']=d.game_date.astype(str).str[:4]; d['h']=100.*d.events.isin(['single','double','triple','home_run']); ev,la=d.launch_speed,d.launch_angle
print(len(d),d.y.value_counts().to_dict(),sorted(d.home_team.unique()))
turf=d.home_team.isin(['TOR','AZ','ARI','TEX','MIA'])|(d.home_team.eq('TB')&d.y.eq('2024')); skip=d.home_team.eq('TB')&~d.y.eq('2024'); d['turf']=turf
# like for like: the league's rate for the same mph (4 wide) and degree is taken off each ball
base=d[~turf&~skip]; key=lambda q:[(q.launch_speed//4),q.launch_angle]; B=base.groupby(key(base)).h.agg(['mean','size']); d['x']=B['mean'].where(B['size']>=8).reindex(pd.MultiIndex.from_arrays([d.launch_speed//4,d.launch_angle])).values; d['r']=d.h-d.x
f=lambda q:'%+.1f+-%.1f'%(q.r.mean(),q.r.std()/max(1,q.r.count())**.5)
print('TEST 1, turf less grass on the same speed and angle, hits per 100, 88 to 102 mph:'); L=[(-15,-10),(-10,-6),(-6,-3),(-3,0),(0,2),(2,4),(4,6),(6,8),(8,12),(12,16)]
for n,m in (('88-102',ev.between(88,102)),('70-88',ev.between(70,88)),('102 up',ev>102)): print('  %-7s'%n,' | '.join('%d..%d %s'%(a,b,f(d[m&turf&(la>=a)&(la<b)])) for a,b in L))
print('  by park, 2 to 6 deg, 80 up:',' '.join('%s %s'%(t,f(q)) for t,q in d[turf&ev.ge(80)&la.between(2,6)].groupby('home_team')))
print('TEST 2A, -15 to -10 deg, 88 up, grass parks, by first bounce:'); q=d[~turf&ev.ge(88)&la.between(-15,-10)]
q=q.assign(b=pd.cut(q.hit_distance_sc,[-1,5,8,10,13,16,30])); print('  ',' | '.join('%s ft: %.1f (%d), like for like %s, mean la %.1f'%(k,x.h.mean(),len(x),f(x),x.launch_angle.mean()) for k,x in q.groupby('b',observed=True)))
print('  hits there: where picked up, feet from home (hc), share under 150: %.0f%% of %d'%(100*(((q[q.h>0].hc_x.astype(float)-125.4)**2+(198.3-q[q.h>0].hc_y.astype(float))**2)**.5*2.33<150).mean(),(q.h>0).sum()))
print('TEST 2B, 2 to 6 deg, 88 to 102, runner on first only against nobody on:'); m=ev.between(88,102)&la.between(2,6); o1=d.on_1b.notna()&d.on_2b.isna()&d.on_3b.isna(); no=d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna()
for s in 'LR': print('  ',s,' '.join('%s hits %.1f+-%.1f'%(n,d[m&k&d.stand.eq(s)].h.mean(),d[m&k&d.stand.eq(s)].h.sem()) for n,k in (('first',o1),('empty',no))))
print('  -10 to 0 deg:',' '.join('%s %.1f+-%.1f'%(n,d[ev.between(88,102)&la.between(-10,0)&k].h.mean(),d[ev.between(88,102)&la.between(-10,0)&k].h.sem()) for n,k in (('first',o1),('empty',no))))
print('  first bounce, nobody on, 88 to 102, grass / turf parks:',' | '.join('%d-%d ft %.1f / %.1f'%(a,b,d[ev.between(88,102)&la.between(0,8)&no&~turf&~skip&d.hit_distance_sc.between(a,b)].h.mean(),d[ev.between(88,102)&la.between(0,8)&no&turf&d.hit_distance_sc.between(a,b)].h.mean()) for a,b in ((45,60),(60,72),(72,85),(85,95),(95,105),(105,120),(120,140))))
