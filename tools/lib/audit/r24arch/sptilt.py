# Tilt and shape of one pitcher's spread in one count, MLB beside ours; where two-strike pitches go (state.md 520j).   python3 -I sptilt.py CACHE.pkl (sptests.py's)
import pandas as pd,numpy as np,sys
M=pd.read_pickle(sys.argv[1]); O=pd.read_pickle(sys.argv[1]+'.us')
for ty in ('FF','SL','ST','CU','CH'):
    for n,D in (('MLB ',M),('ours',O)):
        q=D[D.t==ty].copy(); q['arm']=np.where(q.p_throws=='R',-q.plate_x,q.plate_x); q['s']=np.minimum(q.strikes,2); g=q.groupby(['y','pitcher','balls','strikes','stand']); q['a']=q.arm-g.arm.transform('mean'); q['v']=q.plate_z-g.plate_z.transform('mean'); q=q[g.arm.transform('size')>=20]; b=q[q.strikes==2]; hi=q[q.plate_z.between(3,3.5)&(q.strikes<2)]
        print(ty,n,'tilt r %.2f (0-1 strikes %.2f, 2 strikes %.2f)'%(np.corrcoef(q.a,q.v)[0,1],np.corrcoef(q[q.strikes<2].a,q[q.strikes<2].v)[0,1],np.corrcoef(b.a,b.v)[0,1]),'| 2 strikes: in zone %.0f, under 1.5 and over the plate %.0f, under 1.5 and off it %.0f, beside the zone at its heights %.0f, above %.0f'%tuple(100*x.mean() for x in ((b.plate_z.between(1.55,3.4)&(b.plate_x.abs()<.83)),((b.plate_z<1.55)&(b.plate_x.abs()<.83)),((b.plate_z<1.55)&(b.plate_x.abs()>=.83)),(b.plate_z.between(1.55,3.4)&(b.plate_x.abs()>=.83)),(b.plate_z>3.4))),'| high ones (3-3.5): mean toward the arm side %.2f ft'%hi.arm.mean())
