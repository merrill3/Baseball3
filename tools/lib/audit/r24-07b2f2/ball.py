# 7b2f2, 1.1 (cause A): how far out low balls are picked up, bases empty, hits an outfielder has: percentiles 5 20 50 80 95 and doubles up of 100, by exit speed and by launch, by the line (38 and beyond) and away. MLB | the same balls (MLB's own band) through ours.   python3 -W ignore ball.py NAME [YEARS]
from lib import *; n=sys.argv[1]; Y=[int(y) for y in (sys.argv[2] if len(sys.argv)>2 else '2024,2025').split(',')]; L=mlb(); O=ours(n,L); O['y']=L.y.values[O.i.astype(int)]; O['rr']=np.hypot(O.x,O.y_); s=lambda v:' '.join('%4.0f'%x for x in v); q=[.05,.2,.5,.8,.95]
M=L[L.y.isin(Y)&(L.b==0)&(L.h>0)&(L.pos>=7)&(L.la<14)]; H=O[O.y.isin(Y)&(O.b==0)&(O.la<14)&(O.mh>0)&(O.mpos>=7)&(O.h>0)&(O.pos>=7)]
B=(('left line',lambda p:(p>-47)&(p<=-38)),('left',lambda p:(p>-38)&(p<=-24)),('center',lambda p:p.abs()<24),('right',lambda p:(p>=24)&(p<38)),('right line',lambda p:(p>=38)&(p<47)))
for t,f in B:
    print('\n'+t,'                 MLB: feet 5 20 50 80 95, doubles up of 100 (balls) | ours')
    m,o=M[f(M.p)],H[f(H.p)]
    for c,E in (('ev',[0,75,85,92,98,104,125]),('la',[-26,-8,-3,2,7,14])):
        for a,b in zip(E,E[1:]):
            x,y=m[(m[c]>=a)&(m[c]<b)],o[(o[c]>=a)&(o[c]<b)]
            if len(x)>14 and len(y)>14: print('  %s %4d to %4d  %s  %3.0f (%4d) | %s  %3.0f (%4d) wall %2.0f'%(c,a,b,s(np.quantile(x.far,q)),100*(x.h>1).mean(),len(x),s(np.quantile(y.rr,q)),100*(y.h>1).mean(),len(y),100*(y.wall>0).mean()))
