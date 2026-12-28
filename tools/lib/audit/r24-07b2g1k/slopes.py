# 7b2g1k: why 516 read MLB's place along the bat with 6.0 in left over and this step 4.6: the bat's direction turned toward the pull side for both hands (ad), or as Savant prints it (raw).   python3 -W ignore slopes.py
from jamlib import *
def ln(d,al): A=np.column_stack([d.front-30,d.ins,d.z-2.4,np.ones(len(d))]); b=np.linalg.lstsq(A,al,rcond=None)[0]; return '%.3f an inch out, %+.2f a foot inside, %+.2f a foot higher, at %.2f, left %.2f'%(*b,(al-A@b).std())
d=swings(None,(2024,2025)); d=d[(d.bat_speed>=50)&d.off.notna()&d.front.notna()&d.ad.notna()&(d.c==2)].reset_index(drop=True); raw=np.where(d.R,1,-1)*d.ad
for h,m in (('right-handed',d.R),('left-handed',~d.R),('both',d.R|~d.R)):
    for s,a in (('pull side + for both hands',d.ad),('one sign for the field',raw),('the other sign',-raw)): f=np.radians(a[m]); print(h,'|',s,'|',ln(d[m],d.off[m]*np.cos(f)+d.front[m]*np.sin(f)))
a=swings(None,(2024,2025)); a=a[a.off.notna()&a.front.notna()&a.ad.notna()&(a.c==2)]
for n,m in (('every fair ball, any bat speed',a.bat_speed>0),('under 50 mph',a.bat_speed<50),('50 to 62',a.bat_speed.between(50,62)),('62 up',a.bat_speed>62)): q=a[m]; f=np.radians(q.ad); print(n,len(q),'|',ln(q,q.off*np.cos(f)+q.front*np.sin(f)))
