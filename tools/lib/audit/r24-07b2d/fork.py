# Part 1.1: MLB's own balls through our flight and parks: homers of 100 fair, by speed, launch and direction; their distance beside MLB's own.   python3 fork.py
from lib7d import *
def reps(d,q=Q0,R=4,fence=None):   # each ball flown R times, its own draws and park each time
    out=[]
    for i in range(R): n=len(d); pk=parks(n,40+i); Z=draws(n,70+i); out.append(fly(d,q,pk,Z,fence=fence))
    return out
if __name__=='__main__':
    T=lambda a:' '.join('%5.1f'%x for x in a)
    for y in ((2024,),(2025,),(2024,2025),(2026,)):
        d,N=mlb(y); d=aim(d); O=reps(d); h=np.mean([(o.clear>=0).values for o in O],0); d['h']=h; NC=~d.home_team.eq('COL'); rest=0
        print(y,'fair',N,'| homers of 100: MLB %.2f, its balls in our game %.2f | without Coors %.2f, %.2f'%(d.hr.sum()/N*100,h.sum()/N*100,d.hr[NC].sum()/N*100*30/29,h[NC].sum()/N*100*30/29))
        if len(y)<2 and y!=(2026,): continue
        q=d[(d.ev>=98)&d.la.between(20,40)]; c=pd.cut(q.p,D6); print('  98 up, 20 to 40, six directions from opposite: MLB',T(100*q.groupby(c,observed=False).hr.mean()),'| ours',T(100*q.groupby(c,observed=False).h.mean()),'| share',T(q.groupby(c,observed=False).size()/len(q)*100))
        for n,k in (('right',q.R),('left',~q.R)): g=q[k]; cc=pd.cut(g.p,D6); print('   ',n,'MLB',T(100*g.groupby(cc,observed=False).hr.mean()),'| ours',T(100*g.groupby(cc,observed=False).h.mean()))
        VB=[86,95,98,101,104,107,110,125]; g=d.groupby([pd.cut(d.la,LA6,right=False),pd.cut(d.ev,VB,right=False)],observed=False); print('  ours less MLB by launch and speed, points'); print((100*(g.h.mean()-g.hr.mean())).unstack().round(1).to_string()); print('  worth, of 100 fair, by launch',T(100*((g.h.sum()-g.hr.sum()).unstack().sum(axis=1)/N*10)),'(tenths)')
        z=d[d.ev.between(98,107)]; cc=pd.cut(z.la,LA6,right=False); print('  98 to 107 by launch 15 20 25 30 35 40-50: ours less MLB',T(100*(z.groupby(cc,observed=False).h.mean()-z.groupby(cc,observed=False).hr.mean())))
        # distance: the same outcome rule: outs at 5 ft where caught, homers and hits to the ground
        o=O[0]; d['r']=np.mean([np.where(d.out>0,o.r5,o.r) for o in O],0); w=d[d.dist.notna()&(d.dist>150)]; e=w.r-w.dist
        for n,k in (('all',w.ev>0),('homers',w.hr>0),('hits that stayed',(w.hr<1)&(w.out<1)),('caught',w.out>0)):
            v=w[k&(w.ev>=95)&w.la.between(20,40)]; print('  feet, ours less MLB, 95 up 20 to 40, %-17s'%n,T((v.r-v.dist).groupby(pd.cut(v.p,D6),observed=False).mean()),'| by launch 20 25 30 35:',T((v.r-v.dist).groupby(pd.cut(v.la,[20,25,30,35,40]),observed=False).mean()),'| all %.1f'%(v.r-v.dist).mean())
