# Grounders' hits by exit speed and by where they go, the tossed cells beside MLB (nobody on, for both).   SCR=.. python3 ground18.py CELL,..
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2024,2025,2026]); print([c for c in m.columns if c.startswith('on')]); m=m[m.on_1b.isna()|(m.on_1b==0)]; K=np.array([0]*8+[1,2,3,4]); hit=m.events.isin(['single','double','triple']).values
D=[('MLB',m.ev.values,m.la.values,m.pull.values,hit)]
for c in sys.argv[1].split(','): a=np.fromfile(f'{S}/toss/{c}.bip','<f4').reshape(-1,18); q=a[a[:,0]==0,1:]; D.append((c,q[:,0],q[:,1],np.where(q[:,4]>0,q[:,2],-q[:,2]),K[q[:,5].astype(int)]>0))
E=[0,60,75,85,90,95,100,105,130]; print('hits in 1,000 grounders by exit speed %s; share %% below'%E)
for n,e,l,p,h in D: w=l<10; i=np.digitize(e[w],E)-1; print('%-6s'%n+' '.join('%6.0f'%(1000*h[w][i==k].mean()) for k in range(8))+'\n      '+' '.join('%6.1f'%(100*(i==k).mean()) for k in range(8)))
P=[-50,-35,-25,-15,-5,5,15,25,35,50]; print('95+ mph, by direction, other line to pull line %s'%P)
for n,e,l,p,h in D: w=(l<10)&(e>=95); i=np.digitize(p[w],P)-1; print('%-6s'%n+' '.join('%6.0f'%(1000*h[w][i==k].mean()) for k in range(9))+'\n      '+' '.join('%6.1f'%(100*(i==k).mean()) for k in range(9)))
# who makes the out on hard grounders through the middle (0 pitcher, 1 catcher, 2 first, 3 second, 4 third, 5 short)
for n in sys.argv[1].split(','):
    a=np.fromfile(f'{S}/toss/{n}.bip','<f4').reshape(-1,18); q=a[a[:,0]==0,1:]; p=np.where(q[:,4]>0,q[:,2],-q[:,2]); k=K[q[:,5].astype(int)]
    for t,w in(('95+ within 5 of the middle',(q[:,1]<10)&(q[:,0]>=95)&(abs(p)<5)),('under 75, all',(q[:,1]<10)&(q[:,0]<75))): o=q[w&(k==0),6].astype(int); print('%-6s%-28s outs by fielder code: '%(n,t)+' '.join('%d %.0f%%'%(i,100*(o==i).mean()) for i in np.unique(o))+'  of %d balls %.0f%% out'%(w.sum(),100*(k[w]==0).mean()))
