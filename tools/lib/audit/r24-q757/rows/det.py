# does the packet's own draw, run again on this machine's files, give the architect's replayed draws? (max abs difference only)
import sys,os,numpy as np
sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2g13')
import rows757 as R
for k in ('judged','2025'):
    b=np.load('/root/w/b757-%s.npy'%k); d=[np.abs(R.draw((k,i))-b[i]).max() for i in (0,1,199)]
    print(k,'draws 0, 1, 199: largest difference from the architect\'s replayed draw',*('%.2e'%v for v in d))
g=R.S.q.groupby('gm'); import pandas as pd
print('games',R.S.ng)
