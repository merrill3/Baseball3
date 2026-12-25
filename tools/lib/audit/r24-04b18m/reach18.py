# Infield reach: hits on grounders by exit speed and by degrees from the nearest infielder's average spot (506b, by batter's side; pitcher left out), MLB beside arms; then who fields them, and hits by side.   SCR=.. python3 reach18.py ARM,.. FROM-TO
import json; exec(open(__file__.rsplit('/',1)[0]+'/mid18.py').read().split("E=[-45")[0])
SP=json.load(open(__file__.rsplit('/',1)[0]+'/spots.json')); far={}
L0=(m['stand']=='L').values; LL={'MLB':L0}
for A in sys.argv[1].split(','): LL[A]=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17)[:,4]>0 for s in range(a,b+1)])
EB=[0,60,75,85,95,100,130]; DB=[0,2,4,6,8,10,40]
print('hits in 1,000 grounders; rows exit speed %s, columns degrees from the nearest infielder %s, then all'%(EB,DB)); R={}
for n,l,e,p,h in D:
    f=np.where(LL[n],p,-p); d=np.full(len(p),99.)
    for side in 'RL':
        w=LL[n]==(side=='L')
        for k in('1B','2B','3B','SS'): d[w]=np.minimum(d[w],abs(f[w]-SP[side][k][1]))
    print(n)
    for x,y in zip(EB,EB[1:]): w=(l<10)&(e>=x)&(e<y); print('  %3d-%3d'%(x,y)+' '.join('%5.0f'%(1000*h[w&(d>=u)&(d<v)].mean()) for u,v in zip(DB,DB[1:]))+'  all %4.0f'%(1000*h[w].mean())+'   share of balls %: '+' '.join('%.0f'%(100*((d>=u)&(d<v))[w].mean()) for u,v in zip(DB,DB[1:])))
    w=l<10; print('   by side: pulled past 15 %.0f, middle %.0f, other way %.0f'%tuple(1000*h[w&z].mean() for z in(p>15,abs(p)<=15,p<-15)))
print('grounders an infielder fielded, % by SS 2B 3B 1B P C; MLB 27.2 25.9 23.1 14.6 8.3 .9 (506h, 2025)')
for A in sys.argv[1].split(','): q=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); o=q[q[:,1]<10,6].astype(int); o=o[(o>=0)&(o<6)]; print('  %-5s'%A+' '.join('%.1f'%(100*(o==i).mean()) for i in(5,3,4,2,0,1)))
