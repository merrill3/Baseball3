# Hits on grounders by 6 degrees of direction (minus: the other side), arms beside MLB; all, and 95+ mph (506k's question).   SCR=.. python3 mid18.py ARM,.. FROM-TO
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2024,2025,2026]); a,b=map(int,sys.argv[2].split('-')); D=[('MLB',m.la.values,m.ev.values,m.pull.values,m.events.isin(['single','double','triple']).values)]
for A in sys.argv[1].split(','): q=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); c=q[:,5].astype(int); D.append((A,q[:,1],q[:,0],np.where(q[:,4]>0,q[:,2],-q[:,2]),(c>=8)&(c<11)))
E=[-45,-33,-27,-21,-15,-9,-3,3,9,15,21,27,33,45]; print('edges',E)
for t,lo,hi in(('all',0,200),('95+ mph',95,200),('60 to 75',60,75)):
    print(t); [print('  %-5s'%n+' '.join('%5.0f'%(1000*h[(l<10)&(e>=lo)&(e<hi)&(p>=x)&(p<y)].mean()) for x,y in zip(E,E[1:]))+'  all %.0f'%(1000*h[(l<10)&(e>=lo)&(e<hi)].mean())) for n,l,e,p,h in D]
