# 7b2h6 (602), 6: which rows stand in every year, once each year's ball is taken out (its own mean gap); 596's rows by year; and what reading caught balls 5 ft up (512 to 545) hides.   python3 -W ignore rows.py
from lib6 import *
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[(d.ev0>=90)&(d.la0>=10)].copy(); d['g']=d.A.clip(-60,60)-d.B.clip(-60,60); c=d[d.park!='COL']; LB=[10,15,20,25,30,35,40,45,50,61]; DB=[-45,-30,-15,0,15,30,45.1]; Y=(2024,2025,2026)
lev={y:c.g[(c.y==y)&c.la0.between(20,40)].mean() for y in Y}; print('each year\'s ball, 20 to 40 degrees, ours less MLB\'s, ft:',{y:round(v,1) for y,v in lev.items()})
print('shape by launch and direction (pull +), ft, middle, the year\'s ball out: 2024 2025 2026; * all three on one side and 2 ft or more in the mean')
G={}
for a,b in zip(LB,LB[1:]):
    s=[]
    for u,v in zip(DB,DB[1:]):
        r=[]
        for y in Y: z=c[(c.y==y)&(c.la0>=a)&(c.la0<b)&(c.p>=u)&(c.p<v)]; r.append(z.A.median()-z.B.median()-lev[y])
        G[a,u]=r; s.append('%+3.0f %+3.0f %+3.0f%s'%(*r,'*' if (min(r)>0 or max(r)<0) and abs(np.mean(r))>=2 else ' '))
    print('  %d-%d | %s'%(a,b,' | '.join(s)))
print('by launch and speed 90 94 98 102 106 up'); EB=[90,94,98,102,106,125]
for a,b in zip(LB,LB[1:]):
    s=[]
    for u,v in zip(EB,EB[1:]):
        r=[]
        for y in Y: z=c[(c.y==y)&(c.la0>=a)&(c.la0<b)&(c.ev0>=u)&(c.ev0<v)]; r.append(z.A.median()-z.B.median()-lev[y] if len(z)>60 else np.nan)
        s.append('  .   .   .  ' if np.isnan(r).any() else '%+3.0f %+3.0f %+3.0f%s'%(*r,'*' if (min(r)>0 or max(r)<0) and abs(np.mean(r))>=2 else ' '))
    print('  %d-%d | %s'%(a,b,' | '.join(s)))
print('\n596\'s rows, homers of 100 such balls, ours less MLB\'s, 2024 2025 2026 (error of one year), and all three'); 
for n,m in (('launch 20 to 28, 100 to 107 mph',d.la0.between(20,28)&d.ev0.between(100,107)),('launch 28 to 36, 100 to 107',d.la0.between(28.1,36)&d.ev0.between(100,107)),('launch 28 to 36, 94 to 100',d.la0.between(28.1,36)&d.ev0.between(94,100)),('over 40, 98 up',(d.la0>=40)&(d.ev0>=98)),('over 40, 98 up, pulled past 15',(d.la0>=40)&(d.ev0>=98)&(d.p>15)),('hard flies past 30 to the pull side',d.la0.between(20,40)&(d.ev0>=95)&(d.p>30)),('hard flies past 30 the other way',d.la0.between(20,40)&(d.ev0>=95)&(d.p<-30)),('hard flies, center on the pull side (0 to 15)',d.la0.between(20,40)&(d.ev0>=95)&d.p.between(0,15)),('hard flies, all',d.la0.between(20,40)&(d.ev0>=95))):
    z=[d[m&(d.y==y)] for y in Y]; print('  %-46s %s (%.1f) | %+5.1f (%.1f) | MLB %.0f'%(n,T([100*(q.hrs-q.hr).mean() for q in z],'%+5.1f'),100*(z[0].hrs-z[0].hr).std()/np.sqrt(len(z[0])),100*(d.hrs-d.hr)[m].mean(),100*(d.hrs-d.hr)[m].std()/np.sqrt(m.sum()),100*d.hr[m].mean()))
o=fly(draws(c,77),'r5',parks=1); k=c.out.values; print('\nreading outs 5 ft up instead of at the ground takes off our number, ft, middle, by launch, all balls (outs of 100):',T([np.where(k,o.r-o.r5,0)[(c.la0>=a)&(c.la0<b)&k].mean() if 1 else 0 for a,b in zip(LB,LB[1:])]),'(',T([100*k[(c.la0>=a)&(c.la0<b)].mean() for a,b in zip(LB,LB[1:])],'%3.0f'),')')
c=c.assign(raw=np.where(k,o.r-o.r5,0)); print('ours less MLB\'s that way, middle, by launch, three years together:',T([(c.A-c.raw)[(c.la0>=a)&(c.la0<b)].median()-c.B[(c.la0>=a)&(c.la0<b)].median() for a,b in zip(LB,LB[1:])],'%+5.1f'),'| at the ground:',T([c.A[(c.la0>=a)&(c.la0<b)].median()-c.B[(c.la0>=a)&(c.la0<b)].median() for a,b in zip(LB,LB[1:])],'%+5.1f'))
