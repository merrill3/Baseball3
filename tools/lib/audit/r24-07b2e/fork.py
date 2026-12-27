# Part 1.8, forks A and B: bat speed, exit speed and speed kept by the bat's direction, and by how far out front the ball is met: percentiles 5 20 50 80 95. Fair balls and flies; hands apart; within the hitter.   python3 fork.py
from lib7e import *
m=big(); m6=big((2026,)); o=our(*G4); Qs=[.05,.2,.5,.8,.95]; BA=[-60,-14,-6,1,8,15,60]
for d in (m,m6,o): d['kept']=100*d.ev/(1.2242*d.bat_speed+.2018*d.release_speed); d['u']=d.la-d.aa
m['depth']=m.intercept_ball_minus_batter_pos_y_inches; m6['depth']=m6.intercept_ball_minus_batter_pos_y_inches; o['depth']=o.front; m['bid']=m.batter; m6['bid']=m6.batter
S3=(('MLB',m),('26',m6),('ours',o)); fly=lambda d:d.la.between(18,40); ln=lambda d:d.la.between(8,18); gr=lambda d:d.la<8
for n,d in S3: d.dropna(subset=['ad','bat_speed','ev','la','aa','ins'],inplace=True); d.drop(d[(d.bat_speed<50)|(~d.fair)].index,inplace=True)
def tab(k,sel,hand=None,by='ad',B=BA,dg=0):
    for n,d in S3:
        z=d[sel(d)] if hand is None else d[sel(d)&(d.R==(hand=='R'))]; print('  %-5s'%n,' | '.join('%4.1f: '%(100*((z[by]>=x)&(z[by]<y)).mean())+' '.join('%5.*f'%(dg,v) for v in z[k][(z[by]>=x)&(z[by]<y)].quantile(Qs)) for x,y in zip(B,B[1:])))
al=lambda d:d.la>-91
print('bands of the bat\'s direction',BA,'(+: pulled); share of the balls: 5 20 50 80 95 %')
for t,s in (('all fair',al),('flies 18 to 40',fly),('liners 8 to 18',ln),('below 8',gr)):
    for k in ('bat_speed','ev','kept'): print('%s, %s'%(t,k)); tab(k,s)
for h in 'RL':
    for k in ('bat_speed','ev'): print('all fair, %s, %s-handed'%(k,h)); tab(k,al,h)
    print('flies, ev, %s-handed'%h); tab('ev',fly,h)
DB=[-20,16,22,28,34,40,90]; print('\nbands of depth, inches in front of the body',DB)
for t,s in (('all fair',al),('flies 18 to 40',fly)):
    for k in ('bat_speed','ev','kept'): print('%s, %s'%(t,k)); tab(k,s,None,'depth',DB)
print('\nwithin the hitter: flies 18 to 40, mean less his own mean over his flies, by direction band; error ~.1 | few: hitters under 100 fair balls in MLB')
for k in ('bat_speed','ev','kept'):
    for n,d in S3:
        z=d[fly(d)].copy(); z['x']=z[k]-z.groupby('bid')[k].transform('mean'); c=pd.cut(z.ad,BA,labels=False); g=d.groupby('bid').size(); f=z[z.bid.isin(g[g<100].index)]; print('  %-9s %-5s'%(k,n),T(z.groupby(c).x.mean()),'| across',T((z[k]-z[k].mean()).groupby(c).mean()),'| few',T((f[k]-f[k].mean()).groupby(pd.cut(f.ad,BA,labels=False)).mean()))
print('\nof 100 flies (18 to 40) in the band, 98 mph up:'); 
for n,d in S3: z=d[fly(d)]; c=pd.cut(z.ad,BA,labels=False); print('  %-5s'%n,T((z.ev>=98).groupby(c).mean()*100),'| 98 up without what the bat speed does (kept 90 up)',T((z.kept>=90).groupby(c).mean()*100),'| u',T(z.u.groupby(c).mean()),'| climb',T(z.aa.groupby(c).mean()))
