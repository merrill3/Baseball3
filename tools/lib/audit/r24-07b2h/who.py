# 7b2h parts 1.1 and 1.3: is the map the same under roofs, for pull and opposite-field hitters, regulars and the rest? MLB's carry less our flight's own (own bats, no scatter: the same on both sides of each pair), by launch and place.   python3 who.py
from lib7h import *
P3=[-46,-15,15,46]; L3=[10,18,26,32,41]; d=mlb((2024,2025,2026)); s=aim(d); r,_=read(fly(d.ev,d.la,s,d.aa,ex=d.ex),d.out.values,d.sgl.values); d['res']=(d.dist-r).clip(-60,60); d['a']=pd.cut(d.la0,L3,right=False,labels=False); d['b']=pd.cut(d.p,P3,labels=False); d=d[d.a.notna()&d.b.notna()]; raw=d.p*1.
k=(d.home_team+d.y.astype(str)); roof=d.home_team.isin(['AZ','HOU','MIA','MIL','SEA','TEX','TOR'])|(k=='TB2024')
g=d.groupby('batter'); n=g.p.transform('size'); pull=g.p.transform('mean'); q1,q2=np.quantile(pull[n>=60],[1/3,2/3]); reg=n>=g.p.size().sort_values().iloc[-int(.25*g.ngroups):].min(); par=(d.game_pk%2==0)
print('hitters',g.ngroups,'| regulars have',int(n[reg].min()),'balls or more here')
def cells(m): return d[m].groupby(['a','b']).res.agg(['mean','sem']).values.reshape(4,3,2)
def say(t,m1,m2):
    A,B_=cells(m1),cells(m2); D=A[:,:,0]-B_[:,:,0]; E=np.hypot(A[:,:,1],B_[:,:,1]); S=D-D.mean(1,keepdims=True); print('%-46s'%t,' | '.join(' '.join('%+5.1f'%x for x in r) for r in D),'| errors %.1f to %.1f | tilt (pull less opposite) by launch'%(E.min(),E.max()),' '.join('%+.1f(%.1f)'%(D[i,2]-D[i,0],np.hypot(E[i,2],E[i,0])) for i in range(4)))
A=cells(d.res>-1e9); print('ft, opposite center pull at launch 10-18 | 18-26 | 26-32 | 32-40'); print('%-46s'%'MLB less our flight, everyone',' | '.join(' '.join('%+5.1f'%x for x in r) for r in A[:,:,0]))
say('halves by game (chance)',par,~par); say('roofed less open',roof,~roof); say('pull hitters less opposite-field hitters',(n>=60)&(pull>=q2),(n>=60)&(pull<=q1)); say('regulars less the rest',reg,~reg); say('2026 less 2024-25',d.y==2026,d.y<2026); say('left-handers less right',~d.R,d.R)
T={i:f"{a}" for i,a in enumerate(L3)}; sd=lambda m:d[m].groupby('a').res.std().values; print('spread (sd) of that, by launch: roofed',T3(sd(roof),1),'open',T3(sd(~roof),1))
