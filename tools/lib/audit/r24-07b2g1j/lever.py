# 7b2g1j part 2, the lever-arm idea in MLB alone, no model: at one place, side, height and speed, how the bat points on fouls, on fair balls not squared up, and on squared-up ones (degrees against fair not squared up; minus is the other way). Hitter and pitcher errors.   python3 -W ignore lever.py
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
PN=['RvR','RvL','LvL','LvR']
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&(d.k<2)&(d.z>2.75)&(d.ins>.25)&(d.c>0)&d.ad.notna()&d.front.notna()]; d=d[(d.c==1)|d.launch_speed.notna()].reset_index(drop=True); s=(d.launch_speed/(1.23*d.bat_speed+.2116*d.v)).values; pr=((~d.R)*2+(~d.same.astype(bool))*1).values
    fo=(d.c==1).values*1.; sq=((d.c==2).values&(s>=.8))*1.; f=d.front.values-28.8; i,z,v=d.ins.values,d.z.values-2.4,(d.v.values-88)/10
    print('##',Y,'high inside, sinkers and four-seamers; fouls | squared up, each against fair and not squared up')
    for lo,hi in ((0,20),(20,25),(25,60)):
        for l,m in [('sinkers, all pairs',d.k==1)]+[('sinkers '+PN[p],(d.k==1)&(pr==p)) for p in (0,2)]+[('four-seamers, all pairs',d.k==0)]:
            j=np.flatnonzero(m.values&(d.front>=lo).values&(d.front<hi).values); x=np.column_stack([fo,sq,f,f*f/10,f*i,f*z,f*v,i,i*i,z,v]+[pr==p for p in range(4) if (pr[j]==p).any()])[j].astype(float); y=d.ad.values[j]; I=np.linalg.pinv(x.T@x); b=I@(x.T@y); e=y-x@b; V=0
            for k in ('pitcher','batter'): c=pd.factorize(d[k].values[j])[0]; U=np.zeros((c.max()+1,x.shape[1])); np.add.at(U,c,x*e[:,None]); V=V+np.diag(I@(U.T@U)@I)
            se=np.sqrt(V); print('  met %d to %d in, %-24s n %5d | fouls %+.1f (%.1f) | squared up %+.1f (%.1f)'%(lo,hi,l,len(j),b[0],se[0],b[1],se[1]))
