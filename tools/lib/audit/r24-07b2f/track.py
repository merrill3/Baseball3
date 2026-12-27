# 7b2f, 1.2: outs of 100 by the TRACKED direction of the place an infielder could have it (Savant's plays, edge of the 15 ft cell mended: +7 x, -6.5 y) beside the written direction.   python3 -W ignore track.py
from lib import *; r=np.random.default_rng(1); a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y<2026].copy(); a['x']=a.ix+7+r.uniform(-7.5,7.5,len(a)); a['yy']=a.iy-6.5+r.uniform(-7.5,7.5,len(a)); a['p']=np.degrees(np.arctan2(a.x,a.yy)); a['r']=np.hypot(a.ix+7,a.iy-6.5)
b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y<2026]; E=np.arange(-51,52,3.); s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
print('plays Savant charges, 80+ mph, not going back over 12 ft, against balls in the search files at -25 to 10 degrees:',((a.ev>=80)&~((a.way=='Back')&(a.ft>12))).sum(),((b.ev>=80)&b.la.between(-25,10)).sum(),'hits',((a.ev>=80)&~((a.way=='Back')&(a.ft>12))&(a.hit==1)).sum(),((b.ev>=80)&b.la.between(-25,10)&(b.h>0)).sum())
for hi in (4,10):
  for R in 'RL':
    x=a[(a.side==R)&(a.ev>=80)&~((a.way=='Back')&(a.ft>12))]; q=b[(b.stand==R)&(b.ev>=80)&(b.la.between(-80,hi))]; c=lambda v:np.histogram(v,E)[0]
    print('\n%s, from '%R+s(E[:-1])); print('tracked n   ',s(c(x.p))); print('written n   ',s(c(q.p))); print('tracked outs',s(100*c(x.p[x.out==1])/np.maximum(c(x.p),1))); print('written outs',s(100*c(q.p[q.out])/np.maximum(c(q.p),1))); print('tracked hits n',s(c(x.p[x.hit==1]))); print('written hits n',s(c(q.p[q.h>0])))
