# 7b2p2 (555): the one gate the mean of the eight misses, relievers' average four-seamer at the middle. Same pitchers read four ways, to see which part is short; nothing refitted.   python3 -W ignore rp50.py NAME ..   (f-NAME.pkl)
import sys,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2p'); sys.path.insert(0,H+'/../r24-07d'); from split import load; from spread import wq
P=[10,25,50,75,90]; f=lambda v:' '.join('%.2f'%x for x in v)
for a in ['mlb']+sys.argv[1:]:
    d=load(a,None); u=d[(d.k==0)&~d.sp.astype(bool)].groupby(['yr','pitcher']).v.agg(['mean','size']).reset_index(); print('\n'+a)
    for n in (50,150,300): x=u[u['size']>=n]; q=[np.percentile(t['mean'],P) for _,t in x.groupby('yr')]; print('  %3d four-seamers up, by pitcher: %s | each season\'s middle %s | n a season %d'%(n,f(np.mean(q,0)),' '.join('%.2f'%z[2] for z in q),len(x)/x.yr.nunique()))
    x=u[u['size']>=50]; print('  by pitches                     : %s | mean %.2f, by pitcher %.2f, sd %.2f | who throws more is faster, mph: %+.2f'%(f(wq(x['mean'].values,x['size'].values.astype(float))),np.average(x['mean'],weights=x['size']),x['mean'].mean(),x['mean'].std(),np.average(x['mean'],weights=x['size'])-x['mean'].mean()))
    b=pd.qcut(x['size'].rank(method='first'),4,labels=False); print('  middle by how many he threw, fewest to most:',' '.join('%.2f (%d)'%(t['mean'].median(),t['size'].mean()) for _,t in x.groupby(b)))
from split import table; print("\nrelievers' own rested fastball (four-seamers, and sinkers lifted by the usual gap), mph, weighted by the pitches of each kind they throw: all | four-seam | sinker | four-seam less all; and the middle by pitcher of those with 50 four-seamers and of those with fewer")
for a in ['mlb']+sys.argv[1:]:
    d=load(a,None); R=[]
    for y,g in d.groupby('yr'):
        t,_,_=table(g.reset_index(drop=True)); t=t[~t.sp.astype(bool)]; w=lambda q:np.average(q.A,weights=q.n); n=t[t.k==0].set_index('id').n; A=t.groupby('id').A.first(); N=t.groupby('id').n.sum(); A=A[N>=50]; h=A.index.map(n).fillna(0)>=50; R.append([w(t),w(t[t.k==0]),w(t[t.k==1]),w(t[t.k==0])-w(t),A[h].median(),A[~h].median(),100*(~h).mean()])
    R=np.array(R); print('  %-9s'%a,' '.join('%.2f'%x for x in R.mean(0)),'(the last: of 100 relievers, how many under 50 four-seamers) | error',' '.join('%.2f'%x for x in R.std(0,ddof=1)/len(R)**.5))
