# 7b2g1b: the bench's own rule for a foul past a line (where the ball comes down, |degrees| over 45) against the game's, on our seasons.   python3 -W ignore landcheck.py
from benchlib import *
D=R2['SWING.steer']['turn']; d=ours('r2',(104,)); d=d[d.p.notna()]; T1=np.interp(d.la,D['la'],D['by']); v=(d.p-D['at'])/D['W']; land_=d.p+T1*v/np.sqrt(1+v*v); f=d.r==2
print('past a line in the game %.2f of 100 not glanced, by the bench rule %.2f, by the direction off the bat %.2f'%(100*f.mean(),100*(land_.abs()>45).mean(),100*(d.p.abs()>45).mean()))
for c in (44,45,46,47,48,49,50): print(c,'%.2f'%(100*(land_.abs()>c).mean()),'agree %.3f'%((land_.abs()>c)==f).mean())
for a,b in ((-90,10),(10,25),(25,50),(50,90)): i=(d.la>=a)&(d.la<b); print('launch %d to %d: game %.1f, bench %.1f; of the bench\'s, called fair (caught, or dropped fair) %.1f'%(a,b,100*f[i].mean(),100*(land_[i].abs()>45).mean(),100*(~f[i&(land_.abs()>45)]).mean()))
