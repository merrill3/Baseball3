# 7b2f (543): slow balls he has: how far in he came, when he had it (our flight clock at the true point), how long the throw, and how many were hits.   python3 -W ignore soon.py NAME .. [YEARS=2026]
from lib43 import *; from scipy.interpolate import RegularGridInterpolator as I
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); T_=pd.read_pickle('/root/w/time.pkl'); tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None)
def add(a):
    a=a[a.pos.between(3,6)&~a.thru].copy(); X=a.pd*np.sin(np.radians(a.dp)); Z=a.pd*np.cos(np.radians(a.dp)); b=90/2**.5; a['far']=np.hypot(X-b,Z-b); a['t']=tt(np.c_[a.ev,a.la,a.pd]); a['need']=a.t+a.far/110.; a['inn']=a.deep-a.pd*np.cos(np.radians(a.dp-a.ds)); a['h']=(a.hit>0)*100.; return a
j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(Y)&(j.launch_angle<10)].reset_index(drop=True); j['ev']=j.mph; j['la']=j.launch_angle; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7)
S={'MLB':add(j)}
for n in sys.argv[1:]:
    if n[:6]!='YEARS=': S[n]=add(asked(toss(n,Y)))
for lo,hi in ((40,60),(60,70),(70,80),(80,90)):
    for p in (5,6,4,3):
        for n,a in S.items():
            s=a[(a.ev>=lo)&(a.ev<hi)&(a.pos==p)]; f=lambda c,g=s:' '.join('%6.2f'%v for v in g[c].quantile([.25,.5,.75]))
            print('%d-%d %d %-4s n %5d start %4.0f had at %4.0f in %4.0f | sec %s | throw %4.0f | need %s | hits %4.1f'%(lo,hi,p,n,len(s),s.deep.median(),s.pd.median(),s.inn.median(),f('t'),s.far.median(),f('need'),s.h.mean()))
B=np.array([0,2.6,2.8,3.,3.2,3.4,3.6,3.8,4,9.]); print('hits of 100 by seconds (when he had it + throw at 110 ft/s), under 2.6 2.8 3.0 .. 4.0 up; all positions, under 90 mph')
for n,a in S.items(): s=a[a.ev<90]; g=s.groupby(pd.cut(s.need,B,labels=False)).h; print('  %-4s'%n+' '.join('%5.1f'%v for v in g.mean())+'  share '+' '.join('%4.1f'%(100*v/len(s)) for v in g.size()))
