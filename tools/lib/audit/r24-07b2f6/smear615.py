# 7b2f6j (615): our balls written the way MLB's are (an infielder's ball on the middle of its 15 ft square, then spread over it; the rest as they are): lib72's rule.   python3 -W ignore smear615.py
import numpy as np,pandas as pd,sys; sys.path[:0]=['../r24-07b2a2']; from lib72 import GX,GY
for a in ('g8','cA'):
    d=pd.read_pickle('/root/w/s6/%s.pkl'%a); X=np.fromfile('/root/w/%sF.f32'%a,'f4').reshape(-1,7); x,y=d.far*np.sin(np.radians(d.g)),d.far*np.cos(np.radians(d.g)); q=np.random.default_rng(5); u=GX(x)+q.uniform(-7.5,7.5,len(d)),GY(y)+q.uniform(-7.5,7.5,len(d)); k=d.had.between(2,5).values
    g=np.where(k,np.degrees(np.arctan2(*u)),d.g.values); X[:,2]=np.where(k,g,X[:,2]); print(a,'infielders\' balls %.1f of 100; moved by sd %.2f degrees'%(100*k.mean(),(g-d.g)[k].std())); d.assign(g=g).to_pickle('/root/w/s6/%sS.pkl'%a)
    for z in 'FO': X.astype('f4').tofile('/root/w/%sS%s.f32'%(a,z)); np.fromfile('/root/w/st%s%s.f32'%(a,z),'f4').tofile('/root/w/st%sS%s.f32'%(a,z))
