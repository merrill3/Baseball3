# (506d) Where doubles fall: pull line, middle, other line.   SCR=.. python3 where15.py ARM:FROM-TO ..
from lib15 import *
K=np.array([0]*8+[1,2,3,4]); m=mlb([2024,2025,2026]); m=m[m.la.notna()&m.ev.notna()&(m.pull.abs()<=48)]; ev={'single':1,'double':2,'triple':3,'home_run':4}
D={'MLB':(m.la.values,m.pull.clip(-45,45).values,m.events.map(ev).fillna(0).values)}
for a in sys.argv[1:]: n,s=a.split(':'); x,y=map(int,s.split('-')); q=np.concatenate([np.fromfile(f'{S}/pit/{n}-{i}.bip','<f4').reshape(-1,17) for i in range(x,y+1)]); D[n]=(q[:,1],np.where(q[:,4]>0,q[:,2],-q[:,2]),K[q[:,5].astype(int)])
print('doubles per 1,000 balls in play: by direction and kind; grounder hits 12-25 off the middle that are doubles')
for n,(l,p,k) in D.items():
    d=k==2; a=abs(p); f=lambda z:1000*(d&z).mean(); g=(l>=-20)&(l<5)&(a>=12)&(a<25)&(k>0)&(k<4)
    print('%-8s pull line 30+ %5.1f  middle %5.1f  other line %5.1f | of doubles: 25+ %4.1f %%, 12-25 %4.1f %%, 0-12 %4.1f %% | grounder hits 12-25 doubles %4.1f %%'%(n,f(p>=30),f(a<30),f(p<=-30),100*(a[d]>=25).mean(),100*((a[d]>=12)&(a[d]<25)).mean(),100*(a[d]<12).mean(),100*(k[g]>=2).mean()))
