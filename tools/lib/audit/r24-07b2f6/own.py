# 7b2f6 (567), 5c: reads own.js's parts: through of 1,000 in the season and tossed again, by exit speed and the bat's climb.   python3 -I own.py PARTS-STEM SEASON.fly
import numpy as np,sys; r=np.concatenate([np.fromfile('%s.%d'%(sys.argv[1],p),'f4').reshape(-1,4) for p in range(4)]); f=np.fromfile(sys.argv[2],'f4').reshape(-1,24)[r[:,0].astype(int)]
k=r[:,3]==0; print('balls %d, foul when tossed again %.2f of 100'%(len(r),100*(~k).mean())); r,f=r[k],f[k]
def row(t,m): a,b=r[m,1],r[m,2]; print('%-22s n %6d | season %6.1f tossed again %6.1f of 1,000 (+- %.1f)'%(t,m.sum(),1e3*a.mean(),1e3*b.mean(),1e3*np.sqrt(((a-b)**2).mean()/m.sum())))
row('all',f[:,0]>0)
for a,b in ((0,70),(70,80),(80,90),(90,100),(100,105),(105,200)): row('%d to %d mph'%(a,b),(f[:,0]>=a)&(f[:,0]<b))
for a,b in ((-90,5),(5,8),(8,11),(11,14),(14,90)): row('the bat climbs %d to %d'%(a,b),(f[:,5]>=a)&(f[:,5]<b))
