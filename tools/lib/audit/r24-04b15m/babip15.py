# (506b) BABIP by kind of ball: share of non-homers x hit rate; each kind's part of the gap to MLB, split in share and rate.   SCR=.. python3 babip15.py ARM:FROM-TO ..
from lib15 import *
K=np.array([0]*8+[1,2,3,4]); m=mlb([2024,2025,2026]); m=m[m.la.notna()&m.ev.notna()]; ev={'single':1,'double':2,'triple':3,'home_run':4}; D={'MLB':(m.la.values,m.events.map(ev).fillna(0).values)}
for a in sys.argv[1:]: n,s=a.split(':'); x,y=map(int,s.split('-')); q=np.concatenate([np.fromfile(f'{S}/pit/{n}-{i}.bip','<f4').reshape(-1,17) for i in range(x,y+1)]); D[n]=(q[:,1],K[q[:,5].astype(int)])
T={}
for n,(l,k) in D.items(): g=np.digitize(l,[10,25,50])[k<4]; h=(k[k<4]>0); T[n]=(np.bincount(g,minlength=4)/len(g),np.array([h[g==i].mean() for i in range(4)]),h.mean())
s0,r0,b0=T['MLB']; print('MLB BABIP %.1f'%(1000*b0))
for n,(s,r,b) in T.items():
    if n=='MLB': continue
    print(f'{n} BABIP {1000*b:.1f}, less MLB {1000*(b-b0):+.1f}   | kind: share MLB, ours; hits in 1,000 MLB, ours; the gap by share, by rate')
    for i,t in enumerate(('grounders','liners','flies','pop-ups')): print('  %-10s %5.1f %5.1f | %5.0f %5.0f | %+5.1f %+5.1f'%(t,100*s0[i],100*s[i],1000*r0[i],1000*r[i],1000*(s[i]-s0[i])*((r[i]+r0[i])/2-b0),1000*(r[i]-r0[i])*(s[i]+s0[i])/2))
