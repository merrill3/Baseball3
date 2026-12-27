# 7b2c: MLB's own fair balls played through our field: homers of 100, with speed and launch alone, and with direction (its curve ours or MLB's).   python3 hrdir.py OURS.f32 ..
from replay import *
o=ours(*sys.argv[1:]); f=o[o.r==2]; f=f.assign(hr=(f.hit==4)*1.,pp=f.p); m=mlb((2024,2025,2026)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.p.notna()]; m=m.assign(hr=(m.events=='home_run')*1.,pp=m.p); V=[0,86,90,93,95,97,99,101,103,105,107,109,112,125]; K=np.r_[-91,12,np.arange(16,46,3),50,91]; D=[-91,-30,-15,0,15,30,91]
c=lambda d,dr:[pd.cut(d.la,K,right=False),pd.cut(d.ev,V,right=False)]+([pd.cut(d.pp,D)] if dr else [])
for y in ((2024,2025,2026),(2024,2025),(2026,)):
    q=m[m.y.isin(y)]; r=[]
    for dr in (0,1): a=f.groupby(c(f,dr),observed=False).hr.mean(); n=q.groupby(c(q,dr),observed=False).size(); b=q.groupby(c(q,dr),observed=False).hr.mean(); k=a.notna()&(n>0); r.append((a*n)[k].sum()/n[k].sum()*100)
    print(y,'MLB homers of 100 fair %.2f | its balls at our rates by speed and launch %.2f, and direction %.2f'%(100*q.hr.mean(),*r))
