import pandas as pd,numpy as np,sys
d=pd.read_pickle(sys.argv[1]); d=d[d.ad.notna()&d.aa.notna()]
print('fair share by bat direction (rows) and turn=la-aa (cols); no-launch share last')
U=[-90,-60,-45,-30,-20,-10,0,10,20,30,45,60,90]; q=d[d.la.notna()]; u=q.la-q.aa
print('       '+' '.join('%6d'%x for x in U[:-1]))
for lo in range(-40,41,5):
    i=q.ad.between(lo,lo+5,inclusive='left'); print('%5d '%lo,' '.join('%6.2f'%q.fair[i&(u>=a)&(u<b)].mean() for a,b in zip(U,U[1:])),' | n fouls',' '.join('%5d'%(~q.fair[i&(u>=a)&(u<b)]).sum() for a,b in zip(U,U[1:])),'| no la %.2f'%d.la[d.ad.between(lo,lo+5,inclusive='left')&~d.fair].isna().mean())
print('exit speed of fouls / fair at the same')
for lo in range(-40,41,10):
    i=q.ad.between(lo,lo+10,inclusive='left'); print('%5d '%lo,' '.join('%3.0f/%3.0f'%(q.ev[i&(u>=a)&(u<b)&~q.fair].mean(),q.ev[i&(u>=a)&(u<b)&q.fair].mean()) for a,b in zip(U,U[1:])))
print('bat dir by iy depth: slope',np.polyfit(d.intercept_ball_minus_batter_pos_y_inches.fillna(29),d.ad,1), 'corr',d[['ad','intercept_ball_minus_batter_pos_y_inches','ins','hin','z','aa','tl','bat_speed']].corr().round(2).to_string())
