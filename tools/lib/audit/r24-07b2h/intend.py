# 7b2h: where the rule means a ball to land against where the flight brings it: by the turn table as it is, and with the flight's turn taken out exactly. And the climb's spread, ours and MLB's.   python3 intend.py NAME..
from told import *
d=load(); d=d[(d.la>=9.5)].reset_index(drop=True); full=mlb((2024,2025),10,90,0,den=True); mh=hist(full.p.values); P=turned(d.pull.values,d.la.values,np.array(TT['by'])); f0=(d.foul==0).values
print('MLB 2024-25 fair, six steps, %',T3(100*mh/mh.sum(),1)); say=lambda n,p:print('%-46s'%n,T3(100*hist(p)/len(p),1),'| wrong place %.2f'%tv(hist(p),mh))
say('meant by the rule (inside the lines)',P[np.abs(P)<=45])
for n in sys.argv[1:]:
    q=Q0 if n=='base' else dict(Q0,**json.load(open('/root/w/fit/%s.json'%n))); by=tab(q); o=replay(d,q); p=o[:,DIR]; k=np.abs(p)<=45; say(n+': as landed',p[k]); e=p-P; b=(d.ev>=80)&(np.abs(P)<=45)
    print('    landed less meant by where meant (steps of 15), 80 mph up:',T3([np.nanmedian(e[b&(P>=a)&(P<a+15)]) for a in range(-45,45,15)],1),'| by speed 60 80 90 100, opposite third:',T3([np.nanmedian(e[(P<-15)&(P>-45)&(d.ev>=a)&(d.ev<a+(20 if a==60 else 10))]) for a in (60,80,90,100)],1),'pull third:',T3([np.nanmedian(e[(P>15)&(P<45)&(d.ev>=a)&(d.ev<a+(20 if a==60 else 10))]) for a in (60,80,90,100)],1),'| scatter (sd) %.1f'%np.nanstd((e-pd.Series(e).groupby(P//5).transform('median').values)[b].clip(-20,20)))
q=d[f0&(d.ev>=88)]; m=full[full.has&(full.ev>=88)]
for t,x,l in (('ours',q,q.la),('MLB',m,m.la0)): print('climb (aa) at 88 mph up, by launch 10-14 .. 35-40, 10th 50th 90th:',t,' | '.join(T3(x.aa[(l>=a)&(l<b)].quantile([.1,.5,.9]),1) for a,b in zip(LB,LB[1:])))
for t,x,l,p in (('ours',q,q.la,q.pd),('MLB',m,m.la0,m.p)): print('climb by landing place, opposite line to pull, 18 to 32 degrees:',t,T3(x.aa[(l>=18)&(l<32)].groupby(pd.cut(p[(l>=18)&(l<32)],DB)).mean(),1))
