# 7b2p (552): the table by kind, read and never gated: mean and 10 25 50 75 90, MLB, 2026 and the framed arms.   python3 -W ignore kinds52.py ARM ..
import sys,numpy as np,pandas as pd
m=pd.read_pickle('/root/w/v/f-mlb.pkl'); W=[('MLB',m),('MLB26',m[m.yr==2026])]+[(a,pd.read_pickle('/root/w/v/f-%s.pkl'%a)) for a in sys.argv[1:]]
for k,n in enumerate(['FF','SI','FC','SL','ST','CU','CH','FS']):
    for a,d in W: x=d.v[(d.k==k)&(d.v>=65)]; print('%-3s %-6s %.2f | %s | share %.1f'%(n,a,x.mean(),' '.join('%5.1f'%v for v in np.percentile(x,[10,25,50,75,90])),100*len(x)/d.k.between(0,7).sum()))
