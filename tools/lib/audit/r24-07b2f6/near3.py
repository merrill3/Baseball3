# 7b2f6h (594), 4: are the joined plays like all of Savant's? Feet aside (start to point, off the ball's line), hits, by speed; the plays "Back" left out of every read so far; Savant's chance.   python3 -W ignore near3.py [YEARS=2026]
from lib66 import *
A=sav(YR); J=mlbplays(YR); J2=pd.read_pickle('/root/w/j.pkl'); J2=J2[J2.y.isin(YR)&(J2.pos>=3)].copy(); J2['ev']=J2.mph; J2['R']=J2.stand=='R'; J2=feet(J2,[J2.sx+7,J2.sy-6.5,J2.ix+7,J2.iy-6.5]); f=lambda x:' '.join('%5.1f'%v for v in np.percentile(np.abs(x),[10,25,50,75,90]))
print(YR); 
for h in (1,0):
    for p in (5,6,4):
        for l,e in ((60,85),(85,95),(95,103),(103,125)):
            a=A[(A.pos==p)&(A.hit==h)&A.ev.between(l,e-1)]; j=J2[(J2.pos==p)&(J2.hit==h)&J2.ev.between(l,e-1)]
            print('  %s %-4s %d-%d: all n %5d feet %s | joined n %5d %s | middle %+.2f, share past 15 ft %.1f v %.1f'%(PN[p],'hit' if h else 'out',l,e,len(a),f(a.feet),len(j),f(j.feet),np.median(np.abs(j.feet))-np.median(np.abs(a.feet)),100*(np.abs(j.feet)>15).mean(),100*(np.abs(a.feet)>15).mean()))
r=pd.read_pickle('/root/w/oaa.pkl'); r=r[r.y.isin(YR)&(r.pos>=4)]; b=r[r.way=='Back']; print('Back: %d of %d; hits of 100 %.0f (others %.0f); mean ft %.1f; speed %.0f; Savant\'s chance middle %.2f'%(len(b),len(r),100*b.hit.mean(),100*r[r.way!='Back'].hit.mean(),b.ft.mean(),b.ev.mean(),b.esr.median()))
s=r[(r.way!='Back')&(r.hit==1)&(r.ev>=85)]; print('hits 85 up, Savant\'s chance: under .01 %.1f, .01-.03 %.1f, .03-.1 %.1f, .1-.3 %.1f, more %.1f of 100'%tuple(100*np.histogram(s.esr,[0,.01,.03,.1,.3,1.01])[0]/len(s))); print('feet to the point, hits 85 up:',np.percentile(s.ft,[10,25,50,75,90,99,100]))
