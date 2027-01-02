# part 0: 732's feet by side and launch, and my copy against fly7.js.   python -W ignore proof.py
from lib7b import *
a=f7(wD); b=fb(wD,D); print('my copy, height 3 and turn 0, against fly7.js: feet, seconds, largest',round(float(np.nanmax(abs(a.r-b.r))),4),round(float(np.nanmax(abs(a.t-b.t))),4),len(D),len(S))
u=deals(D); o=((D.y!=2025)&(D.game_pk%2==1)).values; e=(u.r-D.dist).clip(-90,90); L5=cut(D.la0,(15,25,30,35,40,61)); P=['+4.7 +2.6 +1.4 +5.1 +5.6 +3.8','+4.3 +2.8 +1.9 +2.3 +0.2 -2.7','+5.1 +3.6 +2.7 +2.5 -1.3 -5.8','+3.0 +5.0 +4.6 +4.1 +0.0 -5.8','-0.4 +2.7 +5.5 +6.6 +4.0 -1.4']; w=0
for i in range(5): r=[e[o&(L5==i)&(D.d==j)].mean() for j in range(6)]; w=max(w,max(abs(x-float(y)) for x,y in zip(r,P[i].split()))); print('launch from',(15,25,30,35,40)[i],T(r,'%+4.1f'),'| 732:',P[i])
print('largest difference %.2f ft'%w)
