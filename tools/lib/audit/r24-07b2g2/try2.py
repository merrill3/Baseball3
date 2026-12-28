# 7b2g2 part 1: the pitch's own move (its quality) in misses. Our own season's pitches (inrec.js, seeds 104 and 105) through the bench with each pitch's own move, with every move 1, and between; less what MLB's hitters miss on those pitches (the curve), by the rise and by type.
from g2 import *; import pickle,copy; B,K=pickle.load(open('/root/w/g2-miss%s.pkl'%YY[0],'rb')); KN.update(K); D=pd.read_pickle('/root/w/g2-in.pkl'); D['ins']=np.where(D.R==1,-D.x,D.x); D['tow']=np.where(D.R==1,-1,1)*D.hx; D['R']=D.R==1; D['same']=D.R==(D.tR==1); D['t']=D.t.astype(int); D['told']=0.
for t in range(8): i=(D.t==t).values; D.loc[i,'told']=100*says(D[i],B[t],t)
A=np.column_stack([D[c].values.astype('f4') for c in 't v ff x z hx vz balls strikes R tR ext seen gap rx sw move shape dvaa read'.split()]); q=m9q(); q['time']['hand']=.13
R={'the seasons':(D.hit==0).values*100.}
for n,x in (('bench, its move and read',{}),('its move, any read',{'anyread':1}),('move 1, its read',{'flat':1}),('move 1, any read',{'flat':1,'anyread':1})): R[n]=(run2(A,{**q,**x}).r.values==0)*100.
print('misses less the curve, all: '); [print('   %-24s %s'%(n,T([(r-D.told)[D.t==t].mean() for t in range(8)],'%+6.2f'))) for n,r in R.items()]
for t,ed in ((0,[5,10,13,15,17,19,24]),(1,[-4,2,6,10,14,18]),(2,[-2,3,6,9,12,16]),(3,[-9,-4,-1,2,5,8,12]),(4,[-9,-4,-1,2,5,8,12]),(5,[-22,-15,-11,-7,-3,2]),(6,[-6,-1,2,5,8,12,17]),(7,[-6,-1,2,5,8,12,17])):
    I=[((D.t==t)&D.vz.between(a,b,inclusive='left')).values for a,b in zip(ed,ed[1:])]; print('\n%s by rise %s; the curve %s'%(NT8[t],ed,T([D.told[i].mean() for i in I],'%5.1f'))); [print('   %-24s %s'%(n,T([(r-D.told)[i].mean() for i in I],'%+6.1f'))) for n,r in R.items()]
print('\nby the pitch\'s move, 10 25 50 75 90 of its type'); 
for t in range(8): x=D[D.t==t]; b=np.digitize(x.move,x.move.quantile([.1,.3,.7,.9])); print('  %s move %s | season less curve %s | move 1, any read %s'%(NT8[t],T(x.move.groupby(b).mean(),'%.2f'),T((R['the seasons'][x.index]-x.told).groupby(b).mean(),'%+5.1f'),T((R['move 1, any read'][x.index]-x.told).groupby(b).mean(),'%+5.1f')))
