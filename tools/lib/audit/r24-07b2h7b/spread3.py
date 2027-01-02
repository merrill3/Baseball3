# part 3: the tilt's mean and spread by pitch-height third, and between batters (counts only).   python -W ignore spread3.py
from lib7b import *
x=D[ok(D,30,46)|ok(D,20,30)]; t=pd.qcut(x.pz,3,labels=False); print('88 up, launch 20 to 45, balls',len(x),'| cuts, ft',T(x.pz.quantile([1/3,2/3]),'%.2f'))
for i,n in enumerate(('low','middle','high')): q=x[t==i]; print('%-7s third: balls %d, tilt %.1f sd %.1f, climb %.1f, bat direction %+.1f'%(n,len(q),q.ti.mean(),q.ti.std(),q.aa.mean(),q.ad.mean()))
g=x.groupby('bat').ti.agg(['mean','var','size']).query('size>=30'); w=(g['var']*(g['size']-1)).sum()/(g['size']-1).sum(); print('batters with 30 balls: %d; spread of their means %.1f (luck taken out %.1f); within a batter %.1f'%(len(g),g['mean'].std(),np.sqrt(g['mean'].var()-(w/g['size']).mean()),np.sqrt(w)))
q=x[['ti','pz']]-x.groupby('bk')[['ti','pz']].transform('mean'); print('degrees of tilt a foot of height: all %.1f, within batter %.1f; correlation %.2f, %.2f; within batter at like height, tilt sd %.1f'%(np.polyfit(x.pz,x.ti,1)[0],np.polyfit(q.pz,q.ti,1)[0],x.ti.corr(x.pz),q.ti.corr(q.pz),(q.ti-np.polyval(np.polyfit(q.pz,q.ti,1),q.pz)).std()))
