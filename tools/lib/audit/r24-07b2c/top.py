# 7b2c: 521c says our contact tops out at 6.9 and moves 1.71 a degree; our played balls read otherwise. Which part does it?   python3 top.py OURS.f32 ..
from replay import *
o=ours(*sys.argv[1:]); f=o[(o.r==2)]; a=o[(o.glanced==0)]
def say(n,d,e,la=None): print('  %-64s top %5.1f, a degree %.2f'%(n,*peak((d.la if la is None else la).values,d.aa.values,np.asarray(e),d.bat_speed.values,d.release_speed.values)))
print('MLB 9.4, 1.14'); say('played, fair balls',f,f.ev); say('played, the fair ones by the collision alone (its own speed)',f,f.mev)
v=1.2242*o.bat_speed+.2018*o.release_speed; say('every ball touched, collision alone',o,o.mev,o.mla)
off=lambda d:1-np.minimum(.95,d.sq*.798*np.maximum(0,1-d.mev/d.sev)**.7465); lo=lambda d:np.where(d.x<0,1-np.minimum(.3415,d.sq*.1222*np.abs(np.minimum(d.x,0))**2.595),1); bar=lambda d:1-np.minimum(.9,d.sq*(.1174*(np.maximum(0,37.6641-d.spot)/10)**1.82+.3844*d.end))
say('fair, the off-center share alone (hit.off, lose)',f,f.top*off(f)); say('... and topped balls\' own loss',f,f.top*off(f)*lo(f)); say('... and the place along the bat (= the game\'s, no noise)',f,f.top*off(f)*lo(f)*bar(f))
say('fair, only balls met well along the bat (cost under 3 %)',f[bar(f)>.97],f[bar(f)>.97].ev)
r=np.random.default_rng(3); n=40000; A=r.normal(8.8,7.2,n); T_=np.arcsin(np.clip(r.normal(0,1.28,n)/2.75,-.95,.95)); va=r.normal(72,3.5,n); vb=r.normal(82,4,n); fl=r.normal(6.4,1.6,n); sp=r.normal(9,9,n)
for t,C in (('as 521c drew it: collision alone, its own swings',G0),): l,e=collide(T_+closing(vb,va,fl,A),vb,va,fl,A,sp,C); print('  %-64s top %5.1f, a degree %.2f'%(t,*peak(l,A,e,va,vb/.915)))
for t,q in (('MLB',lambda:mlb((2024,2025))),):
    m=q(); m=m[m.fair&m.la.notna()&m.ev.notna()&m.aa.notna()&m.bat_speed.notna()]
    for lo_,hi in ((-10,28),(-2,18)):
        for w in (25,15):
            for nm,d in (('MLB',m),('ours',f)): k=d.aa.between(lo_,hi)&((d.la-d.aa).abs()<w); print('  %s attack %d to %d, within %d degrees: top %.1f, a degree %.2f'%(nm,lo_,hi,w,*peak(d.la[k].values,d.aa[k].values,d.ev[k].values,d.bat_speed[k].values,d.release_speed[k].values)))
