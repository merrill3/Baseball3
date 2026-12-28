# 7b2g1c: is the bat's line by place straight for curves met late? leftover direction by place, inside a hitter, MLB; sliders and changeups beside.   python3 -W ignore bend.py
from lib import *
d=mlb((2024,2025,2026)); d=d[(d.c>0)&d[['ins','z','ad','v','pfx_z']].notna().all(axis=1)&(d.ad.abs()<60)].copy(); d['id']=d.batter*2+d.R; d=d[d.groupby('id').v.transform('size')>=100]; w=lambda x:x-x.groupby(d.id).transform('mean'); f=(d.front-28.8)*(d.v/88)**.5; X=np.column_stack([w(f),w(d.ins),w(d.z)]); b=np.linalg.lstsq(X,w(d.ad),rcond=None)[0]; e=w(d.ad)-X@b; B=np.arange(6,61,6)
print('place from',T(B[:-1],'%5d'))
for k in range(6):
    for R in (True,False): print('%-10s %s'%(KD[k],'RL'[not R]),T([e[(d.k==k)&(d.R==R)&d.front.between(u,v)].median() if ((d.k==k)&(d.R==R)&d.front.between(u,v)).sum()>=150 else np.nan for u,v in zip(B,B[1:])],'%+5.1f'))
