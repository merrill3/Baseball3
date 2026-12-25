# MLB's own numbers for read15.py's lines, by year.   SCR=.. python3 mlbread.py
from lib15 import *
R={}
for y in (2023,2024,2025,2026):
    d=mlb([y],False); c=d[d.whiff!=1] if 'whiff' in d else d; c=c[(c.foul==1)|(c.inplay==1)]; f=c.inplay==0; o={'fouls of contact':100*f.mean()}
    for k in range(3): o[f'fouls, {k} strikes']=100*f[c.strikes==k].mean()
    for t in 'FF SI FC SL ST CU CH FS'.split(): o['fouls, '+t]=100*f[c.t==t].mean()
    o['fouls, inside half less outside']=100*(f[c.inn>0].mean()-f[c.inn<0].mean())
    for t in 'FF SI FC SL ST CU CH FS'.split(): o['  '+t]=100*(f[(c.inn>0)&(c.t==t)].mean()-f[(c.inn<0)&(c.t==t)].mean())
    b=c[(c.inplay==1)&c.la.notna()&c.ev.notna()]; k=np.digitize(b.la,[10,25,50.0001]); h=b.events.isin(['single','double','triple','home_run']); g=k==0
    for i,m in enumerate(('grounders','liners','flies','pop-ups')): o['share, '+m]=100*(k==i).mean(); o['hits, '+m]=1000*h[k==i].mean()
    o['hits, choppers']=1000*h[b.la<-20].mean(); o['hits, grounders 75-90']=1000*h[g&b.ev.between(75,90)].mean(); o['hits, grounders 90-100']=1000*h[g&b.ev.between(90,100)].mean(); o['hits, flies under 75']=1000*h[(k==2)&(b.ev<75)].mean(); o['hits, flies 75-90']=1000*h[(k==2)&b.ev.between(75,90)].mean(); o['mean exit speed']=b.ev.mean(); o['95+ %']=100*(b.ev>=95).mean(); o['mean launch']=b.la.mean()
    for i,m in enumerate(('0-75','75-90','90-100','100+')): o['ground balls '+m+' %']=100*(g&(np.digitize(b.ev,[75,90,100])==i)).mean()
    R[y]=o
print('%-36s'%'','  '.join('%8d'%y for y in R)); [print('%-36s'%k,'  '.join('%8.2f'%R[y][k] for y in R)) for k in R[2024]]
