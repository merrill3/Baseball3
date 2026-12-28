# 7b2f6c (574), 1: does he still wait when a double play is there? Soft flat balls (50 to 80 mph, -30 to 10), third short second: where met, came in, seconds to spare, with nobody on, with a man on first and under two out, and with two out; the starts too (double-play depth). And against like balls: same fielder, launch and speed.   python3 -W ignore waitdp.py ARM [YEARS=2026]
from lib66 import *
m=mlbplays(); m['o']=m.outs_when_up; m['f']=m.on_1b.notna(); g=ourplays(ARM[0]); g['o']=g['_']*0-1; g['f']=(g.b.astype(int)%2==1)
if 'outs' in g: g['o']=g.outs
print(YR)
for n,d in (('MLB',m),('ours',g)):
    x=d[~d.thru&(d.pos>=4)&(d.ev>=50)&(d.ev<80)&(d.la>=-30)].copy(); K=[('nobody on',x.b==0),('first, under two out',x.f&((x.o<2)))]+([('two out, first on',x.f&(x.o==2)),('nobody on, two out',(x.b==0)&(x.o==2)),('man on, first empty',(x.b>0)&~x.f)] if n=='MLB' else [])
    c=x.pos*1000+np.digitize(x.la,[-22,-15,-5,0])*100+np.digitize(x.ev,[60,65,70,75]); base=x[x.b==0]; mu=base.assign(c=c[base.index],z=base.spare*base.w,z2=base.pd*base.w,z3=base.deep*base.w).groupby('c')[['z','z2','z3','w']].sum(); mu=mu.div(mu.w,axis=0)
    for t,k in K:
        y=x[k]; cc=c[k]; e=[y[v]-cc.map(mu[z]) for v,z in (('spare','z'),('pd','z2'),('deep','z3'))]
        print('  %-5s %-22s n %5d | started %s | met %s | to spare %s | against like balls nobody on: spare %+.2f (%.2f) met %+.1f started %+.1f ft'%(n,t,len(y),f5(wq(y.deep,y.w,P5)),f5(wq(y.pd,y.w,P5)),f5(wq(y.spare,y.w,P5),'%.2f'),wm(e[0].fillna(0),y.w),e[0].std()/len(y)**.5,wm(e[1].fillna(0),y.w),wm(e[2].fillna(0),y.w)))
    if n=='MLB':
        for p in (5,6,4):
            y=x[(x.pos==p)&x.f&(x.o<2)]; z=x[(x.pos==p)&(x.b==0)]; print('     %s spare: nobody on %s, first under two out %s'%(PN[p],f5(wq(z.spare,z.w,P5),'%.2f'),f5(wq(y.spare,y.w,P5),'%.2f')))
