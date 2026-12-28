# 7b2p (552): the one gate v3 missed on the judged seasons, relievers' average four-seamer, 10th percentile. Its error, each season alone, who they are; nothing refitted.  python3 -W ignore rp10.py
import sys,os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+'/../r24-07d')
from split import load
P=[10,25,50,75,90]
U={}
for a in ('mlb','c1.try2','v2.try2','c1.judge','v3.judge'):
    g=pd.read_pickle('/root/w/v/g-%s.pkl'%a); d=load(a,None); u=d[(d.k==0)&~d.sp.astype(bool)].groupby(['yr','pitcher']).v.agg(['mean','size']).reset_index(); u=u[u['size']>=50]; U[a]=u
    print('%-9s all %.2f (error %.2f) |'%(a,g['v']['FF RP 10'],g['e']['FF RP 10']),' | '.join('%s: %s (n %d)'%(y,' '.join('%.2f'%x for x in np.percentile(t['mean'],P)),len(t)) for y,t in u.groupby('yr')))
m=pd.read_pickle('/root/w/v/g-mlb.pkl')['e']['FF RP 10']
for a in ('v2.try2','v3.judge'):
    e=pd.read_pickle('/root/w/v/g-%s.pkl'%a)['e']['FF RP 10']; print(a,'two errors, MLB and ours together: %.2f'%(2*np.hypot(m,e)))
z=pd.concat([U['v2.try2'],U['v3.judge']]); print('v2 tries and v3 judged, eight seasons (same fastball levers): '+' '.join('%.2f'%x for x in np.percentile(z['mean'],P)))
for a in ('mlb','v3.judge'):
    u=U[a]; lo=np.percentile(u['mean'],10); print(a,'relievers thrown 50+ four-seamers: under 91.93, %.1f of 100; pitches each, slowest tenth %.0f, all %.0f'%(100*(u['mean']<91.93).mean(),u[u['mean']<=lo]['size'].mean(),u['size'].mean()))
