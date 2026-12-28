# 547d: speed by kind, 10 25 50 75 90 and mean, MLB, today and the arms; four-seam pitcher averages by role; steps by pitcher.   python3 -W ignore kinds.py ARM ..   (add 2026 to read MLB 2026)
import sys,numpy as np,pandas as pd
from frame import one
KD=['FF','SI','FC','SL','ST','CU','CH','FS']; P=[10,25,50,75,90]; f=lambda a:' '.join('%5.1f'%v for v in np.percentile(a,P)); ys='2026' in sys.argv
m=pd.read_pickle('/root/w/v/f-mlb.pkl'); W=[('MLB26' if ys else 'MLB',m[m.yr==2026] if ys else m)]+[(a,pd.concat([one('/root/w/v/%s-%d/pitches-*.tsv.gz'%(a,s),s) for s in (104,105,106,107)])) for a in ['t1']+[x for x in sys.argv[1:] if x!='2026']]
for k in range(8):
    for n,d in W: x=d.v[(d.k==k)&(d.v>=65)]; print('%-3s %-6s %.2f | %s'%(KD[k],n,x.mean(),f(x)))
for sp in (True,False):
    for n,d in W: x=d[(d.k==0)&(d.sp==sp)].groupby(['yr','pitcher']).v.agg(['mean','size']); x=x['mean'][x['size']>=50]; print('four-seam averages, %-9s %-6s %s sd %.2f'%('starters' if sp else 'relievers',n,f(x),x.std()))
