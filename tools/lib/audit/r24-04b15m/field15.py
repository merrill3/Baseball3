# What the new directions do to hits, split into the balls and the field (as 498): our hit rates and MLB's in cells of launch, exit speed, pull direction and batter's side, each put on the other's balls.   SCR=.. python3 field15.py ARM,ARM.. FROM-TO
import sys; from lib15 import *
A=sys.argv[1].split(','); a,b=map(int,sys.argv[2].split('-')); EC=[0,60,70,80,87,93,98,103,130]; LC=[-91,-40,-20,-10,0,10,17,25,32,40,50,91]; PC=[-91,-35,-25,-15,-5,5,15,25,35,91]
def cell(ev,la,p,L): return np.ravel_multi_index((np.digitize(la,LC[1:-1]),np.digitize(ev,EC[1:-1]),np.digitize(p,PC[1:-1]),L.astype(int)),(11,8,9,2))
N=11*8*9*2; EV={'single':1,'double':2,'triple':3,'home_run':4}; K=np.array([0]*8+[1,2,3,4])
m=mlb([2024,2025,2026]); m=m[m.la.notna()&m.ev.notna()]; M=(m.ev.values,m.la.values,m.pull.clip(-45,45).values,(m.stand=='L').values,m.events.map(EV).fillna(0).astype(int).values,(m.bb_type.astype(str).values if 'bb_type' in m else None),m.events.isin(['grounded_into_double_play','double_play']).values)
def ours(x):
    q=np.concatenate([np.fromfile(f'{S}/pit/{x}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); L=q[:,4]>0; return q[:,0],q[:,1],np.where(L,q[:,2],-q[:,2]),L,K[q[:,5].astype(int)]
def rate(B,j): c=cell(*B[:4]); k=np.isin(B[4],j)*1.; kd=np.digitize(B[1],[10,25,50]); n=np.bincount(c,minlength=N); w=np.bincount(c,k,N); c2=c//2//9; n2=np.bincount(c2,minlength=N//18); w2=np.bincount(c2,k,N//18); r2=np.repeat(w2/np.maximum(1,n2),18); return (w+15*r2)/(n+15)
def lines(nm,j,f=1000,sel=lambda B:np.ones(len(B[0]),bool)):
    RM=rate(M,j); mm=np.isin(M[4],j)[sel(M)].mean()*f; print('%-30s MLB %7.1f'%(nm,mm),end='')
    for x in A: B=O[x]; s=sel(B); cB,cM=cell(*B[:4])[s],cell(*M[:4])[sel(M)]; RO=rate(B,j); w=np.isin(B[4],j)[s].mean()*f; b1=RM[cB].mean()*f; f1=RO[cM].mean()*f; print('  | %s %7.1f  balls %+6.1f field %+6.1f'%(x,w,((b1-mm)+(w-f1))/2,((f1-mm)+(w-b1))/2),end='')
    print()
O={x:ours(x) for x in A}; H=(1,2,3,4); L=lambda lo,hi,e0=0,e1=200:(lambda B:(B[1]>=lo)&(B[1]<hi)&(B[0]>=e0)&(B[0]<e1))
print('each miss of MLB split in two: the balls (ours fall in other cells) and the field (the same ball ends otherwise)')
for n,s in (('hits: all',L(-91,91)),('grounders',L(-91,10)),('  choppers',L(-91,-20)),('  grounders 0-75',L(-91,10,0,75)),('  grounders 75-90',L(-91,10,75,90)),('  grounders 90-100',L(-91,10,90,100)),('  grounders 100+',L(-91,10,100)),('liners',L(10,25)),('flies',L(25,50)),('  flies 0-75',L(25,50,0,75)),('  flies 75-90',L(25,50,75,90)),('  flies 90-100',L(25,50,90,100)),('  flies 100+',L(25,50,100)),('pop-ups',L(50,91))): lines(n,H,1000,s)
for n,s in (('doubles: all',L(-91,91)),('grounders',L(-91,10)),('liners',L(10,25)),('flies',L(25,50))): lines(n,(2,),1000,s)
for n,s in (('homers: all',L(-91,91)),('triples: all',L(-91,91))): lines(n,(4,) if n[0]=='h' else (3,),1000,s)
print('doubles a 1,000 balls in play of all, by third of the field: pull line (30+), middle, other line'); 
for t,s in (('all',L(-91,91)),('grounders',L(-91,10)),('liners',L(10,25)),('flies',L(25,50))):
    print('  %-10s'%t,'  | '.join('%s '%n+' '.join('%5.1f'%(1000*((B[4]==2)&s(B)&z).mean()) for z in (B[2]>=30,abs(B[2])<30,B[2]<=-30)) for n,B in [('MLB',M)]+list(O.items())))
print('hits on grounders by pull direction (cells of 10 degrees, pull side last)')
for n,B in [('MLB',M)]+list(O.items()): g=B[1]<10; p=np.digitize(B[2],PC[1:-1]); print('  %-5s'%n,' '.join('%4.0f'%(1000*(B[4]>0)[g&(p==i)].mean()) for i in range(9)),'  share',' '.join('%4.1f'%(100*(p[g]==i).mean()) for i in range(9)))
