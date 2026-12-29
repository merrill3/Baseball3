# 7b2y2: the owed read: runners' own going rates, first to third and second to home on a single, at the 10th 50th 90th, runners with 30 chances or more. Ours a season each (his speed tells runners apart), MLB three seasons together and one at a time.   python3 -W ignore going650.py DIR SEED .. >> out/X.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r']; D=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; sys.argv=sys.argv[:1]
import numpy as np,both
M=both.mlb(); X=both.ours('hbfw2',S,D); print('\nOWED: GOING RATES by runner, of 100 (10th 50th 90th) [runners]; chances alone would spread them too')
for k in ('s13','s2h'):
    for lab,d,key,n in (('MLB, 30 in three seasons',M,['run'],30),('MLB, 15 in a season',M,['y','run'],15),('ours, 30 in a season',X,['seed','speed'],30),('ours, 15 in a season',X,['seed','speed'],15)):
        q=d[d.kind==k].groupby(key).tried.agg(['mean','size']); q=q[q['size']>=n]['mean']; print('  %-30s %-26s %s [%d]'%(both.KN[k],lab,(100*q.quantile([.1,.5,.9])).round(0).tolist() if len(q)>9 else '-',len(q)))
