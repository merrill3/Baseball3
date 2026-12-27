# 7b2f2b, Part 3: each cause alone, and together, put on our clock after the pick-up (nothing in js/): the eight line bands of 541, the gaps, triples, the runner from first, and balls at 14 to 28. The balls are MLB's, through our outfield (field.js). Sizes come from away.py and the old gather, not from the doubles.   python3 -W ignore levers.py
from lib import *; bs={2:(0,127.28),3:(-63.64,63.64),4:(0,0)}; L,H=load(),load('ih','hh')
def A(d,b): gx,gy=d.x-d.sx,d.yy-d.sy; hx,hy=bs[b][0]-d.x,bs[b][1]-d.yy; return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1)))
ramp=lambda a,lo=60,hi=120: np.clip((a-lo)/(hi-lo),0,1)
def turn(S,base=0,charge=True,only2=False):   # base: gather's change; charge False: the .3 s for coming in is only his whose run is within 60 degrees of the throw, fading to none at 90
    def f(d,b):
        a=A(d,b); c=np.where(d.charged==1,.3*(1-np.clip((90-a)/30,0,1)),0) if not charge else 0; return base+c+(S*ramp(a) if (b==2 or not only2) else 0)
    return f
def linewait(S): return lambda d,b:np.where(d.a>=45-np.degrees(np.arctan(30/260)),S,0)
def line8(S): return lambda d,b:np.where(d.la<14,S*np.clip((d.a-37)/5,0,1),0)
LV={'base':lambda d,b:0.,'charge: only when he runs at the base':turn(0,0,False),'turn .33 s':turn(.33),'turn .48 s':turn(.48),'turn .63 s':turn(.63),'turn .48, charge mended':turn(.48,0,False),'turn .48, charge mended, gather .25':turn(.48,-.25,False),'turn .63, charge mended, gather .25':turn(.63,-.25,False),'turn .48 for second only, gather .25':turn(.48,-.25,True,True),'gather .25':lambda d,b:-.25,'wait on the line .35 s (inside 30 ft)':linewait(.35),'ball bends 2 degrees out':'bend2','ball bends 4 degrees out':'bend4','ball bends 2 degrees in':'bend-2','541\'s .8 s, by the lines, low (no cause)':line8(.8)}
def rate(d,f,b=2,m='m2',dare=.08): v=(np.asarray(d[m])+f(d,b)); W=1-d.pc.values; return 100*np.average(pr(v,0,0,dare),weights=W)
E8=[(1,-46,-42),(1,-42,-38),(1,38,42),(1,42,46),(0,-46,-42),(0,-42,-38),(0,38,42),(0,42,46)]; G=[(-24,-12),(-12,12),(12,24),(-38,-32),(32,38)]; q=lambda D,a,b,R=None:D[(D.p>=a)&(D.p<b)&(D.b==0)&((D.R==bool(R)) if R is not None else True)]
M8=[100*(lambda d:d.h[d.h>0].gt(1).mean())(q(L,a,b,R)) for R,a,b in E8]; MG=[100*(lambda d:d.h[d.h>0].gt(1).mean())(q(L,a,b)) for a,b in G]; r=lambda v,k='%4.0f':' '.join(k%x for x in v); T3=[(-47,-38),(-24,24),(38,47)]
tri=lambda D,a,b:100*(lambda d:d.h[d.h>0].eq(3).mean())(q(D,a,b)); F=lambda D:D[D.b==1]
def r1(D,a,b): d=F(D); d=d[(d.p>=a)&(d.p<b)&(d.h>0)]; return 100*((d.h>1)&(d.post_bat_score>d.bat_score)).mean()
def r1o(D,f,a,b): d=F(D); d=d[(d.p>=a)&(d.p<b)]; W=1-d.pc.values; return 100*np.average(pr(d.m2.values+f(d,2),0,0)*pr(d.m4.values+f(d,4),0,0,.12),weights=W)
print('doubles up of 100 hits, low, nobody on: right-handers -46 -42 38 42, left-handers the same | left gap, center, right gap, -38 to -32, 32 to 38 | triples of 100: left line, gaps, right line | runner from first scores on a double, of 100 hits: the same | 14 to 28: doubles up at the left line, left gap, right gap, right line')
Hb=[(-47,-38),(-24,-12),(12,24),(38,47)]; print('%-42s'%'MLB',r(M8),'       |',r(MG),'|',r([tri(L,*t) for t in T3],'%4.1f'),'|',r([r1(L,*t) for t in T3]),'|',r([100*(lambda d:d.h[d.h>0].gt(1).mean())(q(H,*t)) for t in Hb]))
for n,f in LV.items():
    D,h=(load(f),None) if isinstance(f,str) else (L,H); g=(lambda d,b:0.) if isinstance(f,str) else f; o=[rate(q(D,a,b,R),g) for R,a,b in E8]; m=np.abs(np.array(o)-M8)
    # triples: the margin for third as the game has it (dareBat3), after second is his
    t=[100*np.average(pr(d.m2.values+g(d,2),0,0)*pr(d.m3.values+g(d,3),0,0,.35),weights=1-d.pc.values) for d in (q(D,*t) for t in T3)]
    print('%-42s'%n,r(o),'%2d %4.1f'%((m<=10).sum(),m.mean()),'|',r([rate(q(D,a,b),g) for a,b in G]),'|',r(t,'%4.1f'),'|',r([r1o(D,g,*x) for x in T3]),'|',r([rate(q(h,*x),g) for x in Hb]) if h is not None else '')
