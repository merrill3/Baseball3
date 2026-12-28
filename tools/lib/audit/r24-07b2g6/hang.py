# 7b2g6 link 1's check on the tilt: Savant's own tilt of each swing. How it goes with direction and height; and, at the same direction and height, whether steeper swings top out at a lower turn.   python -W ignore hang.py
from g6 import *
for y in (2024,2025,2026):
    d=mlb6((y,)); d=d[d.swing_path_tilt.notna()]; t=d.swing_path_tilt.values; A=np.column_stack([np.ones(len(d)),d.ad-6,d.z-2.25]); b=np.linalg.lstsq(A,t,rcond=None)[0]; print(y,'tilt 10 50 90',T(np.quantile(t,[.1,.5,.9]),'%.1f'),'| at direction 6, height 2.25: %.1f; a degree to the pull side %+.2f; a foot up %+.2f'%tuple(b))
    c=np.digitize(d.ad,AB)*4+np.digitize(d.z,ZB6); r=t-pd.Series(t).groupby(c).transform('median').values; q=np.digitize(r,np.quantile(r,[.2,.4,.6,.8])); o=[]
    print('    by fifths of tilt, flat to steep, inside direction and height: tilt itself',T([t[q==i].mean() for i in range(5)],'%.1f'))
    for l,s in (('undercut',1),('topped',-1)):
        o=[]
        for i in range(5):
            v=[]
            for k in range(28):
                j=(c==k)&(q==i)
                if j.sum()>150: v.append((j.sum(),*wq(s*d.u.values[j],d.w.values[j],[.8,.9,.95])))
            v=np.array(v); o.append((v[:,0:1]*v[:,1:]).sum(0)/v[:,0].sum())
        o=np.array(o); print('      %s, turn at 80 90 95: '%l,' / '.join(T(z,'%.1f') for z in o))
